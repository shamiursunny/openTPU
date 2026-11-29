

## 2026-11-29 live-state and MM test-plan refresh

**Status remains NOT READY.** New records: `CONTINUATION_ADDENDUM_2026-11-29_STATE_REFRESH.md` and `MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`.

- Branch HEAD at start of the update: `a48545b414016d598e249bef4ca362c835648f50`; main remains `d84db55712aba0d40811d7762cb052f05d55b7e5` and was not modified. The feature branch itself is reported unprotected; user no-main-write rule remains absolute.
- MM guard remains an OPEN critical release blocker. The new matrix defines raw eight-word positive/negative cases, exact legal-boundary/one-past checks, back-pressure behaviour, sentinel non-execution, and cycle-level proof of no MXU start, port-A/port-B request, TMEM write or ACT write.
- No implementation or test execution is claimed. The matrix is a plan awaiting testbench and workflow implementation.
- GALL target capability and exact DRAM_BYTES propagation remain design decisions. Do not infer GALL solely from WG>1 without target proof; do not equate AW overflow with configured physical DRAM aperture.
- CI dispatch remains a manual authorised-actor requirement; connected tools cannot dispatch the manual workflow. Broad existing CI must not be weakened to avoid fan-out.
- All previous successful evidence is retained without duplicate reassurance runs. No rerun of groups 3.1/3.2/4 solely for reassurance; cancelled run `45765362426` remains cancelled.
- Zero spend. No PPA retry, hardware order, licence, fabrication, packaging or lab work without explicit approval.

Manufacturer release gate cannot be promoted until the MM guard, isolated exact-SHA test evidence, lint/formal/CDC/DFT/memory mapping, production interface, physical implementation and silicon validation gates are closed with evidence.


## 2026-11-29 live source audit

**Status remains NOT READY.** See `CONTINUATION_ADDENDUM_2026-11-29_LIVE_SOURCE_AUDIT.md`.

- Live branch before documentation update: `1561c866a6b102311b14aff32a939d3fbb336e3b`; main unchanged at `d84db55712aba0d40811d7762cb052f05d55b7e5`; compare 1,255 ahead / 0 behind.
- Current sequencer source has no synthesizable MM pre-dispatch guard and lacks the resolved target geometry/capability parameters. The slice declares these sources, but parameter propagation and target-level GALL/SPLMM/SEQ_WC policy must be frozen first.
- Exact DRAM aperture remains unresolved across simulation/board/ASIC boundaries; AW overflow alone is not aperture validation.
- No implementation or test result is claimed. No RTL/test/workflow source changed and no tests were run.
- Release blocker sequence: parameter/aperture contract; complete instantiation census; raw-word test and side-effect monitor; manual exact-SHA workflow plus authorised dispatch; synthesizable guard; focused tests and deliberately scoped final regression.
- Preserve zero spend, no-main-write and historical test exclusions. No PPA retry. Manufacturer handoff remains NOT READY.

## 2026-11-29 — MM parameter/RTL parity review

See `MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`.

Source-verified: GALL=WG>1 for supported hardware targets; FIFO replay conditions are mode-specific; the RTL MXU's simulation assertions do not cover PAIR+W8 or WG=1 RMAX/ASCALE M>MCOLS, both of which the ISA simulator rejects. The sequencer guard must cover these before dispatch. SPLMM requires SEQ_WC and WG>1. Exact DRAM aperture propagation remains unresolved. No RTL or test result is claimed. Manufacturer handoff remains **NOT READY**.

## 2026-11-29 GALL contract reconciliation

The normative MM guard contract, raw-word test matrix and integration census were reconciled against the source-backed parameter freeze review. For supported production hardware targets, GALL is derived as `WG > 1` by `opentpu/target.py` and `otpu_mxu.sv`; the sequencer already receives WG, so no separate GALL parameter is required. Removed the unsupported idea of a separate PAIR target capability. SPLMM remains a distinct target capability requiring the target's `SEQ_WC && WG > 1` prerequisites. No RTL, test source or workflow was changed; no tests were executed. The guard implementation remains blocked pending raw-word tests, cycle-level side-effect observability, a manual exact-SHA workflow and the authorised baseline run. Exact DRAM aperture remains unresolved and is not covered by AW overflow alone. Protected `main` remains untouched; no historical RTL groups or PPA were rerun.


## 2026-11-29 MM guard execution-gate refresh

**Status remains NOT READY.** See `CONTINUATION_ADDENDUM_2026-11-29_MM_GUARD_EXECUTION_GATE.md`.

- Source-backed contract reconciled: GALL derives from WG>1; SPLMM requires SEQ_WC and WG>1; FIFO replay bounds are mode-specific, not universal.
- Synthesizable sequencer MM pre-dispatch guard is absent. Raw-word tests and cycle-level no-side-effect observability remain unimplemented.
- Exact DRAM aperture propagation is unresolved; AW overflow does not establish configured aperture compliance.
- A manual-only exact-SHA workflow and authorised baseline dispatch are prerequisites before production RTL edits.
- No RTL/test/workflow changes or test results are claimed. Protected main remains untouched; no PPA retry, spend or historical duplicate reruns.


## 2026-11-29 — MM guard integration census

See `MM_PRE_DISPATCH_GUARD_LIVE_INTEGRATION_CENSUS_2026-11-29.md`.

The common slice already has the required geometry/FIFO/target parameter sources; its sequencer instantiation is the missing geometry/capability handoff. Production paths are simulation top, FPGA board (single and multi-slice), and ASIC top/chip wrapper. Exact DRAM byte aperture is not common across these paths and remains deferred until a unified contract is propagated. No-side-effect proof needs accepted-handshake instrumentation; instruction counts alone are insufficient. No RTL or test pass is claimed. Manufacturer readiness remains **NOT READY**.


## 2026-11-29 — MM testbench monitor scope correction

See `MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`. The audit found that the earlier side-effect monitor plan omitted grouped port W, a distinct weight-prefetch path for WG>1. The corrected monitor contract includes A/B/W accepted handshakes and W returned beats, sequencer start/release, MXU TMEM writes after grant masking, and ACT data/scale writes. The testbench currently has no structured MM side-effect output/parser. No RTL, tests or workflows changed and no tests ran. Manufacturer handoff remains **NOT READY**.


## 2026-11-30 live continuation audit

**Manufacturer handoff remains NOT READY.** See `CONTINUATION_ADDENDUM_2026-11-30_LIVE_AUDIT.md` and the refreshed continuation checkpoint.

- Live feature HEAD before the documentation update: `45abd7b4c84a161ffdd967fa1ccd90e10fa6b704`; protected/off-limits main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`; compare 1,291 ahead / 0 behind.
- Actions poll: 939 branch-associated historical runs, 0 queued and 0 in progress. No new test run was dispatched.
- The MM guard, raw-word test module, accepted-handshake side-effect monitor/parser and manual exact-SHA workflow remain unimplemented. No test result or RTL change is claimed.
- The next required gate is test/monitor implementation and review, manual-only exact-SHA workflow, authorised pre-guard baseline execution, then the synthesizable guard and focused verification.
- Exact DRAM byte-aperture validation remains deferred until a correct common parameter path exists across simulation, FPGA board and ASIC wrappers.
- Main remains absolutely off-limits. No historical duplicate RTL reruns, PPA retry, purchase, licence or other spend.
