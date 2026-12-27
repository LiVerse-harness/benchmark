# Trajectory 2026-12-27 — benchmark slice plans (DRAFT for LiVerse-harness/benchmark)
<!-- Draft prepared 2026-12-27 in benchmark-pinned-20261227-2018/slices/.
     Publish as trajectory/2026-12-27-slices.md in https://github.com/LiVerse-harness/benchmark
     after parent review. Remove this comment on publish; change nothing else without noting it. -->

Verdict unchanged: **NOT_SURPASS / NOT_READY.** ABBA20 vs Antigravity lost 17/20
(p50 +20.25s, p90 +47.145s, trust 14.41%), measured saving 0s. LiVerse does not
currently surpass Antigravity or Codex, and no benchmark score below changes that
until a real run is measured and published here.

Owner direction (2026-12-27): register/submit on all applicable benchmark
platforms, free tier first, paid only with exact cost reported before spend, and
publish the whole trajectory publicly from the start — including losing results.
Registration uses the owner's directed gmail; company LiVerse.

## Where things stand
- Adapter `liverse-bench` built and verified fail-closed: Harbor CustomAgent
  `liverse_bench.harbor_agent:LiVerseAgent`, single-fixed-model Arena config,
  provider key vault-env only, SWE patch CLI emitting `preds.jsonl` from git diff.
  Terminal smoke: oracle 3/3 PASS, noop 0/3, hostile 0/3 — that proves the
  scoring harness, it is **not a LiVerse score**. LiVerse row: `NOT_CONFIGURED`
  until a pinned LiVerse CLI runs inside the task container. Tests 4/4.
- FrontierHarness Arena Lite (25 tasks × 4 attempts, Runta): signed in, company
  LiVerse, onboarding stopped at a HIGH DEMAND capacity gate. No evaluation
  created, no paid plan, no card. Row pending capacity + pinned CLI.
- Terminal-Bench 4.1 (66 × 5) and SWE-bench Live (lite 300): routes verified,
  $0 fees, inference/sandbox metered. No run yet.
- SWE-bench Verified: academic/research-only leaderboard since 2025-11-18;
  LiVerse is a product harness, so Verified is self-run regression only, never
  presented as a board row. Aider polyglot ranks models inside Aider (board
  dormant since 2025-11); internal probe only, not rankable as a harness.

## Plans published before running (pre-registered, anti-cherry-picking)
1. **Terminal-Bench**: smallest real slice first — oracle plumbing 1×1, LiVerse
   1 task × 1 trial (task chosen by a fixed rule before any outcome is seen),
   then 5×1, 66×1, and only then leaderboard-grade 66×5. Exact-cost quote from
   measured per-trial tokens/sandbox seconds (p90 basis) before any large spend;
   historical rows ran $634–$7,334 per 330 trials. ATIF trajectories and the
   4.1 submission channel must be verified before the k=5 run.
2. **SWE-bench Live**: patch ladder 1 → 10 → 50 → 300 lite instances, selected
   by fixed stride in dataset order, single rollout, problem statement only,
   empty patches counted unresolved, raw trajectories submitted with the PR.
   Inference anchor $1–3/instance; exact quote from pilot measurements before
   the full 300.
3. **Arena Lite**: one row = one fixed Arena model (exact model ID, effort max),
   1-task smoke, cost check against the $50 Runta trial credit, full 25×4,
   public dashboard link, then issue/PR submission. Result published here first,
   whatever it is.

## What would change the verdict
A measured row on a public board, plus the internal ABBA/cohort/dogfooding gates
passing — not a plan, not a smoke test, not a single slice. Until then:
NOT_SURPASS, stated plainly, trajectory public.


## Pinned CLI update 2026-12-27
Pin LiVerse-harness/LiVerse@b247147753886d65a6abefdca3bd8b2428da9ab0. Install artefacts ready (node>=22, pinned tarball, npm ci, build-standalone, liver --version verify), fail-closed without read-only GH_TOKEN in task container (repo private, unauthenticated tarball 404 verified). Mission-seed wrapper designed: no seed CLI exists, seed imports daemon TS, ephemeral auditor keypair, vault key mapped to relay env. No platform score yet: NOT_SURPASS/NOT_READY, no fake score. Arena Lite row waits Runta capacity; Terminal S1 and SWE Live P1 wait first authenticated pinned install + vault key.
