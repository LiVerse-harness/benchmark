"""Core: single-model config, vault-key handling, fail-closed LiVerse invocation.

Model lock: exactly ONE executor model per benchmark row (Arena fixed-model rule).
Provider key: read only from vault-injected env (LIVERSE_PROVIDER_KEY), never
committed/logged; child env receives it only under the provider's own name and
all other secret-looking vars are scrubbed. Without a real LiVerse CLI command
(LIVERSE_CLI_CMD template with {task} {workspace}) every run raises
NotConfigured instead of faking a score.
"""
import os, subprocess, time
from pathlib import Path

SECRET_HINTS=("KEY","TOKEN","SECRET","PASSWORD","AUTH","CREDENTIAL","SESSION","COOKIE")
# Arena fixed models observed 2026-12-27; single-model row must pick exactly one.
ARENA_MODELS=("glm","deepseek","kimi","claude-sonnet","swe")
DEFAULT_MODEL=os.environ.get("LIVERSE_BENCH_MODEL","claude-sonnet")

class NotConfigured(RuntimeError): pass

def validate_single_model(model):
    if not model or "," in model or "+" in model or " " in model.strip():
        raise ValueError(f"single-model row required, got {model!r}")
    return model.strip()

def scrub_env(extra=None):
    env={k:v for k,v in os.environ.items() if not any(h in k.upper() for h in SECRET_HINTS)}
    key=os.environ.get("LIVERSE_PROVIDER_KEY")  # vault-injected only
    if key: env["LIVERSE_PROVIDER_KEY"]=key
    if extra: env.update(extra)
    return env

def run_liverse(task, workspace, model=DEFAULT_MODEL, timeout=1800):
    model=validate_single_model(model)
    cmd=os.environ.get("LIVERSE_CLI_CMD")
    if not cmd:
        raise NotConfigured("LIVERSE_CLI_CMD unset: LiVerse CLI not installed in container; fail-closed, no fake score")
    ws=Path(workspace); ws.mkdir(parents=True,exist_ok=True)
    t0=time.time()
    r=subprocess.run(cmd.format(task=task,workspace=str(ws),model=model),shell=True,cwd=ws,
        env=scrub_env({"LIVERSE_BENCH_MODEL":model,"LIVERSE_TASK":task}),
        timeout=timeout,capture_output=True,text=True)
    return {"exit_code":r.returncode,"model":model,"wall_sec":round(time.time()-t0,3),
            "stdout_tail":r.stdout[-2000:],"stderr_tail":r.stderr[-2000:]}
