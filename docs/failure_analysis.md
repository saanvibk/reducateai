# Failure analysis status

The assignment asks for the three worst observed failures. No model-backed run could be executed in the preparation environment: local Ollama socket binding was denied and the model/PDF could not be downloaded. Therefore there are no observed system answers to rank, and naming three as actual failures would be fabricated.

After running both configurations, sort the 50 rows in `evaluation/results.csv` by incorrect answer, unsupported claim, then wrong citation. For the three worst rows, record question ID, actual answer, expected answer/page, what failed, likely cause, and a proposed change. The evaluation sheet includes `reviewer_notes` for that evidence.

These are **risks to inspect**, not observed failures:

1. **Unanswerable query receives a response.** Likely cause: lexical overlap raises a relevant but insufficient passage above the fixed cutoff. Improvement: inspect false-positive U-cases, tune a threshold on a separate calibration set, and require answer claims to map to cited passages.
2. **Correct topic, wrong page or incomplete answer.** Likely cause: page-local chunk boundaries split related statements and TF-IDF prefers a term-heavy passage. Improvement: add section-aware chunks or a second-pass page reranker; verify against the expected passage.
3. **Small-model instruction drift or answer blending.** Likely cause: 0.5B model capacity and multiple retrieved passages. Improvement: lower context noise, ask for a short answer with one citation per claim, and if RAM permits test a larger <4B model as a separate configuration after the baseline.

Do not label these as the assignment's three worst failures until measured rows support that conclusion.
