"""Corpus-local TF-IDF sparse-vector embeddings; vectors are retained in the index."""
import math
import re
from collections import Counter

TOKEN = re.compile(r"[a-z0-9]+", re.I)


def tokens(text):
    return TOKEN.findall(text.lower())


class TfidfIndex:
    """Build once per document/configuration and retain chunk vectors for each query."""

    def __init__(self, chunks):
        self.chunks = list(chunks)
        self.docs = [tokens(c.text) for c in self.chunks]
        self.df = Counter(t for doc in self.docs for t in set(doc))
        self.n = len(self.docs)
        self.vectors = [self._vector(doc) for doc in self.docs]
        self.norms = [math.sqrt(sum(x * x for x in vec.values())) for vec in self.vectors]

    def _vector(self, words):
        counts = Counter(words)
        vector = {}
        for term, count in counts.items():
            if term in self.df:
                idf = math.log(1.0 + (self.n + 1.0) / (self.df[term] + 1.0))
                vector[term] = (1.0 + math.log(count)) * idf
        return vector

    def query(self, question, top_k=4):
        qv = self._vector(tokens(question))
        qnorm = math.sqrt(sum(x * x for x in qv.values()))
        if not qnorm:
            return []
        ranked = []
        for chunk, dv, norm in zip(self.chunks, self.vectors, self.norms):
            score = sum(qv[t] * dv.get(t, 0.0) for t in qv) / (qnorm * norm) if norm else 0.0
            if score > 0:
                ranked.append((score, chunk))
        ranked.sort(key=lambda pair: pair[0], reverse=True)
        return ranked[:top_k]


def retrieve(query, chunks, top_k=4):
    """Convenience helper for single-shot use; assistants should retain TfidfIndex."""
    return TfidfIndex(chunks).query(query, top_k)
