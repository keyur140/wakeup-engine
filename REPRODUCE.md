# How to reproduce Wake-up Engine (v0.2.0)

**Author:** KEYUR SHAILESHKUMAR PATEL · ORCID https://orcid.org/0009-0008-5261-043X
**Affiliations:** 1) MSc Artificial Intelligence student, Department of Computer Science, Brunel University London, UK; 2) Independent researcher
*Conducted independently; not an official Brunel University London project.*

This page lets anyone check or rebuild this study years from now, without contacting the author.

## 1. Where everything is kept

| What | Where | Fingerprint |
|---|---|---|
| Preregistration | https://osf.io/h948r/ · DOI 10.17605/OSF.IO/H948R | freeze bundle `508bdc28f784e952aabe07a1e628b24bfa6c2f4695e94a103f6e7761313b9a18` |
| Every file, unzipped (permanent copy) | https://osf.io/qn7f3/ · DOI 10.17605/OSF.IO/QN7F3 | `MANIFEST_SHA256.txt` inside the deposit |
| Code | https://github.com/keyur140/wakeup-engine | `MANIFEST_SHA256.txt` in this repo |
| Software archive (Zenodo) | https://doi.org/10.5281/zenodo.25073846 (GitHub release v0.2.0); each later release gets its own DOI; metadata in `.zenodo.json` and `CITATION.cff` | — |
| Frozen release zip | `wakeup-engine-v0.2.0-frozen-2026-11-27.zip` (in the OSF deposit) | `709f653db6092e1b3ed8b4b9d87ddab3abade4577903c62b9a2599ee28cde5f3` |

## 2. Exact software

- Python 3.13 (the exploratory run used 3.13.18 on Linux x86_64).
- Packages: `pip install -r requirements.lock` (exact pinned versions).
- The full `pip freeze` of the machine that made the exploratory run is in `runs/20261120T194454Z_explore_23274f/environment.json`.

## 3. Models (all open-weight)

| Role | Model | Served by |
|---|---|---|
| Engine (reads and ranks) | `qwen/qwen3.8-27b` | Groq API (free tier) |
| Judges (panel of 3, different family) | `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `allam-2-7b` | Groq API |
| Embeddings (search) | `BAAI/bge-small-en-v1.5` | runs locally |

**Honest note on model hashes.** The language models were called through a hosted API, which does not publish a weight file hash, so a hosted model could change silently over time. The study protects against this in three ways:
1. Every AI reply is saved in `data/cache/llm/` and logged with its SHA-256 in each run's `llm_calls.jsonl` (check C1). Re-running with the cache gives byte-identical answers at no cost.
2. `python run.py drift-check runs/<id>` re-asks a sample of recorded calls and reports how many answers changed.
3. The model names and settings are part of the frozen, hashed `config/study.yaml`.

The exact Hugging Face revision of `BAAI/bge-small-en-v1.5` was not recorded in v0.2.0. It will be pinned in the next version.

## 4. Fixed randomness

- Master seed: `20261026` (in `config/study.yaml`, frozen).
- Every random step uses a seed derived from it: the OpenAlex sample, the 20/80 development/confirmatory split (SHA-256 of seed and OpenAlex ID), per-item seeds, bootstrap and permutation tests.
- All AI calls use temperature 0 and fixed prompts (`wakeup/prompts.py`).

## 5. Commands

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.lock

# Check this copy of the code is untouched
python tools/make_manifest.py --check        # every file against MANIFEST_SHA256.txt
python tools/make_benchmarks.py --check      # BENCHMARKS.md against the saved result files

# Offline, no keys needed
python run.py selftest
python run.py validate

# Check a finished run (no keys needed)
python run.py verify runs/20261120T194454Z_explore_23274f
#   expected: "All files verified." and checks C1 to C11 all "pass"

# Check the preregistered files still match the freeze (no keys needed)
python -c "from wakeup.runlog import check_against_freeze as c; print(c()['status'])"
#   expected: MATCHES_FREEZE

# Re-ask recorded AI calls (needs a free GROQ_API_KEY in .env)
python run.py drift-check runs/20261120T194454Z_explore_23274f
```

Warning: `python run.py confirm` is the one-time confirmatory test. Run it only as described in the preregistration.

Results of these checks on 2026-12-10: verify gave "All files verified." with C1 to C11 all pass, and the freeze check gave MATCHES_FREEZE.

## 6. Keeping this page up to date

After any new result, run `python tools/make_benchmarks.py`. After any change to the repository, run `python tools/make_manifest.py` and commit the new `MANIFEST_SHA256.txt` with the change.
