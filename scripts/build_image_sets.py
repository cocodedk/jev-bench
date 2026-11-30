"""Render the image datasets: plain colours for the sanity check, pull-request check panels for the timed run."""

import html
import json
import random
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASETS = ROOT / "datasets"
sys.path.insert(0, str(ROOT))
from jev_bench.config import validate_dataset

CHROME = "/usr/bin/google-chrome"
WIDTH, HEIGHT = 900, 560
MIN_SIDE, MAX_SIDE, MAX_BYTES = 280, 1568, 300_000
SEED = 20261130
COLOURS = {"red": "#dc1e1e", "green": "#1eaa3c", "blue": "#1e3cdc"}
COUNTS = {"merge": 13, "fix_tests": 13, "fix_build": 12, "wait": 12}
STACKS = [("cargo build --release", "cargo test", "clippy"), ("tsc --noEmit", "vitest run", "eslint"),
          ("python -m compileall + wheel", "pytest", "ruff"), ("go build ./...", "go test ./...", "golangci-lint")]
BUILD_ERRORS = ["error[E0308]: mismatched types: expected `u32`, found `&str`", "src/api.ts(41,7): error TS2345: Argument of type 'string' is not assignable",
                "SyntaxError: invalid syntax (handlers.py, line 88)", "./server.go:57:2: undefined: parseConfig"]
TEST_ERRORS = ["thread 'cart::tests::empty_total' panicked at 'assertion failed'", "✗ invoices > rounds VAT per line (expected 25.00, got 24.99)",
               "FAILED tests/test_orders.py::test_refund_total - AssertionError: 120 != 100", "--- FAIL: TestSessionExpiry (0.02s) session_test.go:44: got true, want false"]
REPOS = ["shop-api", "billing-core", "auth-gateway", "mobile-web", "data-sync", "search-svc", "docs-site", "infra-tools"]
TITLES = ["Add refund endpoint", "Cache tax rates per region", "Retry webhook delivery", "Drop legacy session cookie",
          "Paginate audit log", "Rename customer fields", "Speed up nightly export", "Validate upload size"]
PEOPLE = ["amira", "jonas", "li-wei", "sofia", "kwame", "noor", "erik", "priya"]
ICON = {"pass": ("✓", "#1a7f37"), "fail": ("✗", "#cf222e"), "run": ("●", "#bf8700"), "queue": ("○", "#6e7781"), "skip": ("–", "#6e7781")}
INSTRUCTIONS = "The state is a screenshot of a pull request's checks panel. Decide the next step for this pull request."
CRITERIA = {"merge": "Every check has passed and a reviewer approved the change, so it can go in now.",
            "fix_tests": "The code compiles, but at least one test check failed; the tests or the code must be fixed first.",
            "fix_build": "The code does not compile or package; the build error must be fixed first.",
            "wait": "Nothing has failed, but at least one check is still running or queued."}


def checks(rng: random.Random, label: str) -> tuple[list[tuple[str, str, str]], str]:
    stack = rng.randrange(len(STACKS))
    build, test, lint = STACKS[stack]
    extra = rng.sample(["integration tests", "e2e (chromium)", "docs link check", "license scan", "deploy preview", "coverage"], rng.randint(1, 4))
    names = [build, test, lint, *extra]
    rows = [(name, "pass", f"Passed in {rng.randint(0, 6)}m {rng.randint(1, 59)}s") for name in names]
    if label == "fix_build":
        rows[0] = (build, "fail", f"Failed after {rng.randint(1, 4)}m")
        rows[1:] = [(n, "skip", "Skipped: needs an earlier job") for n, _, _ in rows[1:]]
        log = BUILD_ERRORS[stack]
    elif label == "fix_tests":
        rows[1] = (test, "fail", f"Failed after {rng.randint(1, 9)}m")
        log = TEST_ERRORS[stack]
    else:
        log = f"{build}: compiled {rng.randint(40, 900)} files in {rng.randint(8, 95)}s"
        if label == "wait":
            for index in rng.sample(range(1, len(names)), rng.randint(1, 2)):
                rows[index] = (names[index], *rng.choice([("run", f"In progress: {rng.randint(5, 300)}s"), ("queue", "Queued")]))
    tail = rows[3:]
    rng.shuffle(tail)
    return rows[:3] + tail, log


def panel(rng: random.Random, label: str) -> str:
    rows, log = checks(rng, label)
    approved = label == "merge" or rng.random() < 0.6
    author, reviewer = rng.sample(PEOPLE, 2)
    commits = rng.randint(1, 12)
    review = f"✓ Approved by {reviewer}" if approved else f"Review requested from {reviewer}"
    items = "".join(f'<li><b style="color:{ICON[s][1]}">{ICON[s][0]}</b> {html.escape(n)}<span>{html.escape(d)}</span></li>' for n, s, d in rows)
    return f"""<html><body style="margin:0;font:15px system-ui;background:#f6f8fa;color:#1f2328">
<div style="margin:20px;background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:18px 22px">
<div style="font-size:19px;font-weight:600">{html.escape(rng.choice(TITLES))} <span style="color:#6e7781">#{rng.randint(100, 4999)}</span></div>
<div style="color:#6e7781;margin:4px 0 12px">{rng.choice(REPOS)} · {author} wants to land {commits} commit{"s" if commits > 1 else ""} · {review}</div>
<ul style="list-style:none;padding:0;margin:0">{items}</ul>
<pre style="background:#0d1117;color:#e6edf3;padding:10px;border-radius:6px;white-space:pre-wrap;margin-top:14px">{html.escape(log)}</pre>
</div><style>li{{display:flex;gap:10px;padding:6px 0;border-top:1px solid #eaeef2}}li span{{margin-left:auto;color:#6e7781}}</style></body></html>"""


def render(page: str, target: Path) -> None:
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "page.html"
        source.write_text(page)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--window-size={WIDTH},{HEIGHT}", f"--screenshot={target}", source.as_uri()],
                       check=True, capture_output=True, timeout=60)
    width, height = struct.unpack(">II", target.read_bytes()[16:24])
    if not (MIN_SIDE <= width <= MAX_SIDE and MIN_SIDE <= height <= MAX_SIDE) or target.stat().st_size > MAX_BYTES:
        raise ValueError(f"{target.name}: {width}x{height}, {target.stat().st_size} bytes is outside the image limits")


def build(name: str, cases: list[tuple[str, str]], instructions: str, criteria: dict[str, str]) -> None:
    folder = DATASETS / "images" / name
    folder.mkdir(parents=True, exist_ok=True)
    for stale in folder.glob("*.png"):
        stale.unlink()
    rng = random.Random(SEED)
    files = [folder / f"{rng.getrandbits(32):08x}.png" for _ in cases]
    with ThreadPoolExecutor() as pool:
        list(pool.map(render, [page for _, page in cases], files))
    rows = [{"id": file.stem, "image": str(file.relative_to(DATASETS)), "expected": expected}
            for (expected, _), file in zip(cases, files)]
    dataset = validate_dataset({"name": name, "type": "choice", "instructions": instructions, "labels": list(criteria),
                                "criteria": criteria, "cases": rows})
    (DATASETS / f"{name}.json").write_text(json.dumps(dataset, indent=2) + "\n")


def main() -> None:
    swatch = '<html><body style="margin:0;background:{}"></body></html>'
    build("sanity-image", [(c, swatch.format(v)) for c, v in COLOURS.items()],
          "The state is an image. Name the colour that fills it.", {c: f"The image is filled with {c}." for c in COLOURS})
    rng = random.Random(SEED)
    cases = [(label, panel(rng, label)) for label, count in COUNTS.items() for _ in range(count)]
    rng.shuffle(cases)
    build("decisions-image", cases, INSTRUCTIONS, CRITERIA)


if __name__ == "__main__":
    main()
