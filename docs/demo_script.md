# Three-minute demo script

**0:00–0:25 — Problem.** Students and staff need answers across long policies and handbooks, but generic chatbots can invent facts and send documents to remote services. This demo shows a local assistant that grounds every answer in a document and can abstain.

**0:25–0:55 — Solution.** The assistant accepts a PDF of at least 40 pages. I selected NIST AI RMF 1.0 as a public test corpus. The design uses local PDF extraction, page-aware text chunks, local TF-IDF vectors, and a small Qwen2.5 0.5B instruction model through Ollama. No paid API is involved.

**0:55–1:30 — Architecture/demo.** Start Ollama and load the small model, then run `python3 -m local_assistant.cli --pdf data/NIST.AI.100-1.pdf`. Ask “What are the four AI RMF Core functions?” The assistant returns an answer and physical page/passage. Ask for a university cafeteria menu absent from the framework; the retrieval gate should abstain. Show that Configuration B changes chunk size, overlap, and top-k while holding the model constant.

**1:30–2:10 — Evaluation.** The test set has 10 easy, 10 difficult, and 5 unanswerable questions. Run both retrieval configurations and inspect latency, peak process RSS, raw answers, retrieved pages, and support. Correctness and citations require manual adjudication against the PDF. The submitted execution environment blocked Ollama's local port and external downloads, so model-backed measurements are pending and are not presented as results.

**2:10–2:40 — Campus research.** The accompanying sheet compares 25 UGC-listed private institutions using public evidence of AI/data-science capability, documented campus technology signals, and NIRF 2025 position. Scores are evidence indicators, not proof of procurement intent. Unknown evidence is marked unavailable; top candidates are explained in the sheet.

**2:40–3:00 — Limits/next step.** Lexical retrieval can miss paraphrases, a 0.5B model can struggle with multi-hop questions, and scanned PDFs need OCR. Next, run the supplied experiment on the unrestricted laptop, adjudicate every case, and revise the retrieval threshold from measured false positives and misses.
