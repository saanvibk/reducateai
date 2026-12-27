"""PDF text extraction with physical page numbers, using Poppler's pdftotext."""
from dataclasses import dataclass
import shutil
import subprocess


@dataclass(frozen=True)
class Page:
    number: int
    text: str


def extract_pages(path):
    if not shutil.which("pdftotext"):
        raise RuntimeError("pdftotext is required; install Poppler utilities.")
    proc = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if proc.returncode:
        raise RuntimeError(proc.stderr.decode("utf-8", "replace").strip())
    parts = proc.stdout.decode("utf-8", "replace").split("\f")
    if parts and not parts[-1].strip():
        parts.pop()
    return [Page(i + 1, text) for i, text in enumerate(parts)]
