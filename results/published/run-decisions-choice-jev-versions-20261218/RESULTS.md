# Benchmark results

Started: 2026-12-18T12:41:46.280514+00:00

Complete: True; attempts: 200/200.

| Model | Valid / planned | Median ms | Mean ms | p95 ms | Correct / valid | Accuracy | Macro F1 | Errors | Skipped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| typesafe-jev-1.13 | 50/50 | 192.1 | 226.7 | 309.6 | 48/50 | 96.0% | 96.1% | 0 | 0 |
| typesafe-jev-1.14 | 50/50 | 190.4 | 202.0 | 255.7 | 49/50 | 98.0% | 98.1% | 0 | 0 |
| typesafe-jev-1.16 | 50/50 | 195.3 | 201.4 | 256.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-latest | 50/50 | 242.9 | 255.6 | 333.9 | 50/50 | 100.0% | 100.0% | 0 | 0 |

Latency includes request preparation, connection/TLS, server processing, transfer, and JSON parsing;
it excludes worker startup and validation, which are included separately in wall_ms.
Warmups and errors are excluded from latency statistics; accuracy uses valid labels only.
Macro F1 gives each declared label equal weight; zero-denominator class scores are zero.
Per-class precision, recall, F1, confusions, and every incorrect classification are in results.json.
This is a descriptive sample from one machine, not a general model ranking.
