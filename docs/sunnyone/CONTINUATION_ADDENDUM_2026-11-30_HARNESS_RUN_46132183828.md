# SUNNYONE X — harness verification evidence and state update
Date: 2026-11-30
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Feature HEAD before this documentation update: `f9b6a8969bdf8699eed5f864243e261e69b85dc8`
Protected/off-limits main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`
Compare at this audit: 1,305 ahead / 0 behind.
Manufacturer handoff: **NOT READY**.

## Newly verified evidence — GitHub Actions run #32

The user's screenshot was reconciled against GitHub's run metadata, job listing and complete job log.

- Run ID: `46132183828`
- Workflow: `SUNNYONE workload harness tests (metric fixture correction)`
- Workflow file: `.github/workflows/sunnyone-workload-harness.yml`
- Event: push
- Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
- Exact tested commit: `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`
- Run conclusion: `success`
- Job: `harness-unit-tests`, conclusion `success`, job ID `140939555937`
- Job duration shown in screenshot: 1m 12s; total run duration: 1m 15s.
- The job checked out the exact SHA above, set up Python 3.12, installed Verilator 5.032, installed project dependencies, compiled five SUNNYONE benchmark/trace modules with `py_compile`, then ran `python -m unittest discover -s tests -p 'test_sunnyone_*.py' -v`.
- Log result: **Ran 47 tests in 52.079s; OK**.
- All 47 individual tests reported `ok`; no failure, skip or deselection was shown in this suite log.
- Artifacts: none.
- Annotation: Node.js 20 deprecation warning affecting `actions/checkout@v4` and `actions/setup-python@v5`; this was a warning, not a failed step or test.

Run URL: https://github.com/shamiursunny/openTPU/actions/runs/46132183828

## Scope and interpretation

This closes no MM pre-dispatch guard task. The run is a successful workload-harness software test at SHA `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`, not at the current feature HEAD `f9b6a8969bdf8699eed5f864243e261e69b85dc8`. It is not proof of RTL MM guard correctness, FPGA fit, board operation, silicon performance, power, thermal behaviour or manufacturer readiness.

Count this 47-test result as preserved historical exact-SHA evidence. Do not rerun it solely to reconfirm. The Node.js deprecation should be handled as separate workflow maintenance, without disturbing test semantics.

## MM release task register — unchanged

- MM-01 raw eight-word MM instruction tests: OPEN.
- MM-02 simulation-only cycle-level side-effect monitor/parser: OPEN.
- MM-03 manual-only exact-SHA workflow: OPEN.
- MM-04 authorised pre-guard baseline run: BLOCKED ON AUTHORISED DISPATCH.
- MM-05 synthesizable widened-arithmetic R-stage guard: BLOCKED BY MM-01..MM-04.
- MM-06 focused MM suite: BLOCKED BY MM-05 AND EXECUTION ACCESS.
- MM-07 justified broader regression: BLOCKED BY MM-06.

MM release sequence remains **0/7 (0%)**. This is not an overall project completion percentage.

## Safety and anti-loop controls

- Do not modify, merge into or write to `main`; its baseline remains `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- Preserve the green run above; do not rerun it just to check green.
- Do not rerun RTL groups 3.1, 3.2 or 4 solely for reassurance.
- Do not restart cancelled run `45765362426`.
- Do not modify production guard RTL in `rtl/seq/otpu_seq.sv` or `rtl/top/otpu_slice.sv` before MM-01 through MM-04 are satisfied.
- No tests or source implementation were changed by this evidence reconciliation. This documentation update does not increase engineering completion.
- No paid compute, PPA retry, hardware purchase, IP licence, fabrication, packaging or lab spend without explicit approval.

## Next action

Continue with MM-01, MM-02 and MM-03 in an actual repository execution environment; review their implementation and evidence before requesting the authorised exact-SHA pre-guard baseline dispatch. The connected GitHub tool surface used in this session can inspect and commit documentation but does not expose workflow dispatch. Re-resolve feature HEAD, main SHA, comparison and Actions state before any further write or execution.

## Manufacturer handoff

**NOT READY.** Remaining independent gates include the MM guard sequence, lint/width/latch/UNOPTFLAT closure, formal/SVA, CDC/RDC, DFT, SRAM mapping, production PCIe/SerDes/DMA/IOMMU/DDR contracts, FPGA fit, routed physical signoff, measured power/thermal/reliability and manufacturer-specific dossier.
