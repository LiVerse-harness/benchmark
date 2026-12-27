# Benchmark platforms received verification — 2026-12-27 20:47+07

Verified live 13:45–13:47 UTC (20:45–20:47+07) by fetching public pages; Runta/Harbor authenticated state from browser-task report 20:11–20:33+07 (public fetch shows login / nothing public, as expected).

| Platform | Received LiVerse content/info? | Evidence | Missing exact |
|---|---|---|---|
| GitHub Pages dashboard | YES | https://liverse-harness.github.io/benchmark/ live, NOT_SURPASS/NOT_READY, ABBA20 p50 +20.25s p90 +47.145s 3/17 saving 0s, baselineHash aff45840…591e9 | drill n120/ABBA results (pending READY) |
| GitHub repo LiVerse-harness/benchmark | YES | Public, main, commit 1f2f8d89, 7 commits, PREREGISTRATION.md abba20-diffs.json index.html trajectory/ | LICENSE, installable harness README (quality bar) |
| best-of-Agent-Harnesses | YES (issue received, not listed) | https://github.com/RyanAlberts/best-of-Agent-Harnesses/issues/223 published 2026-12-27T13:32Z, category Evaluation, NOT_READY declared | maintainer review/listing decision; usage signals |
| Harbor Hub | PARTIAL | Org liverse exists https://hub.harborframework.com/orgs/liverse (public page: 0 datasets/tasks, nothing public); authenticated smoke job 7840ada3… Completed mean 1.00 oracle hello-world | No public LiVerse dataset/task/job; liverse-bench real job not run/uploaded |
| Runta | PARTIAL (onboarding received) | Authenticated dashboard queued HIGH DEMAND, Company LiVerse, INC Founder, address San Jose; public fetch = login page | Workspace capacity; team size fix 1→3; provider connect; evaluation Smoke/Lite not created |
| FrontierHarness Arena | NO submission | https://arena.frontierharness.org/participate/ rules only; no LiVerse submission issue/result found | Runta evaluation public dashboard link + Arena submission issue (harness/version/model) |
| Terminal-Bench | NO | https://www.tbench.ai/run instructions via Harbor; no LiVerse result | Harbor run terminal-bench@4.1.0 liverse-bench + upload/PR |
| SWE-bench Live | NO | Submission repo/leaderboard exist, no LiVerse entry found | preds.json results.json trajs contact.json PR to SWE-bench-Live/submission |
| Aider polyglot | NO (not rankable as harness) | Leaderboards list models-in-Aider, no LiVerse | Internal probe only; no submission path for harness |

Verdict: 3 YES public (Pages, repo, best-of issue), 2 PARTIAL authenticated (Harbor, Runta), 4 NO (Arena, Terminal, SWE Live, Aider). No platform has a verified LiVerse score yet. NOT_READY/NOT_SURPASS unchanged.
