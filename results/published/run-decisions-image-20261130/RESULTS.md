# Benchmark results

Started: 2026-11-30T15:14:15.361203+00:00

Complete: True; attempts: 1000/1000.

| Model | Valid / planned | Median ms | Mean ms | p95 ms | Correct / valid | Accuracy | Macro F1 | Errors | Skipped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseten-groundhog-1 | 50/50 | 436.4 | 447.2 | 540.3 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-bison-1 | 50/50 | 457.8 | 693.8 | 1918.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| microsoft-microsoft-decision-1.1 | 50/50 | 512.6 | 708.3 | 806.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-v1.3-free | 50/50 | 297.9 | 317.7 | 465.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-v1.3-free | 50/50 | 362.1 | 377.8 | 458.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| google-gemini-decision-1 | 50/50 | 948.7 | 1012.0 | 1566.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max-finance | 50/50 | 709.4 | 653.4 | 916.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| morph-reflex | 50/50 | 425.8 | 438.7 | 511.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-joey-1 | 50/50 | 348.5 | 356.0 | 426.6 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| baseten-mammoth-1 | 50/50 | 350.8 | 554.0 | 709.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-elephant-1 | 50/50 | 332.7 | 346.0 | 423.5 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max | 50/50 | 621.5 | 605.0 | 800.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-latest | 50/50 | 292.2 | 400.4 | 562.5 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-latest | 50/50 | 448.0 | 537.7 | 892.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| scaledown-classify-1 | 50/50 | 551.4 | 886.8 | 2470.5 | 47/50 | 94.0% | 93.9% | 0 | 0 |
| cloudflare-clef-omni | 50/50 | 334.9 | 349.6 | 447.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef-flash | 50/50 | 653.7 | 1958.5 | 12595.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef | 49/50 | 592.9 | 754.4 | 1988.9 | 49/49 | 100.0% | 100.0% | 1 | 0 |
| typesafe-jev-latest | 50/50 | 260.5 | 274.8 | 407.8 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| typesafe-jev-1.13 | 50/50 | 253.7 | 262.7 | 335.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |

Latency includes request preparation, connection/TLS, server processing, transfer, and JSON parsing;
it excludes worker startup and validation, which are included separately in wall_ms.
Warmups and errors are excluded from latency statistics; accuracy uses valid labels only.
Macro F1 gives each declared label equal weight; zero-denominator class scores are zero.
Per-class precision, recall, F1, confusions, and every incorrect classification are in results.json.
This is a descriptive sample from one machine, not a general model ranking.
