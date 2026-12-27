# 2026-12-28 03:36+07 — Latency-bind FK fix merged, new freeze candidate 2b66c645 (exact-main CI pending)

Verdict: **NOT_SURPASS / NOT_READY.** Measured latency saving **0s**.
ABBA20 baseline unchanged: p50 +20.25s, p90 +47.145s, trust 14.41%, lost 17/20.
Drill n120 NOT fired. ABBA n>=80 NOT fired. Merge != wired_live. No fake surpass.

## What landed

- PR #777 reservation FK fix merged: main `7ff16fcbfe3377510a305cbe6613099dc4eee9a7`
  (2026-12-27T20:20:52Z), head `88115f7e264e`, base `3110ce73` (PR #775 wiring merge).
  Exact-head CI run 52154671094 completed success 16/16 jobs; blind cross-family PASS.
  Fix: speculative reservation `audit_run_id` NULL + explicit marker (schema FK to
  `audit_runs(id)` had no pre-submit row, so reserve would FK-fail), ASSERT-3
  speculative term in seal totals, real-DB FK regression test. 3 files.
- PR #778 sealed drill-host production caller merged minutes later: main
  `2b66c645f13f85b57a51563d89b11012350f93f9` (2026-12-27T20:27:12Z), head
  `4b712f00a867`, exact-head CI 52163182935 success 16/16, flag OFF, saving 0.
  In-daemon `runPairedDrill(synthetic:false)` caller, single-look ledger,
  AUDIT_OVERLAP arm toggle. NOT wired_live evidence; no drill fired.
- Prior freeze candidates `3110ce73` and interim `7ff16fcb` are **invalid**:
  main moved (3110 exact-main CI 52153745829 success superseded; 7ff exact-main
  52166072953 was still pending when main moved).
- New freeze candidate = exact main `2b66c645`. Exact-main push CI run 52166829871:
  **pending** (unfiltered runs list, head-SHA matched).
  https://github.com/LiVerse-harness/LiVerse/actions/runs/52166829871
- Flags at `2b66c645` OFF/OFF (deadline 2027-01-10): LIVERSE_EPOCH_PHASE_SPANS,
  LIVERSE_CANARY_PASS_CACHE (unwired), LIVERSE_AUDIT_OVERLAP (unwired),
  LIVERSE_COST_TRUTH OFF/OFF. Flag OFF = saving 0 until a sealed flag-ON drill measures it.
- Functional (not timing) proof on Mac64 exact `7ff16fcb` tree: production
  binding/caller/reservation/journal/reuse live, reservations audit_run_id NULL
  SETTLED, journal AUDITED + reuse; auditor stubbed, host load far above gate,
  timing contaminated, saving claim 0s.
- Pins progress: disjoint drill120/ABBA80 task sets from committed pool+seed with
  full hex64 hashes + sealed-runner module now exist; validator blockers down to
  build/host/load/wiring/CI/TTL60 class. Still exit 3, ready=false.

## Freeze pins (truthful, fail-closed)

Candidate pins bound to `2b66c645`; validator exit 3 (11 blockers incl. exact-main CI if pending), ready=false.
TTL60 deliberately not started. Remaining blockers in order: exact-main CI green
(if still pending), LAB buildSha == freeze proof, sealed host id + load disposition,
wiring-live adjudication for epochCloseTrust/canaryCache/auditOverlap/stallConsumption
(metered dispatch + drill-host callers wired flag OFF), task-set pool re-enumeration
on freeze + semantics ratification, flag-ON declaration
bound to freeze. Then pins exit 0 -> preflight exit 0 -> drill n120 single-look ->
both estimators READY -> re-blind PASS/PASS-NOTE -> prereg sealed -> ABBA n>=80
inside TTL60, verdict published win or lose.
