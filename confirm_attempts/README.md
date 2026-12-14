# Confirmatory run: working state

Author: KEYUR SHAILESHKUMAR PATEL · ORCID https://orcid.org/0009-0008-5261-043X
Conducted independently; not an official Brunel University London project.

This branch holds the working state of the one-time confirmatory run (preregistration https://doi.org/10.17605/OSF.IO/H948R).
It is written by the workflow `.github/workflows/confirm.yml` on the main branch.

- `data/cache/`: every AI reply and OpenAlex response, so each attempt resumes exactly where the last one stopped.
- `runs/`: one folder per attempt. Only the last, completed attempt holds the final results.
- `confirm_attempts/`: the console log of every attempt.

History: the run was started on 2026-12-14 05:18 UTC in a cloud session, which stopped it twice after a few minutes
(attempts `cloud_1` and `cloud_2`, reached item 3 of 79). It then moved to GitHub Actions. No frozen file was changed
and no partial result was inspected.
