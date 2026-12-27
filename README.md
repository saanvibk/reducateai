# Local document assistant (assignment project)

This repository contains a small local RAG CLI and the assignment research/evaluation artifacts. It makes no paid API calls. PDF extraction uses the installed `pdftotext` utility; retrieval uses an in-process TF-IDF vectorizer implemented with Python's standard library; generation uses a local Ollama server.

## Current status

The source and offline unit tests are complete. The execution sandbox used while preparing this project prevents localhost socket binding and external downloads. As a result, no model or PDF could be installed here and model-backed evaluation measurements are **not available**. `evaluation/questions.csv` contains exactly 25 authored cases and empty actual-result fields. Do not treat those blanks as zero scores. Run the experiment on the laptop to fill them.

The selected first model is `qwen2.5:0.5b-instruct` (instruction-tuned, 0.5B parameters). Ollama lists the 0.5B Qwen2.5 artifact at 398 MB; this is a conservative starting point for 8 GB RAM. The installed manifest is authoritative for the exact tag size. No 1.5B model is downloaded by this project. Use the alternate retrieval configuration for the required comparison; both configurations use the same model so only chunking/retrieval changes.

## Requirements

- Python 3.8 or newer
- Ollama installed locally
- `pdftotext` from Poppler (`poppler-utils` on Ubuntu)
- Optional: `psutil` for process/system memory measurements; without it, evaluation records memory as unavailable

No Python packages are required by the assistant. Tests use `unittest`.

## Setup and run

1. Install Poppler utilities if `pdftotext -v` is unavailable.
2. Start Ollama, then run `ollama pull qwen2.5:0.5b-instruct`. This downloads only the selected small model. Keep other large models unloaded.
3. Download the NIST AI RMF 1.0 PDF from the official source linked in `docs/document_sources.md` and save it as `data/NIST.AI.100-1.pdf` (or provide another PDF with at least 40 pages).
4. Check pages: `pdfinfo data/NIST.AI.100-1.pdf | rg Pages`.
5. Ask a question: `python3 -m local_assistant.cli --pdf data/NIST.AI.100-1.pdf`
6. Run evaluation: `python3 -m local_assistant.evaluate --pdf data/NIST.AI.100-1.pdf --questions evaluation/questions.csv --output evaluation/results.csv`.

The CLI prompts for questions until Ctrl-C. It prints the answer, source page(s), and retrieved passage(s). If the lexical retriever finds no usable evidence, generation is skipped and the assistant says the document does not contain the answer.

## Architecture

`pdf.py` extracts each physical PDF page and retains its 1-based page number. `text.py` normalizes whitespace and splits each page into overlapping chunks. `retrieval.py` builds corpus-local TF-IDF sparse vectors (local embeddings) and ranks chunks with cosine similarity. `ollama.py` sends only retrieved passages and the question to the local Ollama HTTP API. `assistant.py` applies a retrieval threshold and returns source passages with the model response. No document content leaves the machine.

Configuration A uses 900-character chunks, 140-character overlap, and top-4 retrieval. Configuration B uses 500-character chunks, 80-character overlap, and top-6 retrieval. These are a controlled retrieval comparison, not a claim that B is better. The two use identical document, questions, model, and prompt.

## Evaluation method

The CSV has exactly 10 easy, 10 difficult, and 5 intentionally unanswerable questions. Correctness, unsupported claims, citation page, passage support, elapsed seconds, and peak RSS are designed to be recorded per run and configuration. Retrieval-quality and generation-quality scores require human review against the expected answer and passage. The evaluation runner records raw answers and timing; it does not silently invent correctness labels. Fill adjudication columns only after checking the source PDF.

This laptop currently has only about 1.7 GiB RAM available, so close memory-heavy applications before running. CPU inference will be slow. TF-IDF is lexical and can miss semantic paraphrases. NIST AI RMF is a 2023 framework document; it is a test corpus, not an Indian campus policy guide. Scanned PDFs need OCR, which is not included.

## Tests

`python3 -m unittest discover -s tests -v` checks parsing/chunking/retrieval and the abstention path without needing Ollama or network access. A successful unit test does not mean model-backed answers have been evaluated.

## Assignment files

- `evaluation/questions.csv`: 25 question cases and expected answers/evidence; actual fields intentionally blank pending execution.
- `evaluation/results.csv`: populated by the evaluation runner.
- `docs/university_scoring.csv`: research and scoring sheet, with explicit source links and unavailable fields.
- `docs/evaluation_limitations.md`: run log and honest status.
- `docs/demo_script.md`: three-minute demo script.
- `docs/tools_and_time.md`: tools and time log (time estimates are clearly labeled as estimates until actually tracked).
