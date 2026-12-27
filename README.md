# LiVerse vs Antigravity — Public Benchmark

Real benchmark, public from the start, including losing results.

<!-- trajectory:start -->
**Current verdict: NOT_SURPASS / NOT_READY.** ABBA20: p50 +20.25s, p90 +47.145s, trust 14.41%, lost 17/20. Measured latency saving 0s.

Latest trajectory:

- 2026-12-28 03:36+07 — [Latency-bind FK fix merged: PR #777 merge 7ff16fcb (flag OFF, saving_s=0), exact-head CI 52154671094 success 16/16, blind PASS; PR #778 drill-host merged 2b66c645 exact-head CI 52163182935 16/16; prior freezes 3110ce73/7ff16fcb invalid (main moved); new freeze candidate 2b66c645, exact-main CI 52166829871 pending; pins validator exit 3 (11 blockers) fail-closed, TTL60 not started, drill n120 not fired](trajectory/2026-12-28-latency-bind-fkfix-freeze.md): still NOT_SURPASS/NOT_READY, measured saving 0s

- 2026-12-28 01:40+07 — [Latency-bind wiring merged: PR #775 merge 3110ce73 (flag OFF, saving_s=0), exact-head CI 52148625057 success 16/16, blind PASS; PR #772 merged 4a90db1f; exact-main CI 52153745829 pending; axis B drill prep tests 10/10, preflight exit 3 (6 blockers), drill n120 not fired](trajectory/2026-12-28-latency-bind-wiring-merged.md): still NOT_SURPASS/NOT_READY, measured saving 0s

- 2026-12-27 23:37+07 — [Latency-bind: PR #764/#774/#770 merged to main a388d3ac (flag OFF, saving_s=0), exact-main CI 52138521735 in progress, PR #772 rebased onto a388d3ac (head b295a4db, CI 52138937648 pending), drill not fired](trajectory/2026-12-27-latency-bind-2337.md): still NOT_SURPASS/NOT_READY, measured saving 0s
- 2026-12-27 — Runta / FrontierHarness Arena onboarding submitted: Workspace queued (HIGH DEMAND capacity); no evaluation created, no score
- 2026-12-27 — best-of-Agent-Harnesses listing requested (issue #223): Open, awaiting maintainer review; declared NOT_READY/NOT_SURPASS in the request
- 2026-12-27 — Full-force axes started: latency wiring, cohort/dogfooding, exact-main wired callers: In progress; no new measured result yet — each measured result will be published here, win or lose
- 2026-12-27 — Platforms received-verification (9 platforms checked live): 3 YES public, 2 PARTIAL authenticated (Harbor, Runta), 4 NO; no verified LiVerse score anywhere yet
- 2026-12-27 — Axes A-C early measured state: A: saving 0s, drill preflight not ready (6 blockers), no ABBA fired. B: cohort 7/10 verified, dogfooding acceptance still open. C: no wired_live claim yet. Verdict NOT_SURPASS/NOT_READY.

- 2026-12-27 21:57+07 — [Overnight run started](trajectory/2026-12-27-overnight-2157.md): still NOT_SURPASS/NOT_READY, saving 0s, no platform score; results published as they land

Full trajectory: [TRAJECTORY.md](TRAJECTORY.md)
<!-- trajectory:end -->

- [Dashboard](https://liverse-harness.github.io/benchmark/)
- [Preregistration](PREREGISTRATION.md)
- [Raw ABBA20 diffs](abba20-diffs.json)

Every result is published, win or lose, so the trajectory to surpassing Antigravity is visible to everyone.

## Installable adapter (fail-closed, no fake scores)

```bash
pip install ./adapter          # provides liverse-bench
liverse-bench smoke            # oracle 3/3, noop/hostile 0/3; LiVerse NOT_CONFIGURED
liverse-bench arena-config     # single-model Arena row config
liverse-bench patch --instance <id> --repo <checkout> --task "<problem statement>"
liverse-bench validate-preds preds.jsonl
```

Without a real pinned LiVerse CLI (`LIVERSE_INSTALL_CMD` / `LIVERSE_CLI_CMD`,
see `install/`) and a vault provider key (`LIVERSE_PROVIDER_KEY`, env only,
never committed) every LiVerse row is NOT_CONFIGURED and exits non-zero.
Smoke results prove the runner only and are never a LiVerse score.

## Platform status (2026-12-27)

| Platform | Status |
|---|---|
| This dashboard/repo | Live, NOT_SURPASS declared |
| Harbor Hub org `liverse` | Oracle hello-world smoke only; real job prepared in `harbor/`, not run |
| Runta / FrontierHarness Arena | Onboarding queued (HIGH DEMAND), team size fix pending; no evaluation, no score |
| Terminal-Bench 4.1 | No submission; S1 1x1 job prepared |
| SWE-bench Live | No submission; preds path in `swe-live/` |
| best-of-Agent-Harnesses | Listing requested (issue #223), awaiting review |

Exact quotes before any paid step: [QUOTES.md](QUOTES.md). Licence: Apache-2.0.
