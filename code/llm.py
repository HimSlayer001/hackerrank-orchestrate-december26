"""One model call through the local Claude Code CLI (`claude -p`). Logs usage for the usage report.

shortcut: uses the signed-in Claude CLI instead of an API key; swap `call` for the anthropic SDK if a key is available.
"""
import json
import os
import re
import subprocess
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
USAGE_LOG = Path(os.environ.get("USAGE_LOG", ROOT / "runs" / "usage.jsonl"))
_lock = threading.Lock()


def call(prompt, system, model="sonnet", tag="", tools="", add_dir=None, timeout=600, retries=2):
    cmd = ["claude", "-p", "--model", model, "--output-format", "json", "--system-prompt", system,
           "--tools", tools, "--strict-mcp-config", "--disable-slash-commands", "--setting-sources", "",
           "--no-session-persistence"]
    if tools:
        cmd += ["--allowedTools", tools]
    if add_dir:
        cmd += ["--add-dir", str(add_dir)]
    last = None
    for attempt in range(retries + 1):
        t0 = time.time()
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout, cwd=add_dir or ROOT)
            d = json.loads(p.stdout)
        except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
            last = e
            continue
        _log(tag, model, d, time.time() - t0)
        if not d.get("is_error"):
            return d["result"]
        last = RuntimeError(d.get("result"))
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"model call failed for {tag}: {last}")


def _log(tag, model, d, secs):
    rec = {"tag": tag, "model_alias": model, "secs": round(secs, 1), "cost_usd": d.get("total_cost_usd"),
           "models": {k: {f: v.get(f) for f in ("inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens", "costUSD")}
                      for k, v in (d.get("modelUsage") or {}).items()},
           "turns": d.get("num_turns"), "is_error": d.get("is_error")}
    USAGE_LOG.parent.mkdir(parents=True, exist_ok=True)
    with _lock, open(USAGE_LOG, "a") as f:
        f.write(json.dumps(rec) + "\n")


def parse_json(text):
    """Take the first JSON object or array in a model reply (models sometimes wrap it in a code fence)."""
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    s = m.group(1) if m else text
    start = min([i for i in (s.find("{"), s.find("[")) if i >= 0], default=0)
    return json.JSONDecoder(strict=False).raw_decode(s[start:])[0]
