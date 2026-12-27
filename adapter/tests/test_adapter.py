import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","src"))
import pytest
from liverse_bench.core import run_liverse, validate_single_model, scrub_env, NotConfigured
from liverse_bench.harbor_agent import LiVerseAgent

def test_single_model():
    assert validate_single_model("claude-sonnet")=="claude-sonnet"
    for bad in ("a,b","a+b","",None):
        with pytest.raises(ValueError): validate_single_model(bad)
def test_fail_closed_no_cli(monkeypatch):
    monkeypatch.delenv("LIVERSE_CLI_CMD",raising=False)
    with pytest.raises(NotConfigured): run_liverse("t","/tmp")
    monkeypatch.delenv("LIVERSE_INSTALL_CMD",raising=False)
    with pytest.raises(NotConfigured): LiVerseAgent().setup()
def test_scrub_env(monkeypatch):
    monkeypatch.setenv("SOME_API_KEY","x"); monkeypatch.setenv("LIVERSE_PROVIDER_KEY","vault")
    e=scrub_env(); assert "SOME_API_KEY" not in e and e["LIVERSE_PROVIDER_KEY"]=="vault"
def test_real_cli_template(monkeypatch,tmp_path):
    monkeypatch.setenv("LIVERSE_CLI_CMD","python3 -c \"open('out.txt','w').write('{model}')\"")
    r=run_liverse("task",tmp_path,model="kimi")
    assert r["exit_code"]==0 and (tmp_path/"out.txt").read_text()=="kimi"
