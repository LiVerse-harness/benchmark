"""Harbor CustomAgent (FrontierHarness Arena/Eval, Terminal-Bench).
setup(): install LiVerse in task container from LIVERSE_INSTALL_CMD (pinned
tarball/repo ref supplied by runner; never a secret). run(): one instruction,
single model. Fail-closed when unconfigured."""
import os, subprocess
from .core import run_liverse, NotConfigured, DEFAULT_MODEL

class LiVerseAgent:
    name="liverse"; version=os.environ.get("LIVERSE_VERSION","unreleased")
    def __init__(self, model=None, **kw):
        self.model=model or DEFAULT_MODEL
    def setup(self, environment=None):
        cmd=os.environ.get("LIVERSE_INSTALL_CMD")
        if not cmd: raise NotConfigured("LIVERSE_INSTALL_CMD unset: fail-closed, no fake install")
        subprocess.run(cmd,shell=True,check=True,timeout=900)
    def run(self, instruction, environment=None, context=None):
        ws=os.environ.get("LIVERSE_WORKSPACE","/workspace")
        out=run_liverse(instruction, ws, model=self.model,
                        timeout=int(os.environ.get("LIVERSE_TIMEOUT_SEC","1800")))
        return {"agent":"liverse","version":self.version,**out}
