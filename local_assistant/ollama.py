"""Minimal standard-library client for a local Ollama server."""
import json
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen


def generate(prompt, model="qwen2.5:0.5b-instruct", host="http://127.0.0.1:11434", timeout=180):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                       "options": {"temperature": 0, "num_ctx": 4096}}).encode()
    req = Request(host.rstrip("/") + "/api/generate", data=body,
                  headers={"Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (URLError, HTTPError, TimeoutError) as exc:
        raise RuntimeError("Cannot reach local Ollama. Start Ollama and pull the configured model: %s" % exc)
    return payload.get("response", "").strip()
