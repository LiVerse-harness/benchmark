# Overnight final results — 2026-12-27 21:57+07 -> 2026-12-28 (deadline 08:00+07)

Published 2026-12-28 05:00+07. Owner target was: by this morning, benchmarks everywhere
show LiVerse surpassing Antigravity.

**Verdict: NOT_SURPASS / NOT_READY. The target was not met.**
Baseline ABBA20 unchanged: p50 +20.25s, p90 +47.145s, trust 14.41%,
win/loss 3/17, measured latency saving 0s. No ABBA n>=80 fired, no
verified LiVerse score on any external platform. Every result below is
published win or lose; merge != wired_live, smoke != score.

## Overnight results by axis

| Axis | Measured result | Gate / next |
|---|---|---|
| Latency | PR #770, #774, #775 merged, each exact-head CI 16/16 success + blind PASS/PASS-NOTE, flag OFF. Measured saving still **0s**. Sealed drill n120 and ABBA **not fired**. | Freeze/pins/sealed LAB drill -> both estimators -> re-blind -> ABBA only if READY |
| Exact-main | Exact-main CI green on `4a90db1f`, `3110ce73`, `7ff16fcb`. Current main `8407e828` exact-main CI pending at publish. PR #773 (model-default flip): coverage failure cured, but CI cancelled across 3 attempts (runner congestion/cancellation, zero test failures) — **not merged**, merge gate not waived. | Rerun-failed-jobs in a quiet window, merge only on 16/16 green; exact-main green for `8407e828` |
| Cohort / dogfooding | Cohort **10/10** slots sealed VERIFIED (replacements disclosed, originals cancelled). Deep (Astra 6.3 + Reasoning Max) epoch sealed VERIFIED + L1 PASS. Independent guard probe still leaks **2/13**; guard-seal receipt never issued. **Dogfooding acceptance OPEN.** This corrects the 04:23+07 row that said acceptance CLOSED / leaks 0/13 — that claim does not stand against the independent probe. | Fresh remediation with residual-2 oracle presented upfront; acceptance = probe 0/13 + L1 PASS + exact diff + canary + seal receipt + cleanup assert |
| Tripo 3D assets | **27/30** GLB landed and hash-verified; missing 3 (`liverse-astronaut-A.glb`, `liverse-pet-B.glb`, `liverse-capybara-B.glb`) not on the Linux host. 27 optimized (303,955 tris total), deformation check 27/27, eye-gate scenes captured. **wired_live = 0.** | Re-export/locate missing 3, paid-plan licence confirmation, LAB wire + real-GPU FPS + owner eye-gate |
| Benchmarks | Adapter-v2 built, tests 8/8, smoke oracle 3/3 / noop+hostile 0/3, LiVerse row NOT_CONFIGURED fail-closed. **No platform score.** Gates: read-only GH_TOKEN in task container, vault provider key at runner, Runta capacity, sandbox/grading host. | Gates in order; publish each real score as it lands |
| Platforms | Unchanged: GitHub Pages/repo live declaring NOT_SURPASS; best-of-Agent-Harnesses issue #223 open awaiting review; Harbor org `liverse` oracle smoke only; Runta onboarding queued; Arena/Terminal-Bench/SWE-bench Live/Aider no submission, no score. | No fake score anywhere |

## What did not happen overnight

- No measured latency saving (0s), no sealed drill, no ABBA, no READY.
- No external benchmark score on any platform.
- Dogfooding acceptance not closed (guard probe 2/13).
- PR #773 not merged (CI cancelled, gate held).
- Tripo assets not wired live (wired_live = 0), 3 of 30 missing.

The trajectory continues from here; the next measured result, win or
lose, will be appended the same way.
