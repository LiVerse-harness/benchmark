# Trajectory 2026-12-28 — Axis D benchmark gates (all-in)
Verdict: NOT_SURPASS / NOT_READY. No platform score yet; nothing here is a score.
Public dashboard: https://liverse-harness.github.io/benchmark/ (live, updated 2026-12-28 05:00+07, NOT_SURPASS declared).

## Real progress today
- LiVerse main verified 8f9e6f365ce3b063f46581e688e766d7617e0e25; packaging/build-standalone.sh present at main.
  Benchmark pin will freeze at the sealed ship SHA (redact+UX land), not chase main; prior pin b2471477 stale for scoring.
- Adapter v3: 10/10 tests PASS. Fixed: Arena exact fixed-model validation (previous default was not an Arena model;
  exact list GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3,
  DeepSeek-V4.1-Flash-1214, SWE-2.1), ATIF trajectory emission, SWE patch append + untracked-file diff,
  CustomAgent/install interface. LiVerse row remains NOT_CONFIGURED fail-closed until pinned CLI + vault key exist.
- Arena Lite rules re-verified: frontier-harness-eval-lite@v1.0.0, 25 tasks x 4 attempts, effort max,
  131072 max output tokens, passes/scored attempts, infra errors unscored.
- Sandbox prices re-checked: Modal sandbox ~$0.142/core-hr + ~$0.024/GiB-hr, Starter $30/mo credit;
  Daytona $0.0504/vCPU-hr + $0.0162/GiB-hr, $200 free compute (card terms conflict in reports).
  Daytona 2026-11-28 env-var incident noted: no long-lived secrets in Daytona sandbox env.
- Smallest-real slices capped before spend: Terminal S1 (1x1) stop-loss $30, SWE Live P1 (1 instance) $10,
  Arena smoke (1 task) $5 of Runta trial credit. Exact quotes from measured meters (p90) before any larger row.
  No paid run without exact quote.

## Gates remaining
1. Sealed ship SHA freeze -> pinned container install, tarball sha256 recorded then enforced.
2. Read-only repo-scoped GH_TOKEN as container secret (repo private; unauthenticated install fail-closed).
3. Vault provider key for the single fixed model of each row, spend-capped.
4. Harbor S0 oracle dry run (interface + ATIF) on Modal/Mac docker; no docker/harbor on the VM.
5. Runta capacity (HIGH DEMAND queue 2026-12-27) -> Arena smoke -> 25x4 row -> public dashboard -> submission.
6. Every result, including reward 0 and rejections, published here before the next stage is funded.
