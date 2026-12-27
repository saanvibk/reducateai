from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    name: str
    chunk_chars: int
    overlap_chars: int
    top_k: int
    min_score: float


CONFIGS = {
    "A": Config("A", 900, 140, 4, 0.025),
    "B": Config("B", 500, 80, 6, 0.025),
}
