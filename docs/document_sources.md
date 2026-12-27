# Document source and provenance

The evaluation corpus selected for this assignment is NIST AI 100-1, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, January 2023. The official NIST publication page is <https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10>; the official PDF is <https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf>.

The PDF's contents page runs through printed page 42, with cover and front matter before the numbered body. It is therefore a document with more than 40 physical pages. Evaluation page numbers in `questions.csv` refer to physical PDF pages (as emitted by `pdftotext`), not printed page labels. Download the official PDF before running the CLI; it is not bundled because shell network access was unavailable during this work.

The source is a general voluntary AI risk framework, chosen because its claims and section structure are publicly documented and support a testable grounded-QA task. It is not an Indian university policy document.
