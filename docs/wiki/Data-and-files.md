# Data and files

| What | Where |
|---|---|
| Code, config, prompts | `wakeup/`, `config/`, `run.py` (MIT) |
| Preregistration | `prereg/` + [osf.io/h948r](https://osf.io/h948r/) |
| Freeze manifest, frozen sample, gate decisions | `prereg/FREEZE_MANIFEST.json`, `prereg/frozen_sample.json`, `prereg/gate_frozen.json` |
| Exploratory run (all logs, AI calls, hashes) | `runs/20261120T194454Z_explore_23274f/` |
| Cached OpenAlex and AI responses | `data/cache/` |
| Reports | exploratory, validation and "What we found" PDFs |
| Paper (preprint) | `docs/preprint/` |
| Release zip at registration | `wakeup-engine-v0.2.0-frozen-2026-11-27.zip`, SHA-256 `709f653db6092e1b3ed8b4b9d87ddab3abade4577903c62b9a2599ee28cde5f3` |

Check any run with `python run.py verify runs/<run folder>`.
Licences: code MIT; data, reports and figures CC BY 4.0; OpenAlex data CC0.
