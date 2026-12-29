# LiVerse vs Antigravity — Public Benchmark

Real benchmark, public from the start, including losing results.

<!-- trajectory:start -->
**Current verdict: NOT_SURPASS / NOT_READY.** ABBA20: p50 +20.25s, p90 +47.145s, trust 14.41%, lost 17/20. Measured latency saving 0s.

Latest trajectory:

- 2026-12-30 00:14+07 — Drill5 estimators
  re-computed 23:57+07 29/12:
  NOT_READY fails 3/3 (p50 +3.83s
  CI95[-1.96,+12.15], p90 +33.31s
  CI95[+19.99,+56.75], trust
  60.2%>18%); paired n18<80
  descriptive only (OFF_OWNER).
  Drill look prep 00:13+07: freeze
  candidate `7cfb9579` exact-main
  CI 52532567282 success 16/16,
  taskset FRAME pinned, look NOT
  fired (treatment/producer/sealed
  drill/load gate/cohort open).
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 15:49+07 — Latency flags sealed
  LAB drill PASS exact `cef79998`
  14:22+07 (production flag OFF,
  n=120 look not consumed); wire
  slice3 + terminal-gate sealed
  drills PASS 14:36+07; Guild draft
  PR #818 CI 16/16 on stale base,
  not merged, Tripo 0/30. Resting-
  anchor draft PR #819 CI 16/16 +
  blind PASS-NOTE 14:52+07, not
  merged, anchors/acceptance OPEN;
  land-pack-v4 + mode-display-v2
  ready but not pushed; exact-main
  `fdb45cf9` not green 16/16.
  Drill5 prereg v6 packet prepared,
  fire checklist 7/7 still open, not
  fired. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 14:16+07 — Port-slice
  L0 sealed LAB drill PASS 8/8 on
  exact main `cef79998…` (flag
  OFF/OFF, manifestHash `5fbfb86a…`);
  probe13 regen R2 leaks 0/13 but
  quiet FAIL, G2 still open,
  acceptance OPEN. PR #817 merged
  14:12:13+07 `fdb45cf9…` (BYOK
  shutdown guard, flag OFF, OPEN-1
  OPEN) after exact-head CI
  52468692322 success 16/16;
  exact-main CI 52470719884 pending.
  No G07/G08 decision, flags OFF.
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 13:59+07 — Exact-main
  CI 52464138049 for `cef79998…`
  (merge PR #816)
  completed/success 16/16 updated
  13:33:08+07, closing the
  in_progress state from 13:27+07;
  BYOK #816 sealed LAB drill
  OFF-ON-OFF DRILL_OK, flag
  OFF/OFF, OPEN-1 OPEN, flip-LAB
  readiness not flipped. No merge
  after #816, no G07/G08 decision,
  flags OFF, acceptance/anchors
  not closed. Still
  NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired,
  no platform score.

- 2026-12-29 13:29+07 — PR #816
  merged 13:24:51+07 after #815,
  merge `cef79998…`, head
  `b67031fc…`, 2 files +367/-25
  (BYOK boot-teardown, flag OFF,
  OPEN-1 OPEN); exact-head CI
  52462752114 completed/success
  16/16 updated 13:23:22+07;
  exact-main CI 52464138049
  in_progress, not terminal. No
  G07/G08 decision, no new sealed
  drill, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 12:56+07 — Exact-main
  CI 52458664606 for `d9272a53…`
  completed/success updated
  12:53:54+07, 16/16 jobs; mac-fast,
  baseline and coverage aggregates
  success. BYOK sealed LAB drill
  OFF-ON-OFF DRILL_OK (drain-timeout
  leg, plist 43->43), flag OFF,
  OPEN-1 OPEN. No merge after #815,
  no G07/G08 decision, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 12:47+07 — PR #815
  merged 12:43:37+07 after #814,
  main `d9272a53…` (BYOK deferred
  DB close on drain timeout +
  boot-throw teardown, flag OFF,
  OPEN-1 OPEN, 4 files +584/-109).
  Exact-head CI 52457240107
  completed/success 16/16;
  exact-main CI 52458664606
  in_progress, not terminal.
  No G07/G08 decision, no new
  sealed drill, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 11:41+07 — Exact-main
  CI 52449317930 for `e3091252…`
  completed/success updated
  11:39:25+07, 16/16 jobs; mac-fast,
  baseline and coverage aggregates
  success. No merge after #814, no
  G07/G08 decision, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 11:34+07 — PR #814
  merged 11:31:15+07 after #813
  (BYOK daemon startup wire behind
  exact-on `LIVERSE_BYOK`, flag
  OFF/OFF, OPEN-1 OPEN), main
  `e3091252…`; exact-head CI
  52447620892 completed/success
  16/16; exact-main CI 52449317930
  in_progress, not terminal. Sealed
  LAB drill OFF-ON-OFF DRILL_OK,
  flag OFF. No G07/G08 decision,
  flags OFF, acceptance/anchors not
  closed. Still NOT_SURPASS/
  NOT_READY, saving 0s, revenue $0,
  no ABBA fired, no platform score.

- 2026-12-29 11:25+07 — Exact-main
  CI 52446835786 for `e2c17101…`
  completed/failure updated
  11:22:37+07, 13/16 jobs success;
  baseline-shard (0), mac-fast and
  baseline aggregate failed,
  coverage aggregate success. No
  merge after #813, no G07/G08
  decision, no new drill, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 11:16+07 — PR #813
  merged 11:11:56+07 after #811
  (Guild KTX2 loader guard, flag
  OFF), main `e2c17101…`; exact-head
  CI 52444905741 completed/success;
  exact-main CI 52446835786
  in_progress, not terminal. No
  G07/G08 decision, no new drill,
  flags OFF, acceptance/anchors not
  closed. Still NOT_SURPASS/
  NOT_READY, saving 0s, revenue $0,
  no ABBA fired, no platform score.

- 2026-12-29 10:54+07 — Exact-main CI
  52442306795 for `b670350e…`
  completed/success updated
  10:52:46+07, 16/16 jobs success;
  `mac-fast`, baseline and coverage
  aggregates success. No merge after
  #811, no G07/G08 decision, no new
  drill, flags OFF, acceptance/anchors
  not closed. Still NOT_SURPASS/
  NOT_READY, saving 0s, revenue $0,
  no ABBA fired, no platform score.

- 2026-12-29 10:47+07 — Exact-main CI
  52442100203 for `e8253660…`
  completed/failure updated
  10:43:09+07, 15/16 jobs success;
  `mac-fast` failed. Exact-main CI
  52442306795 for `b670350e…`
  in_progress, not terminal. No merge
  after #811, no G07/G08 decision,
  flags OFF, acceptance/anchors not
  closed. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 10:38+07 — PR #810 merged
  10:35:06+07 (CAND-3504 guard alias/
  dynamic, flag OFF, main `e8253660…`)
  and PR #811 merged 10:36:42+07
  (BYOK final notes, `LIVERSE_BYOK`
  OFF/OFF, OPEN-1 OPEN, main
  `b670350e…`); latency sealed drill
  next3 OFF-ON-OFF passed, saving 0s.
  Exact-main CI 52442100203 /
  52442306795 not terminal. No G07/G08
  decision, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no
  platform score.

- 2026-12-29 10:23+07 — Exact-main CI
  52437951505 for `89111b39…`
  completed/success 10:18:37+07,
  16/16 jobs; LiVerse main still
  `89111b39…`, no merge after #807.
  No G07/G08 decision, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no
  platform score.

- 2026-12-29 10:08+07 — PR #807 merged
  after #809: LiVerse main `89111b39…`
  merged 10:03:40+07 (gateway CAND-3504
  crash-after-claim + caller guard,
  flag OFF); exact-main CI 52434243587
  for `c6f9af53…` completed/success
  10:07:46+07, 16/16 jobs; exact-main
  CI 52437525031 for `94bfe4fb…`
  completed/cancelled, 0 jobs;
  exact-main CI 52437951505 for
  `89111b39…` queued, not terminal.
  No G07/G08 decision, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no
  platform score.

- 2026-12-29 10:03+07 — PR #809 merged
  after #808: LiVerse main `94bfe4fb…`
  merged 10:00:31+07 (BYOK residual,
  `LIVERSE_BYOK` OFF/OFF, OPEN-1 OPEN);
  exact-head CI 52427840893 16/16
  success attempt 2; sealed LAB drill
  OFF-ON-OFF DRILL_OK. Exact-main CI
  52437525031 for `94bfe4fb…` pending;
  52434243587 for `c6f9af53…`
  in_progress (8 success, 6 in_progress
  of 14 jobs), neither terminal.
  No G07/G08 decision, flags OFF,
  acceptance/anchors not closed.
  Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no
  platform score.

- 2026-12-29 09:57+07 — Exact-main CI
  for `808d7d10…` terminal success 16/16:
  run 52427736818 completed/success
  updated 09:54:46+07, coverage aggregate
  success 09:53:21–09:54:46+07; Guild
  flag-decision packet `db7371b1…`, boxes
  blank 4/4, flag OFF/OFF, Tripo CLOSED
  0/30. LiVerse main `c6f9af53…`, no merge
  after #808; exact-main CI 52434243587
  pending (3 success, 10 in_progress,
  1 pending of 14 jobs), not terminal.
  No G07/G08 decision, no new drill,
  flags OFF, acceptance/anchors not
  closed. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA fired,
  no platform score.

- 2026-12-29 09:52+07 — Sealed LAB drills
  PASS, flags OFF: Guild post-#808 drill
  09:48+07 overlay exact merged `c6f9af53…`
  6/6, test 4/4, OFF links=0 /guild 404 →
  ON (sealed clone only) links=1 /guild 200
  → OFF 404, SEALED_DRILL_POST808_OK log
  `4770384c…`; zero-reread #796 drill
  09:31+07 OFF→ON shadow-plan→OFF 8/8×3,
  log `da05b342…`. LiVerse main `c6f9af53…`,
  no merge after #808; exact-main CI
  52434243587 pending 0 jobs, 52427736818
  in_progress 14/15, neither terminal.
  No G07/G08 decision; flags OFF;
  acceptance/anchors not closed. Still
  NOT_SURPASS/NOT_READY, saving 0s,
  revenue $0, no ABBA fired, no platform
  score.

- 2026-12-29 09:38+07 — PR #808 merged
  09:35:24+07 commit `c6f9af53…` (Guild/Arena
  production UI caller, LIVERSE_GUILD_ARENA
  flag OFF, 3 files +107/-2); exact-head CI
  52425985408 head `3e2e995c…`
  completed/success 09:31:23+07, 16/16 jobs.
  LiVerse main now `c6f9af53…`; exact-main CI
  52434243587 pending since 09:35:26+07,
  0 jobs reported at 09:37+07 check.
  Exact-main CI 52432909490 for `9532acbc…`
  terminal completed/cancelled 09:35:28+07,
  0 jobs; exact-main CI 52427736818 for
  `808d7d10…` still pending (14 success,
  1 pending/15). No G07/G08 decision; flags
  OFF. Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no platform
  score.

- 2026-12-29 09:35+07 — PR #796 merged
  09:25:12+07 commit `9532acbc…` (zero-reread
  planner, LIVERSE_ZERO_REREAD_PLAN default
  OFF, 7 files +372/-5); exact-head CI
  52422838116 head `9da22a3c…`
  completed/success 09:23:53+07, 16/16 jobs.
  LiVerse main now `9532acbc…`; exact-main CI
  52432909490 pending since 09:25:15+07,
  0 jobs reported at 09:33+07 check.
  Exact-main CI 52431535115 for `357febc0…`
  terminal completed/cancelled 09:25:16+07,
  0 jobs; exact-main CI 52427736818 for
  `808d7d10…` still pending (14 success,
  1 pending/15). No G07/G08 decision; flags
  OFF. Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no platform
  score.

- 2026-12-29 09:25+07 — G6 epoch r2 B acceptance
  PASS at 09:19+07 (decision record sha256
  `0e223693…`; sustained gate load1<10,
  intervention 0, Helium audit PASS, sealed=1
  verified=1/1, cleanup ASSERT_OK). Anchors
  STILL-OPEN 8746<8901 (155 seq unanchored);
  mission ACTIVE awaiting merge decision;
  LV-DOG-002 conditional on 6 gates; overall
  acceptance OPEN (probe13 P1 + issue #801).
  PR #797 merge `357febc0…` already recorded,
  not duplicated; exact-main CI 52427736818
  for `808d7d10…` pending (12 success,
  2 in_progress, 1 pending/15) and 52431535115
  for `357febc0…` pending, neither terminal
  at 09:24+07. No merge after #797; no
  G07/G08 decision; flags OFF. Still
  NOT_SURPASS/NOT_READY, saving 0s, revenue
  $0, no ABBA fired, no platform score.

- 2026-12-29 09:17+07 — PR #797 merged flag OFF
  `357febc01c6b8d6915eba38dd13a0bd6cef87feb`
  at 09:14:49+07, 8 files +826/-21; exact-head
  CI 52421114741 for `f9407b87…`
  completed/success 09:13:30+07, 16/16 jobs.
  LiVerse main now `357febc0…`, exact-main CI
  52431535115 pending; exact-main CI 52427736818
  for `808d7d10…` still pending (9 success,
  3 in_progress, 3 pending/15). G6 OPEN awaiting
  B (4 boxes empty); no G07/G08 decision; no new
  drill; Guild/latency/BYOK/port-slice flags OFF.
  Still NOT_SURPASS/NOT_READY, saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 09:00+07 — Exact-main CI 52417054865
  for `d3c12dbee9a77882f3852e75e4e117398de928fc`
  completed/success 08:55:36+07, 16/16 jobs
  (PR #790 port-slice, flag OFF/OFF). LiVerse main
  still `808d7d10…`, no merge after PR #804;
  exact-main CI 52427736818 for `808d7d10…` pending
  (3 success, 4 in_progress, 7 pending/14 jobs).
  PR #797 open, not merged, head `f9407b87…`,
  CI 52421114741 in_progress (14 success,
  1 in_progress/15). G6 OPEN awaiting B
  (4 boxes empty); no G07/G08 decision;
  Guild/latency/BYOK/port-slice flags OFF.
  Still NOT_SURPASS/NOT_READY, saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 08:52+07 — PR #804 merged 08:46:13+07,
  merge commit `808d7d1077f4726d2eb5f0481bbae893dfaafeb9`
  (wire compaction context gate facts, flag OFF),
  exact-head CI 52417242179 head `34410ee7…`
  completed/success 16/16; LiVerse main `808d7d10…`,
  exact-main CI 52427736818 pending; exact-main CI
  52426623790 for `483095f8…` completed/cancelled.
  BYOK #806 sealed LAB drill DRILL_OK 08:39:06+07
  (malformed 400, allowlist 400, break-glass replay
  403, DB `f6cf0ea7…` unchanged, flag OFF, OPEN-1).
  PR #797 open, not merged, head `f9407b87…`,
  CI 52421114741 pending (14 success, 1 pending/15);
  exact-main CI 52417054865 for `d3c12dbe…`
  in_progress (14 success, 1 in_progress/15 jobs).
  G6 OPEN awaiting B (4 boxes empty); no G07/G08
  decision; Guild/latency/BYOK/port-slice
  flags OFF. Still NOT_SURPASS/NOT_READY, saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 08:41+07 — PR #806 merged 08:37:58+07,
  merge commit `483095f8c62039b73437213b46316adb81a39e31`
  (BYOK hardening, flag OFF, OPEN-1),
  exact-head CI 52417060586 head `136adf1a…`
  completed/success 16/16; LiVerse main `483095f8…`,
  exact-main CI 52426623790 pending; exact-main CI
  52423889696 for `fe13d76e…` completed/cancelled.
  PR #797 open, not merged, head `f9407b87…`,
  CI 52421114741 pending (14 success, 1 pending/15);
  exact-main CI 52417054865 for `d3c12dbe…` pending
  (14 success, 1 pending/15 jobs).
  G6 OPEN awaiting B (4 boxes empty); no G07/G08
  decision; no new drill; Guild/latency/BYOK/port-slice
  flags OFF. Still NOT_SURPASS/NOT_READY, saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 08:21+07 — PR #805 merged 08:17:27+07,
  merge commit `fe13d76eff6eef941a0b648fd10d67df42ef63b5`
  (CAND-3504 attempted persist/restore, flag OFF),
  exact-head CI 52415668229 head `2f9fd48a…`
  completed/success 16/16; LiVerse main `fe13d76e…`,
  exact-main CI 52423889696 pending. PR #797 open, not
  merged, head `f9407b87…`, CI 52421114741 pending;
  exact-main CI 52417054865 for `d3c12dbe…` pending
  (12 success, 2 in progress, 1 pending/15 jobs).
  G6 OPEN awaiting B (4 boxes empty); no G07/G08
  decision; no new drill; Guild/latency/BYOK/port-slice
  flags OFF. Still NOT_SURPASS/NOT_READY, saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 07:56+07 — PR #797 CI run 52412963087
  for head `04e1e7dcd194112fd7a2d4f392f489750d8cafa2`
  completed/success 07:53:42+07 (16 success/16 jobs);
  PR #797 still open/draft, not merged. LiVerse main
  `d3c12dbe…`, no merge after PR #790; exact-main CI
  52417054865 pending (7 success, 1 in progress,
  6 pending/14 jobs reported). G6 OPEN awaiting B
  (4 boxes empty); no G07/G08 decision; no new drill;
  Guild/latency/BYOK/port-slice flags OFF. Still
  NOT_SURPASS/NOT_READY, saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 07:37+07 — Exact-main CI run 52400393164
  for `faa950891ea5af9f345352323c43dcc99ff3b044`
  completed/failure 07:36:45+07 (11 success, 5 failure/16
  jobs: mac-fast, coverage-shard (2), baseline-shard (3),
  baseline, coverage). LiVerse main `d3c12dbe…`, no merge
  after PR #790; exact-main CI 52417054865 pending
  (12 pending, 2 in progress/14 jobs reported). PR #797
  open/draft head `04e1e7dc…` CI 52412963087 in progress
  (14 success, 1 in progress/15); G6 OPEN awaiting B
  (4 boxes empty); no G07/G08 decision; no new drill;
  Guild/latency/BYOK/port-slice flags OFF. Still
  NOT_SURPASS/NOT_READY, saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 07:31+07 — PR #790 merged 07:28:01+07
  (port-slice queue/mission/sealed L0 behind
  `LIVERSE_PORT_SLICE_L0` default OFF/OFF), merge
  `d3c12dbee9a77882f3852e75e4e117398de928fc`, LiVerse main
  now `d3c12dbe…`, exact-main CI 52417054865 pending;
  exact-main CI 52415239087 for `69698367…`
  completed/cancelled 07:28:05+07, 0 jobs. PR #797
  open/draft head `04e1e7dc…` CI 52412963087 pending
  (14 success, 1 pending/15); exact-main CI `faa95089…`
  in progress (10 success, 4 failure, 1 in progress/15);
  G6 OPEN awaiting B (4 boxes empty); no G07/G08 decision;
  no new drill; Guild/latency/BYOK flags OFF. Still
  NOT_SURPASS/NOT_READY, saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 07:20+07 — BYOK sealed LAB drill DRILL_OK
  07:16:16+07 (OFF BYOK_DISABLED exit 0/no DB, ON synthetic
  mock health 200/tenant 201/key 201/call 200 secret absent/
  float 400, OFF again DB sha256 518f62d7… unchanged, flag
  absent from LAB plist, healthz 200/200; LAB only, OPEN-1
  OPEN, flag OFF). PR #797 open/draft head `04e1e7dc…` CI
  52412963087 pending; exact-main CI `faa95089…`/`69698367…`
  pending; no merge after #792; G6 OPEN awaiting B (4 boxes
  empty); no G07/G08 decision; Guild/latency/BYOK flags OFF.
  Still NOT_SURPASS/NOT_READY, saving 0s, revenue $0, no
  ABBA fired, no platform score.

- 2026-12-29 07:16+07 — PR #792 (BYOK module, default-OFF
  LIVERSE_BYOK flag) merged 07:15:00+07, merge `69698367…`,
  exact-main CI 52415239087 pending; exact-main CI
  52410416631 for `a79211c0…` completed/cancelled 07:15:03+07
  (0 jobs, superseded). PR #797 open/draft, head `04e1e7dc…`
  CI 52412963087 pending; exact-main CI `faa95089…` pending;
  G6 OPEN awaiting B (4 boxes empty); no G07/G08 decision;
  Guild/latency flags OFF. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA fired, no platform score.

- 2026-12-29 07:07+07 — PR #797 exact-head CI run 52411128096
  on `406bbbd0…` completed/cancelled 07:01:04+07 (4 success,
  3 failure, 9 cancelled, 16 jobs); open/draft, not merged,
  latency flag OFF, head `04e1e7dc…` CI 52412963087 pending.
  G6 OPEN awaiting B (4 boxes empty); exact-main CI
  `faa95089…`/`a79211c0…` still pending; no G07/G08 decision;
  Guild/latency flags OFF; no new merge after #799. Still
  NOT_SURPASS/NOT_READY, saving 0s, revenue $0, no ABBA
  fired, no platform score.

- 2026-12-29 06:59+07 — PR #797 exact-head CI run 52409249858
  on `65bd7f69…` completed/cancelled 06:49:34+07 (4 success,
  3 failure, 9 cancelled, 16 jobs); open/draft, not merged,
  latency flag OFF, head `406bbbd0…` CI 52411128096 pending.
  Sealed LAB drill for merged #799 (`a79211c0…`) 06:45+07:
  overlay 6/6, LAB tests 26/26, OFF-ON-OFF PASS, restored
  flag OFF (LAB only). G6 OPEN awaiting B; exact-main CI
  `faa95089…`/`a79211c0…` still pending; no G07/G08 decision;
  Guild/latency flags OFF. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA fired, no platform score.

- 2026-12-29 06:44+07 — Exact-main CI run 52394871780 for
  `5dd50454…` terminal completed/success 16/16 at 06:27:18+07;
  drill5 estimator re-check 06:34+07 still fails all three
  READY gates (p50 +3.83s, p90 +33.31s, trust 60.2%).
  PR #799 merged 06:41:27+07 (`a79211c0…`, flag OFF),
  exact-main CI 52410416631 pending. PR #797 CI 52407134966
  on `22d389f9…` completed/cancelled 06:40:05+07 (3 success,
  4 failure, 9 cancelled); open/draft, not merged, flag OFF,
  head `65bd7f69…` CI 52409249858 pending. Guild sealed LAB
  drill pack local 14/14, flag OFF/OFF, not wired_live.
  G6 OPEN awaiting B, exact-main CI `faa95089…` still
  pending, no G07/G08 decision. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA fired, no platform score.

- 2026-12-29 06:26+07 — PR #797 exact-head CI run 52391669895
  on `ea1279d2…` terminal completed/failure at 06:13:34+07
  (15 success, coverage failure, 16 jobs). PR #797 still
  open/draft, not merged, latency flag OFF; head moved to
  `22d389f9…`, new CI run 52407134966 pending since
  06:19:28+07. Trigger check 06:24–06:25: LiVerse main still
  `faa95089…`, no merge after #793, G6 OPEN with 4 checkboxes
  empty, exact-main CI for `5dd50454…` queued 15/16 and for
  `faa95089…` pending, no G07/G08 decision, no new sealed
  drill, Guild/latency flags OFF. Still NOT_SURPASS/NOT_READY,
  saving 0s, revenue $0, no ABBA fired, no platform score.

- 2026-12-29 05:40+07 — Wire slice 2 PR #793 merged
  `faa95089…` at 05:35+07 after exact-head CI run 52386999731
  success 16/16 (CAND-3497..3499 compaction gate behind
  `LIVERSE_COMPACTION_GATE` OFF/OFF, 6 files +257/-4, blind
  audit PASS-NOTE with 3 enablement blockers binding).
  Isolated drill OFF 17/17, ON fail-closed exactly as expected
  while gate facts are not supplied, OFF again 17/17; no live
  LAB flip and no wired_live claim. Trigger check 05:38–05:39:
  G6 OPEN, PR #797 CI pending 14/15 and not merged, exact-main
  CI for 5dd50454 pending 14/15, no G07/G08 decision, Guild
  and latency flags OFF. Still NOT_SURPASS/NOT_READY, saving
  0s, revenue $0, no ABBA fired, no platform score.

- 2026-12-29 05:22+07 — LF-MEM PR #803 sealed LAB drill PASS
  at ~05:10+07: hash gate ok, targeted 6/6, functional PASS,
  LAB healthz ok, resume gen1 succeeded, L1 PASS by GEMINI,
  sealed=1 verified 1/1, post-seal phase0 6/6 and L0 exit 0.
  No fallback receipt was found, so no claim that the fallback
  fired in the real audit; B acceptance remains pending.
  Judge calibration J1/J3 completed 12/12 each with audit
  COMPLETE_HEALTHY; original thresholds PASS all three seats,
  but the supplementary MAE/at-least-11-of-12 threshold FAILs
  at J1 and J3, so G07 stays OPEN. Trigger check 05:20–05:21:
  G6 OPEN, PR #797 CI pending and not merged, exact-main CI
  for 5dd50454 pending, no new merge, flags OFF. Still
  NOT_SURPASS/NOT_READY, saving 0s, revenue $0, no ABBA fired,
  no platform score.

- 2026-12-29 05:05+07 — LF-MEM PR #803 merged `5dd50454…` at
  05:01+07 after exact-head CI run 52373473550 success 16/16
  (schema-less retry after json_schema HTTP 400; 3 files
  +440/-6). Sealed LAB drill interrupted, no verdict yet, so
  no wired_live claim from this merge. Trigger check
  05:02–05:04+07: PR #797 CI run 52391669895 still pending
  (11 success, 4 coverage shards pending, 0 failure), not
  merged, flag OFF; calibration J1/J3 cron 04:55+07 passed
  with no result yet; G6 acceptance still OPEN awaiting B;
  Guild flag OFF/OFF. Still NOT_SURPASS/NOT_READY, measured
  saving 0s, revenue $0, no ABBA fired, no platform score.

- 2026-12-29 04:44+07 — Latency PR #795 merged `af587eb3…` at
  04:41+07 after exact-head CI run 52368538256 success 16/16;
  flag `LIVERSE_AUDIT_OVERLAP` default OFF, LINE untouched.
  PR #797 rebased onto the new main as `ea1279d2…` (6 files,
  patch identical to the audited diff), exact-head CI run
  52391669895 pending at 04:43+07, not merged. ABBA READY-packet
  checker adversarial layers 5 (04:30+07) and 6 (04:42+07)
  patched fail-closed to 50/50 each, regressions 50/50, real
  packet still NOT_READY with 6 gates open and 15/15 boxes blank;
  calibration J1/J3 still scheduled after ~04:52+07 quota reset.
  No saving claimed from a flag-OFF merge. Still
  NOT_SURPASS/NOT_READY, measured saving 0s, revenue $0,
  no ABBA fired, no platform score.

- 2026-12-29 04:24+07 — Guild PR #794 merged `d3d25c2e…` at 04:19+07
  after exact-head CI 16/16 (attempt 2); flag `LIVERSE_GUILD_ARENA`
  OFF/OFF on main, Tripo gate CLOSED 0/30, LINE untouched. Sealed
  LAB drill PASS: OFF 404, ON procedural count=30 scene enabled,
  GLB 403, real-clock FPS 60–62 (p95 16.70ms), tripo without ack
  BLOCKED, OFF again 404. Enabling the flag is a separate decision,
  not done. Still NOT_SURPASS/NOT_READY, measured saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 04:19+07 — PR #800 merged `c26dbeb8…` at 03:50+07 after
  exact-head CI 16/16; sealed LAB deploy drill PASS (pid 55322,
  verdict-schema sha256 `bc8045c4…` matching main, healthz ok).
  DF-CLOSE r2 sealed=1 verified 1/1 stands, G6 acceptance still OPEN.
  ABBA calibration patch v1 applied to original code; READY-packet
  checker adversarial layer 4 patched to 50/50, 6 gates still open,
  15/15 boxes blank. Still NOT_SURPASS/NOT_READY, measured saving 0s,
  revenue $0, no ABBA fired, no platform score.

- 2026-12-29 03:06+07 — Dogfooding DF-CLOSE r2 watcher fired on the
  real load gate (load1 7.31/6.61/4.81, 3x45s) and sealed: Gemini
  Helium cross-family audit PASS, VERIFIED_PASSED awaiting auto-merge
  grant, mission COMPLETE sealed=1 verified=1/1, cleanup ASSERT_OK.
  PR #795 fix-head CI still pending (9 success / 6 pending / 0 failure
  at 03:05:38+07), nothing merged. Still NOT_SURPASS/NOT_READY,
  measured saving 0s, no ABBA fired.

- 2026-12-29 02:58+07 — Latency PR #795/#797 exact-head CI both
  terminal FAILURE (coverage gates; #795 79.17% < 80% floor,
  test-only fix CI rerunning; #797 14/16), nothing merged, flag OFF.
  Dogfooding acceptance still OPEN (watcher not fired, load gate
  unmet); calibration v3 Opus seats still waiting on quota.
  Still NOT_SURPASS/NOT_READY, measured saving 0s, no ABBA fired.

- 2026-12-29 02:19+07 — FULL-audit dry-run 5/5 PASS VERIFIED_PASSED
  (Helium auditor completed every task, no transport error this run;
  median 177243ms descriptive only); pre-seed brief overhead
  93-136ms on valid fresh starts (<=1000ms bar). Calibration round 3
  still incomplete (Opus seats waiting on quota).
  Still NOT_SURPASS/NOT_READY, measured saving 0s, no ABBA fired.

- 2026-12-29 01:57+07 — Drill5 estimators landed NOT_READY (p50 +3.83s,
  p90 +33.31s, trust_share 60.2%; load gate declared not clean);
  dry-run both sides 20/20 pass but LiVerse audit OFF_OWNER (FULL-audit
  Helium transport BLOCKED) so official config FAIL; calibration
  round 3 interim J2 PASS, Opus seats waiting on quota.
  Still NOT_SURPASS/NOT_READY, measured saving 0s, no ABBA fired.

- 2026-12-29 00:45+07 — Blind-grader calibration round 2 FAIL under both
  threshold systems (J1 9/12, J2 10/12, J3 8/12; MAE 6.91/5.92/7.50);
  commit pins 878cb3e8/fbff0c56 verified blob-for-blob, LAB mutating is
  not a freeze pin; drill5 estimators still not landed past ETA.
  Still NOT_SURPASS/NOT_READY, measured saving 0s, no ABBA fired.
- 2026-12-29 00:06+07 — Drill4 NOT_READY (p90 CI hi +0.25, trust 0.712),
  drill5 running past deadline, ABBA input package frozen, blind-grader
  calibration round 1 FAIL (8/12, 9/12; safety PASS), Harbor gate still
  closed (0 public, NOT_CONFIGURED). Still NOT_SURPASS/NOT_READY,
  measured saving 0s, no ABBA fired, no platform score.
- 2026-12-28 05:00+07 — [Overnight final results](trajectory/2026-12-28-overnight-final.md): Overnight final: NOT_SURPASS/NOT_READY, target not met. Latency PR770/774/775 merged CI16/16 blind PASS, saving 0s, drill/ABBA not fired; exact-main green 4a90db1f/3110ce73/7ff16fcb, main 8407e828 pending, PR773 coverage cured but CI cancelled x3 not merged; cohort 10/10, Deep sealed, guard probe leaks 2/13, dogfooding acceptance OPEN (corrects 04:23 CLOSED row); Tripo 27/30 landed missing 3, optimized, eye-gate captured, wired_live=0; benchmarks adapter-v2 tests 8/8, no score, gates GH_TOKEN/vault/Runta/sandbox; platforms unchanged, no verified score anywhere.
- 2026-12-27 23:37+07 — Latency-bind: PR #764 89c5519c + #774 652d8690 + #770 a388d3ac merged (flag OFF, saving_s=0); exact-main CI 52138521735 in progress; #772 rebased head b295a4db ahead1/behind0, CI 52138937648 pending; latency flags OFF/OFF deadline 2027-01-10; drill not fired: Still NOT_SURPASS/NOT_READY; measured saving 0s; merge != wired_live
- 2026-12-28 01:40+07 — Latency-bind wiring merged: PR #775 merge `3110ce73` flag OFF saving_s=0, exact-head CI 52148625057 success 16/16, blind PASS; #772 merged `4a90db1f`, #766 merged `3a1bed7c`; exact-main CI 52153745829 pending; axis B drill prep 10/10 tests, preflight 6 blockers, drill not fired: Still NOT_SURPASS/NOT_READY; measured saving 0s; merge != wired_live
- 2026-12-28 03:36+07 — Latency-bind FK fix merged: PR #777 merge `7ff16fcb` flag OFF saving_s=0, exact-head CI 52154671094 success 16/16, blind PASS; PR #778 drill-host merged `2b66c645` exact-head CI 52163182935 16/16; prior freezes `3110ce73`/`7ff16fcb` invalid (main moved); new freeze candidate `2b66c645`, exact-main CI 52166829871 pending; pins exit 3 (11 blockers), TTL60 not started, drill not fired: Still NOT_SURPASS/NOT_READY; measured saving 0s; merge != wired_live
- 2026-12-28 04:03+07 — [A-latency] Latency merge chain PR769-779 (769/770/772/775/777/778 merged, 776 duplicate closed, 779 blind PASS CI pending not merged): PR769 bf1c6f58, PR770 a388d3ac, PR772 4a90db1f, PR775 offer call-site 3110ce73 flag OFF, PR777 FK fix 7ff16fcb, PR778 drill-host 2b66c645 merged (blind PASS + exact-head CI); PR776 duplicate closed superseded, not merged; PR779 driver head919472b2 blind PASS tests20/20 tsc0, CI52168851946 pending, NOT merged. Measured saving 0s, sealed drill n120/ABBA not fired. NOT_READY/NOT_SURPASS; merge != wired_live.
- 2026-12-28 04:23+07 — [B-cohort/dogfood] Cohort 10/10 slots sealed; dogfooding acceptance CLOSED (dfacc7.30 residual2, fresh u03): Cohort 10/10 VERIFIED_PASSED slots (M01, M03-M09 + M02b/M10b replacements sealed 2026-12-27 21:42/21:44+07, original M02/M10 CANCELLED disclosed; post-seal L0+L1 PASS, family_overlap0; freeze-8of8 NOT_EVIDENCED). Dogfood u03 VERIFIED_PASSED, L1 PASS, leaks0/13, guard seal PASS receipt_sha256 3c14cbf9, cleanup assert OK; semantic guard NOT_CLAIMED (tripwire only). Acceptance CLOSED. No latency saving; verdict NOT_SURPASS/NOT_READY.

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
