# Benchmark results

Started: 2026-11-30T13:49:57.080080+00:00

Complete: True; attempts: 1250/1250.

| Model | Valid / planned | Median ms | Mean ms | p95 ms | Correct / valid | Accuracy | Macro F1 | Errors | Skipped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| microsoft-microsoft-decision-1.1 | 50/50 | 315.6 | 329.0 | 360.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-v1.3-free | 50/50 | 209.1 | 230.2 | 328.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-v1.3-free | 50/50 | 294.4 | 307.5 | 334.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| google-gemini-decision-1 | 50/50 | 424.4 | 472.5 | 969.8 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max-finance | 50/50 | 1487.3 | 1554.3 | 2008.3 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| morph-reflex | 50/50 | 270.4 | 279.8 | 319.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-ultra-latest | 50/50 | 279.3 | 297.4 | 452.8 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-latest | 50/50 | 292.0 | 352.8 | 580.6 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| baseten-mammoth-1 | 50/50 | 265.4 | 340.2 | 552.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-elephant-1 | 50/50 | 257.8 | 309.5 | 383.0 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-max | 50/50 | 807.4 | 870.1 | 1658.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-latest | 50/50 | 199.4 | 215.3 | 287.8 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-ultra | 50/50 | 305.7 | 331.0 | 470.9 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| perplexity-pplx-decider-latest | 50/50 | 266.0 | 296.5 | 480.1 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| scaledown-classify-1 | 50/50 | 371.1 | 483.4 | 746.3 | 45/50 | 90.0% | 90.1% | 0 | 0 |
| nace-ai-drex-v2.0 | 50/50 | 288.8 | 346.5 | 582.3 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| microsoft-microsoft-decision-1 | 50/50 | 324.5 | 331.9 | 379.5 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| nace-ai-drex-v1.5 | 50/50 | 269.0 | 321.8 | 559.6 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| cloudflare-clef-omni | 50/50 | 223.5 | 317.2 | 1054.4 | 46/50 | 92.0% | 92.1% | 0 | 0 |
| cloudflare-clef-flash | 50/50 | 311.7 | 366.7 | 640.7 | 46/50 | 92.0% | 91.9% | 0 | 0 |
| cloudflare-clef | 50/50 | 313.1 | 392.0 | 892.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| togethercomputer-tev1-4b-experimental | 50/50 | 266.1 | 273.7 | 314.5 | 46/50 | 92.0% | 92.1% | 0 | 0 |
| upstage-solar-decide | 50/50 | 823.5 | 1680.2 | 5282.8 | 48/50 | 96.0% | 96.0% | 0 | 0 |
| typesafe-jev-latest | 50/50 | 217.0 | 220.4 | 259.2 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| typesafe-jev-1.13 | 50/50 | 213.3 | 220.2 | 276.4 | 50/50 | 100.0% | 100.0% | 0 | 0 |

Latency includes request preparation, connection/TLS, server processing, transfer, and JSON parsing;
it excludes worker startup and validation, which are included separately in wall_ms.
Warmups and errors are excluded from latency statistics; accuracy uses valid labels only.
Macro F1 gives each declared label equal weight; zero-denominator class scores are zero.
Per-class precision, recall, F1, confusions, and every incorrect classification are in results.json.
This is a descriptive sample from one machine, not a general model ranking.
