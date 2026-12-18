"""Rankings, the podium, overall totals and sanity outcomes."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import site_rankings as SR


def model(name, correct, median, price=None, planned=50):
    return {"name": name, "label": name, "correct_labels": correct, "median_ms": median, "price_per_m": price, "planned": planned}


def row(name, ok=True, label="a", expected="a", status=None):
    return {"model_name": name, "ok": ok, "label": label, "expected": expected, "http_status": status}


class RankingTests(unittest.TestCase):
    def test_rank_correct_then_speed_nulls_last(self):
        ranked = SR.rank([model("slow", 50, 900), model("none", 50, None), model("fast", 50, 200), model("worse", 49, 100)])
        self.assertEqual([m["name"] for m in ranked], ["fast", "slow", "none", "worse"])

    def test_podium_tie_and_best_value(self):
        ranked = SR.rank([model("a", 50, 200, 0.05), model("b", 50, 300, 0.0), model("c", 50, 100, None), model("d", 49, 50, 0.0)])
        self.assertEqual(SR.podium(ranked), {"tie_broken_by_speed": True, "best_value": "b"})
        self.assertEqual(SR.podium([model("x", 1, 1, 0.1), model("y", 1, 2, 0.1)])["best_value"], "x")
        self.assertEqual(SR.podium([model("x", 2, 1)]), {"tie_broken_by_speed": False, "best_value": None})
        self.assertEqual(SR.podium([]), {"tie_broken_by_speed": False, "best_value": None})

    def test_overall_sums_and_averages_medians(self):
        runs = [{"dataset": "x", "models": [model("a", 50, 100), model("b", 49, 300)]},
                {"dataset": "y", "models": [model("a", 48, 200), model("b", 50, None)]}]
        ranked = SR.overall(runs)
        self.assertEqual([(m["name"], m["correct_labels"], m["planned"], m["median_ms"]) for m in ranked],
                         [("b", 99, 100, None), ("a", 98, 100, 150)])

    def test_a_model_run_later_joins_the_group(self):
        def run(run_id, stage, dataset, name):
            return {"id": run_id, "group": "g", "stage": stage, "dataset": dataset, "cases": 3, "started_utc": "2026-12-18T10:00:00+00:00", "models": [model(name, 50, 100)]}
        runs = [run("t1", "timed", "decisions-noul", "old"), run("t2", "timed", "decisions-noul", "new"),
                run("s1", "sanity", "sanity-noul", "old"), run("s2", "sanity", "sanity-noul", "new")]
        [group] = SR.groups(runs, {"s1": [row("old")], "s2": [row("new")]}, {})
        self.assertEqual(group["question_types"], ["decisions-noul"])
        self.assertEqual([(m["name"], m["planned"], m["median_ms"]) for m in group["models"]], [("old", 50, 100), ("new", 50, 100)])
        partial = SR.overall([{"dataset": "x", "models": [model("a", 1, 5)]}, {"dataset": "x", "models": [model("a", 1, 5)]},
                              {"dataset": "y", "models": [model("b", 1, 5)]}])
        self.assertEqual([m["median_ms"] for m in partial], [None, None])
        self.assertEqual((group["sanity"]["types"], [m["outcomes"] for m in group["sanity"]["models"]]),
                         (["noul"], [{"noul": "passed"}, {"noul": "passed"}]))

    def test_sanity_outcomes(self):
        self.assertEqual(SR.sanity_outcome([row("m"), row("m", False, None, status=404)]), "blocked by account privacy setting")
        self.assertEqual(SR.sanity_outcome([row("m", False, None, status=429)]), "rate-limited by provider")
        self.assertEqual(SR.sanity_outcome([row("m", False, None, status=400)]), "request type not supported")
        self.assertEqual(SR.sanity_outcome([row("m"), row("m", label="b")]), "wrong answer")
        self.assertEqual(SR.sanity_outcome([row("m")]), "passed")
        self.assertEqual(SR.sanity_outcome([row("m", False, None, status=500)]), "request failed")
        self.assertEqual(SR.sanity_outcome([row("m", False, None)]), "request failed")

    def test_groups_combine_timed_and_sanity(self):
        timed = {"id": "t", "group": "g", "stage": "timed", "dataset": "decisions-noul", "started_utc": "2026-11-30T13:49:57+00:00", "models": [model("a", 50, 100, 0.0)]}
        check = {"id": "s", "group": "g", "stage": "sanity", "dataset": "sanity-noul", "cases": 3, "models": [model("a", 3, 90), model("z", 0, None)]}
        loose = {"id": "x", "models": [model("q", 1, 1)]}
        samples = {"s": [row("a"), row("z", False, None, status=404)]}
        [group] = SR.groups([timed, check, loose], samples, {"g": "Text questions"})
        self.assertEqual((group["id"], group["title"], group["question_types"], group["run_dates"], group["best_value"]),
                         ("g", "Text questions", ["decisions-noul"], ["2026-11-30"], "a"))
        self.assertEqual(SR.groups([timed], {}, {})[0]["title"], "g")
        self.assertEqual(group["sanity"], {"types": ["noul"], "cases": 3, "models": [
            {"name": "a", "label": "a", "outcomes": {"noul": "passed"}},
            {"name": "z", "label": "z", "outcomes": {"noul": "blocked by account privacy setting"}}]})
