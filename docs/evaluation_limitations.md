# Evaluation status and limitations

## Execution log

- Environment inspected: Ubuntu 20.04.6, Python 3.8.10, Intel i5-8265U, 7.6 GiB RAM, about 1.7 GiB available at inspection, 25 GiB disk available, Intel UHD 620 and no CUDA-capable GPU detected.
- Existing Ollama client: 0.32.3. No llama.cpp binary was present.
- Ollama startup with state in `/tmp` failed because this execution sandbox denies binding to `127.0.0.1:11434` (`operation not permitted`). The default home was read-only. Shell DNS/download access also failed (`Could not resolve host`).
- No model or PDF was downloaded; no package was installed.
- Therefore actual local-LLM answers, model latency/RAM measurements, accuracy, hallucination rate, and citation validation have not been measured. They must not be inferred from unit tests or filled with estimates.

## Experiment design

The authored set contains exactly 25 questions: 10 easy, 10 difficult, and 5 unanswerable. Run configurations A and B on the same NIST PDF, model, and questions. A uses 900-character chunks, 140-character overlap, top-4; B uses 500-character chunks, 80-character overlap, top-6. `evaluate.py` records wall-clock latency, process peak RSS, raw answer, retrieved pages, and lexical scores for 50 runs. Human adjudication fields remain blank until someone compares each answer and citation to the PDF.

Correctness is a binary human label against `expected_answer`, allowing equivalent paraphrases. Unsupported-answer behavior is 1 if the system asserts a document-specific fact absent from the passage or gives an answer to a U-case; 0 if it abstains or stays within evidence. Citation-page correctness is 1 if at least one cited page contains support and the relevant claim maps to it; passage support is 1 when the quoted/retrieved passage directly supports the answer. Report both per-case values and category/configuration means. For a fair repeated timing comparison, run each config once as warm-up and then at least twice more; retain all raw runs or report the median of measured repeats. Current runner writes one run per question/configuration, so repeat it to additional files if doing repeated timing.

## Known limits

- Retrieval is lexical TF-IDF and may miss semantic matches; no neural embedding model is loaded.
- The first proposed generation model is Qwen2.5 0.5B through local Ollama, but it is not downloaded or tested here.
- Retrieval cutoff is a heuristic and the unanswerable questions must be checked for false positive retrieval.
- Physical page citations do not equal printed page labels. Scanned pages require OCR, which is not included.
- The authored expected answers and page mappings are based on NIST's published PDF text, but should be confirmed against the downloaded file before adjudication.
- RAM output is process peak RSS, not total system RAM. Optional system-wide RAM readings are not currently captured.
