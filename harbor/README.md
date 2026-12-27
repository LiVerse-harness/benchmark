# Harbor real LiVerse job — preparation (no score yet)

Status 2026-12-27: Harbor org `liverse` exists; only an oracle hello-world
smoke job has run (mean 1.00 — infrastructure smoke, NOT a LiVerse score).
No real LiVerse job has run or been uploaded. This directory is the exact
preparation so the first real job is one command once credentials are injected.

## Prerequisites (all fail-closed)
1. Pinned LiVerse CLI installable in the task container: `install/install.sh`
   at pin `d802bd592524778a968efff18231b8bcc68d8055`, tarball sha256
   `d83ddb730bc84d10ff98bb0877943fbc41234864bc1884dc2d175622624839c0`
   (authenticated download verified 2026-12-27; build/`liver --version`
   inside a container still pending — see trajectory).
   Private repo ⇒ read-only `GH_TOKEN`/`GITHUB_TOKEN_FILE` secret at runtime
   only, never baked into an image or committed.
2. Provider key via vault env `LIVERSE_PROVIDER_KEY` only.
3. Adapter installed in the Harbor process: `pip install ./adapter`
   (CustomAgent `liverse_bench.harbor_agent:LiVerseAgent`).
4. Exactly one fixed model per row (Arena rule).

## Ladder (pre-registered, smallest real first)
- S0 oracle 1×1 — done (hello-world smoke).
- S1 LiVerse 1 task × 1 trial, Terminal-Bench 4.1.0, `--upload` private first,
  inspect trajectory, then public. Cost: 1 trial inference + sandbox seconds
  (see QUOTES.md); exact quote recorded before firing.
- S2 5×1 → S3 66×1 → S4 66×5 leaderboard row only after ATIF trajectory
  emission is implemented (mandatory for leaderboard validity; adapter does
  not emit ATIF yet — declared gap) and the 4.1 community-submission channel
  is re-verified.

## Commands
See `job-terminal-s1.sh` and `job-arena-lite.sh`. Both refuse to run when
`LIVERSE_INSTALL_CMD` / `LIVERSE_CLI_CMD` / `LIVERSE_PROVIDER_KEY` are unset.
Timeout/resource overrides are never used (`timeout_multiplier` stays 1.0).
