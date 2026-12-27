# Configuration comparison

| Setting | Configuration A | Configuration B |
|---|---:|---:|
| Chunk size | 900 characters | 500 characters |
| Overlap | 140 characters | 80 characters |
| Retrieved passages | 4 | 6 |
| Similarity | Corpus-local TF-IDF cosine | Corpus-local TF-IDF cosine |
| Model | qwen2.5:0.5b-instruct | qwen2.5:0.5b-instruct |

The comparison changes chunking and top-k while holding the PDF, authored question set, retrieval algorithm, prompt, and model constant. This isolates a retrieval configuration change, although both chunking and top-k change together, so the experiment cannot attribute a difference to just one of them.

**Measured comparison:** unavailable in this preparation session. The environment refused Ollama's localhost port bind and external downloads failed at DNS resolution. No actual model answers, latency, model/server RAM, accuracy, hallucination rate, or citation score are reported. Run the evaluator twice (once per config is already included in one call) after Ollama and the PDF are available; the script records 50 raw rows. Human-review the empty adjudication columns before calculating accuracy or citation rates.
