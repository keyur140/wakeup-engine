# How to run

You need Python 3.10 or newer. Everything is free.

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt                          # exact versions: requirements.lock
python -m pytest -q                                      # offline tests
python run.py selftest                                   # whole pipeline on synthetic data
python run.py validate                                   # synthetic worlds with known answers
cp .env.example .env                                     # add GROQ_API_KEY (free) and optional OPENALEX_API_KEY
python run.py verify runs/20261120T194454Z_explore_23274f   # re-check every hash of the exploratory run
python run.py confirm                                    # the preregistered confirmatory run
```

- `confirm` refuses to start unless all 28 frozen files match the freeze (`MATCHES_FREEZE`).
- Free API limits pause the run. Run the same command again later: every finished call is cached and is not repeated.
- Every run writes a folder `runs/<time>_<command>_<id>/` with a PDF report, a log, a manifest, every AI prompt and reply, and SHA-256 sums.
