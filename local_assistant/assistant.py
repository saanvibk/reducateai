from .retrieval import TfidfIndex
from .ollama import generate


NOT_FOUND = "I could not find an answer to that question in the document."


def answer(question, chunks, config, model="qwen2.5:0.5b-instruct", generator=generate):
    index = chunks if isinstance(chunks, TfidfIndex) else TfidfIndex(chunks)
    hits = index.query(question, config.top_k)
    if not hits or hits[0][0] < config.min_score:
        return {"answer": NOT_FOUND, "sources": [], "retrieval_score": hits[0][0] if hits else 0.0}
    evidence = "\n\n".join("[Page %d]\n%s" % (chunk.page, chunk.text) for _, chunk in hits)
    prompt = (
        "Answer only from the evidence below. If it does not contain the answer, say exactly: "
        + NOT_FOUND + " Do not use outside knowledge. Be concise. Do not invent page numbers.\n\n"
        + "EVIDENCE:\n" + evidence + "\n\nQUESTION: " + question + "\nANSWER:"
    )
    response = generator(prompt, model=model)
    return {"answer": response or NOT_FOUND,
            "sources": [{"page": c.page, "passage": c.text, "score": score} for score, c in hits],
            "retrieval_score": hits[0][0]}
