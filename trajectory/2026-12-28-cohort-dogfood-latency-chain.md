# Cohort 10/10 + dogfooding acceptance closed; latency chain PR769–779 — 2026-12-28 04:23+07

**Current verdict: NOT_SURPASS / NOT_READY. Measured latency saving 0s.**
ABBA20 baseline stands: p50 +20.25s, p90 +47.145s, trust 14.41%, lost 17/20.
No sealed drill n120 and no ABBA n>=80 have fired. Merge != wired_live.

## Cohort 10/10 (measured, sealed 2026-12-27 evening +07)

- 10/10 slots VERIFIED_PASSED: M01, M03–M09, plus replacements M02b
  (manifest-sealed 21:42:29+07) and M10b (21:44:14+07). Original M02/M10 were
  CANCELLED (signer condition owed / freeze rubric trap) — disclosed, not hidden;
  replacements count the slots.
- Post-seal external receipts: every slot L0 PASS + L1 PASS, family_overlap 0.
- Honest limit: freeze-8of8 is NOT_EVIDENCED (0 gate receipts on that freeze);
  the 8/8 claim binds the authenticated build+anchor pair only. Cohort result
  does not by itself prove guard/sandbox wired_live.

## Dogfooding acceptance CLOSED (2026-12-28 04:23+07)

- dfacc7.30 residual2 (escaped-quote EOF + spaces leak classes in the redaction
  guard probe) closed by fresh Deep mission u03: VERIFIED_PASSED, L1 PASS,
  guidanceDelta 0, probe leaks0/13 (all 13 pass; prior generations leaked 2/13).
- Guard seal PASS: receipt_sha256 `3c14cbf9`, freeze `0145e5d3`,
  diffHash `62c8733a`; exact 3-file allowlist diff, package.json/lock unchanged,
  probe-detection/tripwire OK. Cleanup assert OK (no label, no plist).
- Disclosed limits: semantic guard NOT_CLAIMED (tripwire only, as gates
  declared); operate exit flagged seeded-content-changed because the seeded
  README declared file was edited in-epoch (operate-bound defect, disclosed;
  seal checks were replicated post-redact).

## Latency merge chain PR769–779 (measured saving still 0s)

Merged (blind cross-family PASS + exact-head CI): PR769 `bf1c6f58`,
PR770 `a388d3ac`, PR772 `4a90db1f`, PR775 offer call-site `3110ce73`
(flag OFF), PR777 FK fix `7ff16fcb` (flag OFF), PR778 drill-host `2b66c645`.
PR776 duplicate closed superseded, not merged.
PR779 drill driver head `919472b2`: blind PASS, local tests 20/20, tsc exit 0,
CI run 52168851946 pending at 04:03+07 — NOT merged (exact-head green rule).
Sealed LAB deploy, >500k receipt, pins, drill n120, estimators and ABBA have
NOT fired. Saving remains 0s until sealed drill receipts exist.

Next: PR779 CI green -> merge -> new freeze exact-main CI -> LAB cleanup ->
sealed deploy flag ON -> receipt -> pins -> drill n120 -> READY gate
(p50 CI95 upper <= 0, p90 CI95 upper < 0, trust <= 18%) -> ABBA n>=80 only if
READY. Every result published here, win or lose.
