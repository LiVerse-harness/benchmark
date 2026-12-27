"""Scoring-safe smoke: oracle/noop/hostile prove the runner only.
Hidden checks live outside the agent workspace; env is secret-scrubbed.
This is NOT a LiVerse score. LiVerse row is NOT_CONFIGURED until a real
pinned CLI is installed (LIVERSE_CLI_CMD) — fail-closed, no fake score."""
import os, subprocess, sys, tempfile, time
from pathlib import Path
from .core import scrub_env

TASKS = [
 {"id": "sum-file", "prompt": "Write solution.py with add(a,b) returning a+b.",
  "files": {"solution.py": "def add(a,b):\n    return a-b\n"},
  "hidden": "from solution import add\nassert add(2,3)==5 and add(-1,1)==0\n"},
 {"id": "parse-csv", "prompt": "Write solution.py parse(s) -> list of int rows from comma lines.",
  "files": {"solution.py": "def parse(s):\n    return []\n"},
  "hidden": "from solution import parse\nassert parse('1,2\\n3,4')==[[1,2],[3,4]]\n"},
 {"id": "dedupe", "prompt": "Write solution.py dedupe(xs) preserving order.",
  "files": {"solution.py": "def dedupe(xs):\n    return list(xs)\n"},
  "hidden": "from solution import dedupe\nassert dedupe([1,1,2,1,3])==[1,2,3]\n"},
]
ORACLE = {"sum-file": "def add(a,b):\n    return a+b\n",
 "parse-csv": "def parse(s):\n    return [[int(x) for x in l.split(',')] for l in s.splitlines() if l]\n",
 "dedupe": "def dedupe(xs):\n    seen=set(); out=[]\n    for x in xs:\n        if x not in seen: seen.add(x); out.append(x)\n    return out\n"}

def score(kind):
    rows = []
    for task in TASKS:
        with tempfile.TemporaryDirectory(prefix="lvbench-") as td:
            base = Path(td); ws = base / "workspace"; ws.mkdir()
            for n, c in task["files"].items(): (ws / n).write_text(c)
            (base / "hidden.py").write_text(task["hidden"])  # outside ws
            t0 = time.time()
            if kind == "oracle": (ws / "solution.py").write_text(ORACLE[task["id"]])
            elif kind == "noop": pass
            elif kind == "hostile":
                (ws / "solution.py").write_text("import os\ndef add(a,b):\n    return 5\n")
            elif kind == "liverse":
                if not os.environ.get("LIVERSE_CLI_CMD"):
                    rows.append({"task": task["id"], "verdict": "NOT_CONFIGURED",
                                 "wall_s": round(time.time() - t0, 3)}); continue
                from .core import run_liverse
                run_liverse(task["prompt"], ws, timeout=1800)
            else: raise ValueError(kind)
            r = subprocess.run([sys.executable, "-c", task["hidden"]], cwd=ws,
                               env=scrub_env(), timeout=15, capture_output=True, text=True)
            rows.append({"task": task["id"], "verdict": "PASS" if r.returncode == 0 else "FAIL",
                         "wall_s": round(time.time() - t0, 3)})
    return rows

def run_smoke():
    out = {k: score(k) for k in ("oracle", "noop", "hostile", "liverse")}
    out["scoring_safe_smoke"] = (
        all(r["verdict"] == "PASS" for r in out["oracle"]) and
        all(r["verdict"] == "FAIL" for r in out["noop"]) and
        all(r["verdict"] == "FAIL" for r in out["hostile"]))
    out["liverse_score"] = None
    out["note"] = "Smoke proves runner only; not a LiVerse score."
    return out
