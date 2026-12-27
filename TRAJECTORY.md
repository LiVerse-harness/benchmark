# Trajectory — LiVerse vs Antigravity (public, win or lose)

**Current verdict: NOT_SURPASS / NOT_READY.** Baseline ABBA20 (2026-12-24): p50 +20.25s, p90 +47.145s, trust 14.41%, win/loss 3 / 17, measured saving 0s. No surpass claim until the preregistered verdict passes (READY gate, then ABBA n>=80; see PREREGISTRATION.md).

| Date | Event | Result |
| --- | --- | --- |
| 2026-12-24 | ABBA20 baseline vs Antigravity | NOT_SURPASS p50 +20.25s / p90 +47.145s, trust 14.41%, lost 17/20 |
| 2026-12-27 | Public preregistration + dashboard published | NOT_READY, measured saving 0s, no ABBA n>=80 fired |
| 2026-12-27 | [Benchmark adapter (Harbor CustomAgent, Arena/Terminal/SWE configs)](trajectory/2026-12-27-adapter.md) | Terminal smoke oracle 3/3, noop/hostile 0/3; LiVerse row NOT_CONFIGURED fail-closed, no platform score |
| 2026-12-27 | [Pinned-CLI install + mission-seed wrapper + slice ladders](trajectory/2026-12-27-pinned-cli.md) | Unauthenticated install fail-closed; seed not yet run on pin; no platform score |
| 2026-12-27 | Harbor Hub organization `liverse` created; hello-world sample job run | Mean reward 1.00, 0 errors — infrastructure smoke only, NOT a LiVerse score |
| 2026-12-27 | Runta / FrontierHarness Arena onboarding submitted | Workspace queued (HIGH DEMAND capacity); no evaluation created, no score |
| 2026-12-27 | [best-of-Agent-Harnesses listing requested (issue #223)](https://github.com/RyanAlberts/best-of-Agent-Harnesses/issues/223) | Open, awaiting maintainer review; declared NOT_READY/NOT_SURPASS in the request |
| 2026-12-27 | [Full-force axes started: latency wiring, cohort/dogfooding, exact-main wired callers](trajectory/2026-12-27-platforms-axes.md) | In progress; no new measured result yet — each measured result will be published here, win or lose |
| 2026-12-27 | [Platforms received-verification (9 platforms checked live)](trajectory/2026-12-27-platforms-verify.md) | 3 YES public, 2 PARTIAL authenticated (Harbor, Runta), 4 NO; no verified LiVerse score anywhere yet |
| 2026-12-27 | Axes A-C early measured state | A: saving 0s, drill preflight not ready (6 blockers), no ABBA fired. B: cohort 7/10 verified, dogfooding acceptance still open. C: no wired_live claim yet. Verdict NOT_SURPASS/NOT_READY. |
| 2026-12-27 | [Axis E score path: LICENSE, installable adapter, re-pinned CLI, Harbor/SWE prep, quotes](trajectory/2026-12-27-axisE-score-path.md) | Authenticated pinned tarball verified (sha256 d83ddb73…); smoke oracle 3/3; still no platform score |
| 2026-12-27 21:57+07 | [Overnight run started, deadline 2026-12-28 08:00+07](trajectory/2026-12-27-overnight-2157.md) | Sol A/B 3.9x/58% fewer tokens, PR765 cfa762ef + PR769 bf1c6f58 merged, cohort 7/10, Tripo 30/30 exported wired_live=0, platforms 3 YES/2 PARTIAL/4 NO; still NOT_SURPASS/NOT_READY |
| 2026-12-27 23:37+07 | [Latency-bind: PR #764 89c5519c + #774 652d8690 + #770 a388d3ac merged (flag OFF, saving_s=0); exact-main CI 52138521735 in progress; #772 rebased head b295a4db ahead1/behind0, CI 52138937648 pending; latency flags OFF/OFF deadline 2027-01-10; drill not fired](trajectory/2026-12-27-latency-bind-2337.md) | Still NOT_SURPASS/NOT_READY; measured saving 0s; merge != wired_live |
| 2026-12-28 01:40+07 | [Latency-bind wiring merged: PR #775 merge `3110ce73` flag OFF saving_s=0, exact-head CI 52148625057 success 16/16, blind PASS; #772 merged `4a90db1f`, #766 merged `3a1bed7c`; exact-main CI 52153745829 pending; axis B drill prep 10/10 tests, preflight 6 blockers, drill not fired](trajectory/2026-12-28-latency-bind-wiring-merged.md) | Still NOT_SURPASS/NOT_READY; measured saving 0s; merge != wired_live |
| 2026-12-28 03:36+07 | [Latency-bind FK fix merged: PR #777 merge `7ff16fcb` flag OFF saving_s=0, exact-head CI 52154671094 success 16/16, blind PASS; PR #778 drill-host merged `2b66c645` exact-head CI 52163182935 16/16; prior freezes `3110ce73`/`7ff16fcb` invalid (main moved); new freeze candidate `2b66c645`, exact-main CI 52166829871 pending; pins exit 3 (11 blockers), TTL60 not started, drill not fired](trajectory/2026-12-28-latency-bind-fkfix-freeze.md) | Still NOT_SURPASS/NOT_READY; measured saving 0s; merge != wired_live |
| next | Sealed drill n120 -> both estimators -> re-blind | pending |
| only if READY | ABBA n>=80, freeze TTL60 | verdict published win or lose |

Every measured result is published here as it lands, including losing ones. Infrastructure smokes are labelled as such and are never presented as a LiVerse score.
