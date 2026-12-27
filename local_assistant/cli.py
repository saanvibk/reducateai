import argparse
from .config import CONFIGS
from .pdf import extract_pages
from .text import split_pages
from .retrieval import TfidfIndex
from .assistant import answer


def main():
    parser = argparse.ArgumentParser(description="Ask questions of a local PDF using local Ollama.")
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--config", choices=CONFIGS, default="A")
    parser.add_argument("--model", default="qwen2.5:0.5b-instruct")
    args = parser.parse_args()
    pages = extract_pages(args.pdf)
    if len(pages) < 40:
        raise SystemExit("PDF has %d pages; provide a document with at least 40 pages." % len(pages))
    cfg = CONFIGS[args.config]
    chunks = split_pages(pages, cfg.chunk_chars, cfg.overlap_chars)
    index = TfidfIndex(chunks)
    print("Loaded %d pages and %d stored local TF-IDF vectors (config %s). Ask a question; Ctrl-C exits." % (len(pages), len(chunks), cfg.name))
    while True:
        try:
            question = input("\nQuestion> ").strip()
        except EOFError:
            break
        if not question:
            continue
        result = answer(question, index, cfg, args.model)
        print("\n" + result["answer"])
        for src in result["sources"]:
            print("\nSource: physical PDF page %d (retrieval %.3f)\n%s" % (src["page"], src["score"], src["passage"]))


if __name__ == "__main__":
    main()
