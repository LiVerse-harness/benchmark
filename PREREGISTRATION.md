# LiVerse vs Antigravity — Public Benchmark Preregistration
Published trajectory principle (owner, 2026-12-27): start may lose, gradually surpass;
every result public, including losing ones; the world sees the moment of surpass.

## Current declared state (2026-12-27)
- ABBA20 baseline: **NOT_SURPASS**. Paired diff LiVerse − Antigravity (s/task):
  p50 **+20.25**, p90 **+47.145**, trust share 14.41% (≤18% pass), lost 17/20.
- Raw diffs: `abba20-diffs.json`, baselineHash
  `aff45840dc583af6fe7dc0b99051af6eca3384e62897854fffa25ab09fb591e9`.
- Measured latency saving today: **0 s**. Verdict: **NOT_READY**. No ABBA n≥80 fired.
- No surpass claim is made or implied until the verdict rule below passes.

## Estimators (both binding; disagreement = NOT_READY)
A. predicted-ci: ABBA20 diffs (hash-pinned) minus sealed-drill measured saving receipts;
   outer+inner bootstrap, seed 20261225, iters ≥10000, nRefire exactly 80.
   READY iff p50 CI95 upper ≤0, p90 upper <0, mean upper ≤0, anticorrelated p90 ≤0.
B. paired-estimator v3: per-task on−off delta, seed 20261226.
   READY iff n≥30, ci_p50.hi≤0, ci_p90.hi<0, trust ≤0.18, exact binomial tail ≤0.025.
   Drill n=120 enforced (n=30 can never READY).

## READY gate (all required, fail-closed, in order)
1. Wiring live on freeze SHA (production call sites, not flag-OFF packets).
2. Sealed LAB drill n=120, tasks disjoint from ABBA set, spans complete, trust ≤0.18.
3. Predicted CI READY under A and B, sealed receipts only.
4. Re-blind cross-family PASS/PASS-NOTE at exact freeze; any change voids it.
5. Prereg sealed before fire: nTasks≥80, legs [A1,B1,B2,A2], trimming none,
   exclusions predeclared-invalid only, p50UpperMax=0, p90UpperMax≤−0.001,
   interimLooks [] preferred (no peeking).
6. Freeze TTL60: fire starts ≤60 min after freeze seal, completes on that SHA;
   merge/expiry/flag change = abort, refreeze+repin+redrill+re-blind.

## Fire design (only if READY)
n=80 minimum, seeded shuffle, blocks of 10, legs A1 B1 B2 A2 (drift cancels),
320 runs. Stalls/timeouts/RETURNs count. No trimming, no extension after data.
**SURPASS iff trust ≤ trustMax AND bootstrap p50 upper ≤0 AND p90 upper ≤−0.001.**
Report p50/p90/mean + CI95, trust, win/loss, drift, freeze SHA, prereg hash — win or lose.

## Publication commitment
Every drill/ABBA result, including NOT_READY and losing fires, is appended to the public
dashboard with raw diffs + hashes. Thresholds never move after data. Secrets redacted;
task prompts published only where licensing/privacy allows, hashes always.
