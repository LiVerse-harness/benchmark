# Trajectory entry — 2026-12-27: platforms registered, full-force axes started

**Verdict unchanged: NOT_SURPASS / NOT_READY.** Baseline ABBA20 vs Antigravity:
p50 +20.25s, p90 +47.145s, trust 14.41%, lost 17/20, measured latency saving 0s.
No surpass claim until the preregistered verdict passes (see ../PREREGISTRATION.md).

## Benchmark platforms (no LiVerse score yet on any of them)
- **Harbor Hub:** organization `liverse` created (Owner). Sample hello-world job
  completed: mean reward 1.00, 0 errors. This is an infrastructure smoke only —
  it is NOT a LiVerse score and is not presented as one.
- **Runta / FrontierHarness Arena:** onboarding submitted for LiVerse, INC;
  workspace queued under HIGH DEMAND capacity. No evaluation created, no score.
  Arena rows use a single fixed model per row (adapter config already enforces this).
- **best-of-Agent-Harnesses:** listing requested in
  [issue #223](https://github.com/RyanAlberts/best-of-Agent-Harnesses/issues/223)
  (open, awaiting maintainer review), explicitly declaring NOT_READY/NOT_SURPASS.
- **Adapter + pinned CLI** (earlier today, see 2026-12-27-adapter.md and
  2026-12-27-pinned-cli.md): LiVerse row remains NOT_CONFIGURED fail-closed until
  the pinned CLI install and provider key are wired at the runner. Until then,
  any platform score would be fake, so none is claimed.

## Full-force axes started 2026-12-27 (deadline 2026-12-28 23:59 +07)
- Axis A: latency wiring + sealed drill toward the READY gate.
- Axis B: cohort completion + dogfooding acceptance.
- Axis C: exact-main green + wired production callers.
- Axis D: this public trajectory — every measured result from axes A–C is
  published here as it lands, win or lose.

At this entry, axes A–C have produced no new measured result yet. The next
published numbers will be the sealed-drill / READY-gate measurements, then —
only if READY — ABBA n>=80 with the verdict published either way.
