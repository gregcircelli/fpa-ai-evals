# Frozen scorer for the held-out set

Held-out results (`cases_holdout/`, seed 2) are only comparable when scored with this scorer version.

- **Scorer version:** v1.1
- **Frozen at commit:** `4d940261786444a34c826216910fe9fe10eb8786` ("Scorer v1.1: fix parsing gaps found in Claude run 1")
- **`src/fpa_evals/scoring.py` SHA-256:** `83cc13815bb095f5ba8b108ecfe23b5fa9b8a015a386cdd9bbdab8562ccbbb53`

Rules:

- Don't change scoring.py, report.py, cases.py, engine.py or baselines.py while the held-out set is in use. A test checks scoring.py against the hash above.
- Don't tune the scorer on held-out responses. Scorer gaps found there get fixed on the dev set (`cases/`) as a new scorer version, and the held-out set is then re-scored and reported under both versions.
- Never open `cases_holdout/*/answer_key.yaml` in a session that will write held-out responses.
