# Benchmark results

Started: 2026-11-30T13:49:57.072414+00:00

Complete: True; attempts: 1250/1250.

| Model | Valid / planned | Median ms | Mean ms | p95 ms | Correct / valid | Accuracy | Macro F1 | Errors | Skipped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| microsoft-microsoft-decision-1.1 | 50/50 | 315.0 | 533.0 | 414.9 | 47/50 | 94.0% | 94.0% | 0 | 0 |
| perplexity-pplx-decider-flash-v1.3-free | 50/50 | 221.5 | 260.5 | 408.9 | 47/50 | 94.0% | 93.8% | 0 | 0 |
| perplexity-pplx-decider-v1.3-free | 50/50 | 292.6 | 301.0 | 350.2 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| google-gemini-decision-1 | 50/50 | 434.8 | 540.7 | 998.5 | 48/50 | 96.0% | 96.0% | 0 | 0 |
| nace-ai-drex-max-finance | 50/50 | 1529.9 | 1590.8 | 2143.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| morph-reflex | 50/50 | 271.7 | 289.2 | 373.7 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| liquid-d1-ultra-latest | 50/50 | 285.4 | 295.6 | 351.0 | 48/50 | 96.0% | 96.1% | 0 | 0 |
| liquid-d1-latest | 50/50 | 291.2 | 332.8 | 611.4 | 46/50 | 92.0% | 91.9% | 0 | 0 |
| baseten-mammoth-1 | 50/50 | 268.7 | 308.9 | 356.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| baseten-elephant-1 | 50/50 | 258.2 | 262.4 | 283.4 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| nace-ai-drex-max | 50/50 | 767.4 | 911.3 | 1620.3 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| perplexity-pplx-decider-flash-latest | 50/50 | 195.7 | 203.5 | 251.5 | 48/50 | 96.0% | 96.0% | 0 | 0 |
| liquid-d1-ultra | 50/50 | 308.8 | 358.0 | 562.3 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| perplexity-pplx-decider-latest | 50/50 | 265.0 | 293.0 | 430.6 | 50/50 | 100.0% | 100.0% | 0 | 0 |
| scaledown-classify-1 | 50/50 | 363.9 | 417.8 | 622.1 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| nace-ai-drex-v2.0 | 50/50 | 295.8 | 329.0 | 548.0 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| microsoft-microsoft-decision-1 | 50/50 | 330.2 | 349.1 | 437.8 | 49/50 | 98.0% | 97.9% | 0 | 0 |
| nace-ai-drex-v1.5 | 50/50 | 276.8 | 332.2 | 554.9 | 47/50 | 94.0% | 94.1% | 0 | 0 |
| cloudflare-clef-omni | 50/50 | 227.4 | 249.8 | 362.8 | 47/50 | 94.0% | 93.9% | 0 | 0 |
| cloudflare-clef-flash | 50/50 | 317.7 | 363.3 | 600.4 | 45/50 | 90.0% | 89.9% | 0 | 0 |
| cloudflare-clef | 50/50 | 301.1 | 373.2 | 794.4 | 49/50 | 98.0% | 98.0% | 0 | 0 |
| togethercomputer-tev1-4b-experimental | 50/50 | 259.7 | 261.9 | 283.4 | 44/50 | 88.0% | 87.6% | 0 | 0 |
| upstage-solar-decide | 50/50 | 818.8 | 2777.6 | 12159.0 | 48/50 | 96.0% | 95.9% | 0 | 0 |
| typesafe-jev-latest | 50/50 | 217.0 | 220.4 | 255.1 | 49/50 | 98.0% | 98.1% | 0 | 0 |
| typesafe-jev-1.13 | 50/50 | 213.0 | 214.3 | 240.8 | 48/50 | 96.0% | 96.1% | 0 | 0 |

Latency includes request preparation, connection/TLS, server processing, transfer, and JSON parsing;
it excludes worker startup and validation, which are included separately in wall_ms.
Warmups and errors are excluded from latency statistics; accuracy uses valid labels only.
Macro F1 gives each declared label equal weight; zero-denominator class scores are zero.
Per-class precision, recall, F1, confusions, and every incorrect classification are in results.json.
This is a descriptive sample from one machine, not a general model ranking.
