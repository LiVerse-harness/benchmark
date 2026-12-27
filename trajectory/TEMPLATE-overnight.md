# Overnight trajectory entry — TEMPLATE

Copy this file to `trajectory/YYYY-MM-DD-overnight-HHMM.md` for each overnight
run and fill every field with measured evidence. Rules:

- Publish win or lose. Never claim SURPASS unless the preregistered verdict
  passes (READY gate, then ABBA n>=80; see ../PREREGISTRATION.md).
- Merge != wired_live. Smoke/oracle runs are infrastructure only, never a score.
- Every number needs its source: commit, CI run, drill receipt, or raw file.
- Unknown / not run = say so explicitly; do not estimate a score.

## Header
- Window: <start ISO+tz> -> <deadline ISO+tz>
- Verdict at start: NOT_SURPASS / NOT_READY (or measured verdict)
- Verdict at end: <same, unless preregistered verdict changed it>
- Dashboard: https://liverse-harness.github.io/benchmark/

## Baseline (unchanged until a new preregistered run replaces it)
- ABBA20 p50 +20.25s, p90 +47.145s, trust 14.41%, win/loss 3/17, saving 0s
- baselineHash aff45840dc583af6fe7dc0b99051af6eca3384e62897854fffa25ab09fb591e9

## Axes
| Axis | Work | Measured result | Evidence (commit/CI/receipt) | wired_live? |
|---|---|---|---|---|
| A latency | | | | |
| B benchmark scores | | | | |
| C assets/UI | | | | |
| D cohort/dogfooding | | | | |
| E exact-main/wired callers | | | | |
| F public trajectory | | | | |

## Platforms
| Platform | State | Score? |
|---|---|---|
| GitHub Pages/repo | | |
| best-of-Agent-Harnesses | | |
| Harbor Hub | | |
| Runta / Arena | | |
| Terminal-Bench / SWE-bench Live / Aider | | |

## Blockers / next gate
- <exact blocker, owner, next measurable step>

## Publish checklist
- [ ] Entry committed under trajectory/
- [ ] index.html badge + trajectory table updated (honest verdict)
- [ ] TRAJECTORY.md + README latest updated
- [ ] Pages verified live after publish (HTTP 200 + new text present)
