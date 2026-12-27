"""liverse-bench CLI.
  smoke                 oracle/noop/hostile prove runner; LiVerse fail-closed
  patch --instance ID --repo DIR --task TEXT [--out preds.jsonl]
                        SWE-bench Live/Lite: run LiVerse, append preds row
                        (git diff incl. untracked; appends, never overwrites)
  validate-preds FILE   preds.jsonl submission gate
  aider-probe           internal probe config (not rankable as harness)
  arena-config          single-model Arena config JSON
"""
import argparse, json, os, subprocess, sys
from pathlib import Path
from .core import run_liverse, NotConfigured, validate_single_model, DEFAULT_MODEL, ARENA_MODELS
from .preds import validate_preds

def smoke():
    from .smoke import run_smoke
    print(json.dumps(run_smoke(), indent=1)); return 0

def patch(a):
    repo = Path(a.repo)
    try:
        res = run_liverse(a.task, repo, model=a.model, timeout=a.timeout)
    except NotConfigured as e:
        print(json.dumps({"instance_id": a.instance, "model_patch": "", "error": str(e)})); return 3
    subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True)
    diff = subprocess.run(["git", "-C", str(repo), "diff", "--cached"],
                          capture_output=True, text=True).stdout
    row = {"instance_id": a.instance, "model_name_or_path": f"liverse/{a.model}",
           "model_patch": diff}
    with open(a.out, "a") as f: f.write(json.dumps(row) + "\n")
    print(json.dumps({"instance_id": a.instance, "patch_bytes": len(diff), "run": res})); return 0

def aider_probe(a):
    print(json.dumps({"probe": "aider-polyglot-internal", "rankable_as_harness": False,
      "reason": "Aider board ranks models-in-Aider, dormant 2025-11; internal probe only",
      "model": validate_single_model(a.model),
      "configured": bool(os.environ.get("LIVERSE_CLI_CMD")),
      "subset": "--num-tests 10 first, full 225 only after subset receipt"})); return 0

def arena_config(a):
    print(json.dumps({"agent": "liverse",
      "custom_agent": "liverse_bench.harbor_agent:LiVerseAgent",
      "model": validate_single_model(a.model), "arena_fixed_models": list(ARENA_MODELS),
      "single_model": True,
      "provider_key": "vault env LIVERSE_PROVIDER_KEY only, never committed",
      "install_cmd_env": "LIVERSE_INSTALL_CMD", "cli_cmd_env": "LIVERSE_CLI_CMD",
      "capacity_gate": "Runta onboarding HIGH DEMAND; submit when capacity opens"}, indent=1)); return 0

def main(argv=None):
    p = argparse.ArgumentParser(prog="liverse-bench"); s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("smoke")
    q = s.add_parser("patch"); q.add_argument("--instance", required=True)
    q.add_argument("--repo", required=True); q.add_argument("--task", required=True)
    q.add_argument("--model", default=DEFAULT_MODEL)
    q.add_argument("--out", default="preds.jsonl"); q.add_argument("--timeout", type=int, default=1800)
    q = s.add_parser("validate-preds"); q.add_argument("file")
    for n in ("aider-probe", "arena-config"):
        q = s.add_parser(n); q.add_argument("--model", default=DEFAULT_MODEL)
    a = p.parse_args(argv)
    if a.cmd == "validate-preds":
        r = validate_preds(a.file); print(json.dumps(r, indent=1))
        return 0 if r["valid"] else 1
    return {"smoke": smoke, "patch": lambda: patch(a),
            "aider-probe": lambda: aider_probe(a),
            "arena-config": lambda: arena_config(a)}[a.cmd]()

if __name__ == "__main__": raise SystemExit(main())
