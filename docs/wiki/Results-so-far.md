# Results so far (exploratory, development data only)

These numbers come from 21 development sleeping beauties and 4 practice problems (run `20261120T194454Z_explore_23274f`). They are **not** findings. The confirmatory test runs on the 78 locked papers and the 20 preregistered problems.

## In plain words
The tool found 8 of the 21 hidden papers in its top 10, far above luck (1%). Plain search also found 8, so the AI reading did not add extra finds on this small sample, though it ranked the papers higher on average. On practice problems, the AI judges rated the tool's picks clearly above random old papers.

| Measure | Result |
|---|---|
| Hit@10: random / BM25 / dense / hybrid / engine | 0 / 3 / 6 / 8 / 8 of 21 |
| Engine vs chance | p = 1.8 × 10^-11 (Wilson 95% CI 21-59%) |
| Engine vs hybrid (H1b preview) | 1 discordant each way, p = 0.75 |
| MRR engine vs hybrid | 0.254 vs 0.197 |
| Recognised by the engine model | 14 of 21; all 8 engine hits among them (hybrid search shows the same split, 7 of 8) |
| Disguised-text check | no loss (mean rank 4.67 vs 4.44, p = 0.51) |
| Known-answer gate (AUC) | engine 0.80, gpt-oss-120b 0.80, gpt-oss-20b 0.87, ALLaM 0.66: all passed |
| Forward mean applicability | engine 3.10, same-pool random 2.18, global random 1.45 |
| Forward hits | 4/20 vs 0/20 vs 0/20 |
| Judge agreement (alpha) | applicability 0.559, novelty 0.217 |
| Self-checks | 11 of 11 passed |

Charts: `docs/figures/` in the repository. Full report: `runs/WakeUpEngine_Full_Exploratory_Report_2026-11-20.pdf`.

All benchmark tables with every baseline: `BENCHMARKS.md` in the repository (written from the result files by `tools/make_benchmarks.py`).
