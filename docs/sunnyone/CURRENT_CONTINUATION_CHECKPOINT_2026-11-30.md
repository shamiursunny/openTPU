# SUNNYONE X — current continuation checkpoint
Last updated: 2026-11-30
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`

## Resume instruction

When the user says **“Continue and complete the remaining tasks”**, read this checkpoint first, then:
1. `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-30_HARNESS_RUN_46132183828.md`
2. `docs/sunnyone/ENGINEERING_PROGRESS_LEDGER_2026-11-30.md`
3. `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-30_LIVE_AUDIT.md`
4. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md`
5. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`
6. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`
7. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`
8. `docs/sunnyone/FPGA_PLATFORM_REUSE_AND_PROTOTYPE_ROUTE_2026-11-30.md`
9. `docs/sunnyone/MANUFACTURER_HANDOFF_READINESS_MATRIX.md`

Before any further write or test action, re-resolve the live feature HEAD, main SHA, ahead/behind count, current Actions state and available execution/dispatch capabilities. Do not rely on SHAs in an older checkpoint.

## Repository controls

- Last confirmed feature HEAD after the harness evidence addendum commit: `ff4cb98d9774f74da7cbcf5e87984450780e857a`. This checkpoint itself is being committed next, so re-resolve HEAD on resume.
- Protected/off-limits main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- Compare immediately before the two documentation commits: 1,305 ahead / 0 behind.
- Main is absolutely off-limits: never write to, merge into or modify it.
- All changes in this state-save operation are documentation-only on the feature branch.
- No paid compute, PPA retry, hardware, IP licence, fabrication, packaging or lab spend without explicit approval.

## Newly confirmed workflow evidence

GitHub Actions run `46132183828` (workflow `SUNNYONE workload harness tests (metric fixture correction)`, run #32) is verified successful at exact source SHA `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`.

- Job `harness-unit-tests`: success.
- Exact-SHA checkout: confirmed in job log.
- Python 3.12 setup, Verilator 5.032 installation and Python compilation: successful.
- Deterministic SUNNYONE unittest suite: **47/47 passed**, 52.079 seconds, log ends `OK`.
- No failures, skips or deselections shown in this suite log.
- No artifacts.
- Node.js 20 deprecation annotation is a non-fatal maintenance warning.
- Run URL: https://github.com/shamiursunny/openTPU/actions/runs/46132183828

This is preserved historical software-harness evidence, not a test of current HEAD, not MM guard verification, and not FPGA/board/silicon qualification. Do not rerun it solely for reassurance.

## Current MM pre-dispatch guard release sequence

**0/7 complete (0%)**. This is only the MM release sequence, not the overall AI-X project percentage.

1. MM-01 raw eight-word MM instruction tests — OPEN.
2. MM-02 simulation-only cycle-level side-effect monitor/parser — OPEN.
3. MM-03 manual-only exact-SHA workflow — OPEN.
4. MM-04 authorised pre-guard baseline run — BLOCKED ON AUTHORISED DISPATCH.
5. MM-05 synthesizable widened-arithmetic R-stage guard — BLOCKED BY MM-01..MM-04.
6. MM-06 focused MM suite — BLOCKED BY MM-05 AND EXECUTION ACCESS.
7. MM-07 justified broader regression — BLOCKED BY MM-06.

Safe order: implement and review MM-01/MM-02/MM-03; obtain authorised exact-SHA baseline; only then modify production guard RTL; run focused suite; scope broader regression separately.

Do not edit production guard logic in `rtl/seq/otpu_seq.sv` or `rtl/top/otpu_slice.sv` before MM-01 through MM-04 are satisfied. The connected GitHub tool surface does not expose workflow dispatch. Use a genuine repository execution environment; do not claim tests ran if they did not.

## Preserved restrictions

- Do not rerun RTL groups 3.1, 3.2 or 4 solely to reconfirm historical passes.
- Do not restart cancelled run `45765362426`.
- Do not rerun run `46132183828` just to reconfirm its green result.
- Preserve exact-SHA scope for all historic test evidence.
- No speculative RTL edits or documentation-only progress inflation.

## FPGA and manufacturer status

Existing FPGA integration leads remain YPCB-00338 / Kintex-7 XC7K480T and BCU1525 / VU9P. No board purchase/selection, fresh current-HEAD synthesis or fresh board test is recorded. YPCB-00338 remains the reuse-first option only if the exact card and suitable Vivado entitlement are already accessible; BCU1525 is conditional on board, compatible DDR4 UDIMMs, cooling, host and VU9P-enabled Vivado access.

Manufacturer handoff: **NOT READY**. Outstanding gates include MM guard, lint/width/latch/UNOPTFLAT closure, formal/SVA, CDC/RDC, DFT, SRAM mapping, production PCIe/SerDes/DMA/IOMMU/DDR contracts, FPGA fit, routed physical signoff, measured power/thermal/reliability and manufacturer-specific dossier. No sponsor, free fabrication, packaging, silicon sample or manufacturer acceptance is confirmed.

## Next action

Start with MM-01/MM-02/MM-03 only when a repository checkout and supported simulator/test tools are available. Record exact source SHA and actual test output. If execution access is still absent, report that blocker accurately and do not make speculative source edits. Keep the user informed with concise, evidence-based progress and avoid repeating completed audits.
