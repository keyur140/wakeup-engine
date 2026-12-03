# Safeguards and integrity

## In plain words
We locked the rules and the test data with digital fingerprints before running the real test. That way nobody, including us, can quietly change anything afterwards.

- **Lock:** a SHA-256 rule on the OpenAlex ID decides the development and confirmatory papers.
- **Freeze:** 28 study files (config, problems, prompts, code, frozen sample, gate decisions) are fingerprinted in one bundle: `508bdc28f784e952aabe07a1e628b24bfa6c2f4695e94a103f6e7761313b9a18` (2026-11-27T15:13:50Z). `confirm` refuses to run if any of them changes.
- **Blinding:** anonymised titles and abstracts (no authors, eponyms, years, DOIs, URLs, IDs or "et al."). Judges rate one paper at a time and never learn which group it came from.
- **Known-answer gate:** each AI model must score real sleeping beauties above decoys first.
- **Recognition probe and disguised text:** these separate memory from reasoning.
- **Leak scan and 11 self-checks:** key numbers are recomputed a second way.
- **Every AI prompt and reply** is logged with SHA-256.

## Disclosed incidents
- **I21:** after the first freeze, a faulty test briefly started the confirmatory command. It partly processed confirmatory item W1993374508 (1 need summary, 29 decoy scores; the sleeping beauty was not scored and no result was seen). The item was excluded (D20) and the study re-frozen.
- **I22:** two convenience copies of the form answers were archived empty in the registration because of a script error. The registration's answer boxes are complete. Corrected copies are in the repository, and an OSF update discloses this.
