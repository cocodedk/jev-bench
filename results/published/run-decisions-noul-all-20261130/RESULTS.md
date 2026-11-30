# Benchmark results

Started: 2026-11-30T13:49:57.073651+00:00

Complete: True; attempts: 1250/1250.

| Model | Valid / planned | Median ms | Mean ms | p95 ms | Correct / valid | Accuracy | Macro F1 | Errors | Skipped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| microsoft-microsoft-decision-1.1 | 50/50 | 315.5 | 326.5 | 391.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-v1.3-free | 50/50 | 223.3 | 239.1 | 330.9 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-v1.3-free | 50/50 | 299.0 | 306.9 | 363.5 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| google-gemini-decision-1 | 50/50 | 425.4 | 495.0 | 828.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max-finance | 50/50 | 1523.5 | 1564.6 | 2041.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| morph-reflex | 50/50 | 272.2 | 282.1 | 332.9 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-ultra-latest | 50/50 | 272.0 | 303.8 | 493.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-latest | 50/50 | 281.8 | 321.8 | 603.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-mammoth-1 | 50/50 | 265.5 | 363.4 | 957.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-elephant-1 | 50/50 | 257.4 | 264.4 | 292.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max | 50/50 | 659.1 | 872.2 | 1834.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-latest | 50/50 | 202.2 | 207.8 | 245.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-ultra | 50/50 | 297.5 | 327.1 | 542.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-latest | 50/50 | 265.3 | 284.3 | 420.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| scaledown-classify-1 | 50/50 | 349.4 | 404.0 | 636.4 | 48/50 | 96.0% | 96.0% | 0 | 0 |
| nace-ai-drex-v2.0 | 50/50 | 282.7 | 328.4 | 568.8 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| microsoft-microsoft-decision-1 | 50/50 | 324.4 | 349.1 | 430.9 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-v1.5 | 50/50 | 267.1 | 317.2 | 560.5 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef-omni | 50/50 | 215.3 | 303.4 | 385.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef-flash | 50/50 | 294.9 | 344.3 | 755.8 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef | 50/50 | 308.9 | 393.0 | 791.5 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| togethercomputer-tev1-4b-experimental | 50/50 | 255.9 | 265.6 | 294.6 | 48/50 | 96.0% | 96.0% | 0 | 0 |
| upstage-solar-decide | 50/50 | 809.9 | 2136.1 | 9509.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| typesafe-jev-latest | 50/50 | 218.5 | 219.0 | 242.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| typesafe-jev-1.13 | 50/50 | 212.7 | 220.1 | 261.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |

Latency includes request preparation, connection/TLS, server processing, transfer, and JSON parsing;
it excludes worker startup and validation, which are included separately in wall_ms.
Warmups and errors are excluded from latency statistics; accuracy uses valid labels only.
Macro F1 gives each declared label equal weight; zero-denominator class scores are zero.
Per-class precision, recall, F1, confusions, and every incorrect classification are in results.json.
This is a descriptive sample from one machine, not a general model ranking.
