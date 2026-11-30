# Benchmark results

Started: 2026-11-30T15:12:45.133280+00:00

Complete: True; attempts: 90/90.

| Model | Valid / planned | Median ms | Mean ms | p95 ms | Correct / valid | Accuracy | Macro F1 | Errors | Skipped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseten-groundhog-1 | 3/3 | 337.4 | 347.6 | 365.2 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| baseten-bison-1 | 3/3 | 373.2 | 781.4 | 1494.2 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| microsoft-microsoft-decision-1.1 | 3/3 | 490.5 | 590.6 | 840.0 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1.2-ultra | 3/3 | 543.7 | 518.6 | 675.1 | 1/3 | 33.3% | 16.7% | 0 | 0 |
| liquid-d1.2 | 3/3 | 360.2 | 393.5 | 476.2 | 1/3 | 33.3% | 16.7% | 0 | 0 |
| heygen-heygen-decision-1-turbo | 0/3 | — | — | — | 0/0 | — | — | 3 | 0 |
| heygen-heygen-decision-1 | 0/3 | — | — | — | 0/0 | — | — | 3 | 0 |
| perplexity-pplx-decider-flash-v1.3-free | 3/3 | 255.5 | 276.2 | 318.6 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-v1.3-free | 3/3 | 339.1 | 340.4 | 348.7 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| google-gemini-decision-1 | 3/3 | 1956.0 | 1803.7 | 2762.7 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max-finance | 3/3 | 703.3 | 684.8 | 704.1 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| morph-reflex | 3/3 | 607.8 | 554.6 | 667.2 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clairic | 0/3 | — | — | — | 0/0 | — | — | 3 | 0 |
| baseten-joey-1 | 3/3 | 300.7 | 341.8 | 420.7 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-ultra-latest | 3/3 | 3341.8 | 2522.6 | 3708.3 | 1/3 | 33.3% | 16.7% | 0 | 0 |
| liquid-d1-latest | 3/3 | 303.5 | 379.2 | 517.1 | 1/3 | 33.3% | 16.7% | 0 | 0 |
| baseten-mammoth-1 | 3/3 | 355.6 | 348.4 | 359.1 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| baseten-elephant-1 | 3/3 | 297.6 | 299.9 | 308.1 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max | 3/3 | 599.0 | 607.3 | 625.6 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-latest | 3/3 | 299.4 | 291.1 | 340.1 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| respan-span-02 | 0/3 | — | — | — | 0/0 | — | — | 3 | 0 |
| liquid-d1-ultra | 3/3 | 390.6 | 388.8 | 402.9 | 2/3 | 66.7% | 55.6% | 0 | 0 |
| perplexity-pplx-decider-latest | 3/3 | 342.0 | 455.5 | 652.9 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| scaledown-classify-1 | 3/3 | 387.9 | 537.3 | 822.2 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef-omni | 3/3 | 368.3 | 381.2 | 425.7 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| openai-gpt-6-luna-decisions | 0/3 | — | — | — | 0/0 | — | — | 3 | 0 |
| cloudflare-clef-flash | 3/3 | 639.0 | 536.8 | 672.6 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| cloudflare-clef | 3/3 | 444.7 | 433.7 | 469.5 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| typesafe-jev-latest | 3/3 | 240.5 | 245.1 | 253.0 | 3/3 | 100.0% | 100.0% | 0 | 0 |
| typesafe-jev-1.13 | 3/3 | 259.7 | 266.3 | 287.6 | 3/3 | 100.0% | 100.0% | 0 | 0 |

Latency includes request preparation, connection/TLS, server processing, transfer, and JSON parsing;
it excludes worker startup and validation, which are included separately in wall_ms.
Warmups and errors are excluded from latency statistics; accuracy uses valid labels only.
Macro F1 gives each declared label equal weight; zero-denominator class scores are zero.
Per-class precision, recall, F1, confusions, and every incorrect classification are in results.json.
This is a descriptive sample from one machine, not a general model ranking.
