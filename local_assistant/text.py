import re
from dataclasses import dataclass
from .pdf import Page


@dataclass(frozen=True)
class Chunk:
    page: int
    text: str


def clean(text):
    text = text.replace("\u00ad", "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_pages(pages, size=900, overlap=140):
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("Require size > overlap >= 0")
    out = []
    for page in pages:
        text = clean(page.text)
        if not text:
            continue
        start = 0
        while start < len(text):
            end = min(len(text), start + size)
            if end < len(text):
                boundary = text.rfind(" ", start + size // 2, end)
                if boundary > start:
                    end = boundary
            segment = text[start:end].strip()
            if segment:
                out.append(Chunk(page.number, segment))
            if end == len(text):
                break
            start = max(start + 1, end - overlap)
    return out
