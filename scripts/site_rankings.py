"""Rank published models and summarise each group's sanity gate."""

import json
from pathlib import Path
from statistics import mean
from typing import Any

PRICES_FILE = "published-prices.json"
TIMED = "timed"
SANITY = "sanity"
SANITY_PREFIX = "sanity-"
PASSED = "passed"
WRONG = "wrong answer"
FAILED = "request failed"
HTTP_OUTCOMES = {404: "blocked by account privacy setting", 429: "rate-limited by provider", 400: "request type not supported"}


def load_prices(root: Path) -> dict[str, float | None]:
    path = root / PRICES_FILE
    return json.loads(path.read_text())["models"] if path.is_file() else {}


def _speed(model: dict[str, Any]) -> float:
    median = model.get("median_ms")
    return float("inf") if median is None else median


def rank(models: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Most correct answers first; a shared score goes to the faster median."""
    return sorted(models, key=lambda m: (-m["correct_labels"], _speed(m)))


def podium(ranked: list[dict[str, Any]]) -> dict[str, Any]:
    if not ranked:
        return {"tie_broken_by_speed": False, "best_value": None}
    top = [m for m in ranked if m["correct_labels"] == ranked[0]["correct_labels"]]
    priced = [m for m in top if m.get("price_per_m") is not None]
    cheapest = min(priced, key=lambda m: (m["price_per_m"], _speed(m)), default=None)
    return {"tie_broken_by_speed": len(top) > 1, "best_value": cheapest and cheapest["name"]}


def overall(timed: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """A group may hold several runs of one question type; a model is timed once it has a median for every type."""
    types = {run["dataset"] for run in timed}
    totals: dict[str, dict[str, Any]] = {}
    for run in timed:
        for model in run["models"]:
            total = totals.setdefault(model["name"], {"name": model["name"], "label": model["label"],
                "price_per_m": model.get("price_per_m"), "correct_labels": 0, "planned": 0, "medians": [], "types": set()})
            total["correct_labels"] += model["correct_labels"]
            total["planned"] += model["planned"]
            total["medians"].append(model["median_ms"])
            total["types"].add(run["dataset"])
    models = []
    for total in totals.values():
        medians = total.pop("medians")
        complete = total.pop("types") == types and None not in medians
        models.append({**total, "median_ms": mean(medians) if complete else None})
    return rank(models)


def sanity_outcome(rows: list[dict[str, Any]]) -> str:
    for status, outcome in HTTP_OUTCOMES.items():
        if any(row.get("http_status") == status for row in rows):
            return outcome
    if any(not row.get("ok") for row in rows):
        return FAILED
    return PASSED if all(row["label"] == row["expected"] for row in rows) else WRONG


def sanity(runs: list[dict[str, Any]], samples: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
    types = list(dict.fromkeys(run["dataset"].removeprefix(SANITY_PREFIX) for run in runs))
    labels = {model["name"]: model["label"] for run in runs for model in run["models"]}
    outcomes: dict[str, dict[str, str]] = {name: {} for name in sorted(labels)}
    for run in runs:
        kind = run["dataset"].removeprefix(SANITY_PREFIX)
        for name in labels:
            rows = [row for row in samples[run["id"]] if row["model_name"] == name and not row.get("warmup")]
            if rows:
                outcomes[name][kind] = sanity_outcome(rows)
    return {"types": types, "cases": runs[0]["cases"] if runs else 0,
            "models": [{"name": n, "label": labels[n], "outcomes": o} for n, o in outcomes.items()]}


def groups(runs: list[dict[str, Any]], samples: dict[str, list[dict[str, Any]]],
           titles: dict[str, str]) -> list[dict[str, Any]]:
    built = []
    for group in dict.fromkeys(run["group"] for run in runs if run.get("group")):
        members = [run for run in runs if run.get("group") == group]
        timed = [run for run in members if run.get("stage") == TIMED]
        ranked = overall(timed)
        built.append({"id": group, "title": titles.get(group, group), "question_types": list(dict.fromkeys(run["dataset"] for run in timed)),
            "run_dates": sorted({run["started_utc"][:10] for run in timed}), "models": ranked,
            **podium(ranked), "sanity": sanity([run for run in members if run.get("stage") == SANITY], samples)})
    return built
