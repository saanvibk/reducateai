
"""Run the same authored cases against two retrieval settings; write raw measurements."""
import argparse
import csv
import os
import resource
import subprocess
import time

from .assistant import answer
from .config import CONFIGS
from .pdf import extract_pages
from .text import split_pages
from .retrieval import TfidfIndex


def memory_mb():
    # Linux reports ru_maxrss in KiB. This is process peak RSS, not whole-system RAM.
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def ollama_rss_mb():
    """Approximate RSS of the local Ollama server/runner, or empty if unavailable."""
    try:
        import psutil
    except ImportError:
        return ""

    total = 0
    found = False

    for proc in psutil.process_iter(["pid", "name", "cmdline", "memory_info"]):
        try:
            name = (proc.info.get("name") or "").lower()
            cmd = " ".join(proc.info.get("cmdline") or []).lower()

            if proc.info["pid"] != os.getpid() and ("ollama" in name or "ollama" in cmd):
                total += proc.info["memory_info"].rss
                found = True

        except (psutil.NoSuchProcess, psutil.AccessDenied, TypeError):
            continue

    return "%.2f" % (total / (1024.0 * 1024.0)) if found else ""


def available_ram_mb():
    try:
        import psutil
        return "%.2f" % (psutil.virtual_memory().available / (1024.0 * 1024.0))
    except ImportError:
        return ""


def run(pdf, question_file, output, model):
    with open(question_file, newline="", encoding="utf-8") as f:
        questions = list(csv.DictReader(f))

    if len(questions) != 25:
        raise ValueError("Question set must contain exactly 25 rows; found %d" % len(questions))

    pages = extract_pages(pdf)

    if len(pages) < 40:
        raise ValueError("PDF must contain at least 40 physical pages")

    fields = [
        "config", "id", "difficulty", "question", "expected_answer", "actual_answer",
        "latency_seconds", "assistant_process_peak_rss_mb", "ollama_server_rss_mb",
        "available_ram_mb_after", "retrieved_pages", "retrieval_scores",
        "correctness_0_or_1", "unsupported_claims_0_or_1", "citation_page_correct_0_or_1",
        "passage_support_0_or_1", "reviewer_notes"
    ]

    rows = []

    for config_key, cfg in CONFIGS.items():
        print("Starting configuration %s..." % config_key, flush=True)

        chunks = split_pages(pages, cfg.chunk_chars, cfg.overlap_chars)
        index = TfidfIndex(chunks)

        for item in questions:
            print(
                "Processing %s - question %s/25" % (config_key, item["id"]),
                flush=True
            )

            started = time.perf_counter()
            before_ollama = ollama_rss_mb()

            try:
                result = answer(item["question"], index, cfg, model)

                print(
                    "Completed %s - question %s" % (config_key, item["id"]),
                    flush=True
                )

                actual = result["answer"]
                source_pages = ";".join(str(s["page"]) for s in result["sources"])
                scores = ";".join("%.4f" % s["score"] for s in result["sources"])

            except Exception as exc:
                # Preserve a row when local inference is unavailable.
                actual = "ERROR: " + str(exc)
                source_pages = ""
                scores = ""

            elapsed = time.perf_counter() - started
            after_ollama = ollama_rss_mb()

            rows.append({
                "config": config_key,
                "id": item["id"],
                "difficulty": item["difficulty"],
                "question": item["question"],
                "expected_answer": item["expected_answer"],
                "actual_answer": actual,
                "latency_seconds": "%.6f" % elapsed,
                "assistant_process_peak_rss_mb": "%.2f" % memory_mb(),
                "ollama_server_rss_mb": after_ollama or before_ollama,
                "available_ram_mb_after": available_ram_mb(),
                "retrieved_pages": source_pages,
                "retrieval_scores": scores,
                "correctness_0_or_1": "",
                "unsupported_claims_0_or_1": "",
                "citation_page_correct_0_or_1": "",
                "passage_support_0_or_1": "",
                "reviewer_notes": ""
            })

    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)

    with open(output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--questions", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--model", default="qwen2.5:0.5b-instruct")

    args = parser.parse_args()

    run(args.pdf, args.questions, args.output, args.model)


if __name__ == "__main__":
    main()

