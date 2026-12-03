# Methods

## In plain words
We hide one famous late-bloomer paper among 1,000 old papers. We describe the problems scientists had the year before it became famous, and see whether the tool picks it out. Then we ask the tool for forgotten pre-1990 papers that could help with 20 antibiotic-resistance problems. Three AI judges rate the papers blind, without knowing which ones the tool picked.

## Sleeping beauties
- Seeded sample of 6,000 OpenAlex articles (1900-1985, at least 100 citations, with abstract).
- Beauty coefficient *B*, peak year and awakening time computed exactly as in Ke et al. (2015).
- Eligible: slept at least 10 years, woke 1950-2018, peak at least 20 citations a year, *B* at least 50. Top 100 by *B* selected.
- SHA-256 lock: 20% development (21 papers), 80% confirmatory (79 papers; 78 after the pre-registration exclusion D20).

## Back-test
1. Waking field = most common OpenAlex topic among papers citing the sleeping beauty in years Y to Y+3.
2. Need statement = the engine model summarises the open problems from up to 20 abstracts of year Y-1 that do not cite the sleeping beauty. It names no solutions.
3. Candidate set = the sleeping beauty + 999 decoys (same field, published within 3 years of it).
4. Five methods rank the same set: random, BM25, dense embeddings (BAAI/bge-small-en-v1.5), hybrid (reciprocal-rank fusion, k = 60), and the **engine** (hybrid, then the top 50 re-scored 0-10 by qwen/qwen3.8-27b).
5. **Hit** = true paper in the top 10 of 1,000 (chance 1%).

## Forward test
- 20 preregistered antibiotic-resistance problems. Pre-1990 OpenAlex papers with 25 or fewer citations ("forgotten").
- Per problem: 5 engine picks, 5 random papers from the same pool, 5 random global old papers.
- 3 judges from a different model family (openai/gpt-oss-120b, openai/gpt-oss-20b, allam-2-7b) rate applicability and novelty (1-5), blind.

## Hypotheses (one-sided, alpha 0.05)
| | Hypothesis | Test |
|---|---|---|
| H1a | Engine hit@10 above chance | Exact Poisson-binomial |
| H1b | Engine hit@10 above hybrid search | Exact McNemar |
| H2 | Engine picks more applicable than same-pool random | Stratified permutation |
| H3 | Engine picks above global random | Stratified permutation |
| H4 | Engine above BM25 and dense alone | Exact McNemar |
| S1 | Engine hit@10 above chance on papers the model does not recognise | Exact binomial |

H1a/H1b are Holm-corrected together, and so are H2/H3. The full plan is in the registration.
