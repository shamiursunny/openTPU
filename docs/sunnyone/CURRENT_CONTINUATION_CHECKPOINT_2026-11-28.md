

## 2026-11-29 live-state refresh and raw-word MM test plan

Read these two new records before the next engineering change:
- `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_STATE_REFRESH.md`
- `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`

- Live feature branch HEAD at start of this update: `a48545b414016d598e249bef4ca362c835648f50`; parent `e6208ce9d2d071ef149499ff125da9a9ee761892`. The subsequent commits in this continuation are documentation-only and are listed in the addendum; re-resolve HEAD before any source edit.
- Main independently resolved to `d84db55712aba0d40811d7762cb052f05d55b7e5`, unchanged and off-limits. Live compare at start: 1,249 ahead / 0 behind. GitHub reports the feature branch unprotected; that does not relax the explicit no-main-write rule.
- Added a detailed raw-eight-word MM test matrix, no-side-effect observability contract, boundary cases and isolated manual-only CI requirements. This is test design, not implemented pytest or RTL.
- MM guard remains OPEN. GALL must be an explicitly resolved target capability; do not infer it from WG>1 without proving the target invariant. Exact DRAM_BYTES is not uniformly propagated through simulation, board and ASIC tops; AW overflow is not equivalent to aperture validation.
- No RTL/test/workflow implementation changed and no tests ran. No new passing result is claimed. Existing evidence remains exact-SHA bounded in the 2026-11-29 fast-track audit.
- Do not rerun groups 3.1/3.2/4 solely for reassurance; do not restart cancelled run `45765362426`. Zero spend; no PPA retry or hardware purchase.
- Manufacturer handoff remains **NOT READY**.

Next sequence: freeze target parameters and aperture scope; implement raw-word tests plus cycle-level no-side-effect monitoring; add and manually dispatch the isolated exact-SHA workflow through an authorised actor; then implement the widened synthesizable R-stage guard. Follow with focused tests and a deliberately scoped final regression.


## 2026-11-29 live-source audit continuation

Latest source/workflow audit: `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_LIVE_SOURCE_AUDIT.md`.

- Feature branch HEAD before the documentation save: `1561c866a6b102311b14aff32a939d3fbb336e3b`; main: `d84db55712aba0d40811d7762cb052f05d55b7e5`; compare 1,255 ahead / 0 behind.
- Branch-scoped Actions queries: 0 in-progress, 0 queued. No workflow dispatched.
- Current sequencer blob `c8fbaf00f278edd883059cd9d1e4571780b7dd5e` has no MM pre-dispatch guard and its parameter header lacks the required MM geometry/capability parameters, including KT/SPLMM. Slice blob `92d0006245c8fd6878ead9e4f55cf676aee09b35` has the relevant geometry/capability sources. Exact DRAM aperture is still not uniformly propagated.
- No RTL, test or workflow source changed; no tests were run. Do not call this a verification pass.
- MM guard remains the critical next implementation gate. Freeze target parameters/aperture, finish instantiation census, implement raw-word tests plus cycle-level no-side-effect monitoring, establish the manual exact-SHA workflow and authorised dispatch, then implement the synthesizable R-stage guard.
- Main remains off-limits; zero spend; preserve historical successful tests and cancelled run 45765362426; manufacturer handoff remains NOT READY.

## 2026-11-29 follow-on — MM parameter freeze review

New source-backed review: `docs/sunnyone/MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`.

- Resolved production GALL invariant: target `opentpu/target.py` derives `GALL = WG > 1`; RTL MXU independently defines `GA = (WG > 1)`. No separate GALL sequencer parameter is needed for supported hardware target builds.
- Resolved FIFO admission from MXU source assertions: natural replay only at M>MCOLS (int8 KB<=DEPTH; packed 4-bit ceil(KB/2)<=DEPTH); grouped replay only at WG>1, grouped command, M>1 (KB<=DEPTH). No universal FIFO_DEPTH>=ACT_BLOCKS rule.
- Confirmed simulator/RTL assertion gaps: PAIR+W8 lacks matching MXU assertion; RMAX/ASCALE M<=MCOLS is asserted only for GA in MXU, while ISA simulator applies it for WG=1 too. Sequencer must reject both pre-dispatch.
- SPLMM target prerequisite is SEQ_WC && WG>1; actual slice WAITC wiring must be verified during implementation. Exact DRAM aperture remains unresolved across board/simulation/ASIC integration.
- No RTL/test/workflow changes and no tests run. Next: implement raw-word tests and test-only cycle monitors, isolate a manual exact-SHA workflow, then R-stage guard. Main off-limits; no spend; manufacturer handoff NOT READY.

## 2026-11-29 GALL contract reconciliation

The normative MM guard contract, raw-word test matrix and integration census were reconciled against the source-backed parameter freeze review. For supported production hardware targets, GALL is derived as `WG > 1` by `opentpu/target.py` and `otpu_mxu.sv`; the sequencer already receives WG, so no separate GALL parameter is required. Removed the unsupported idea of a separate PAIR target capability. SPLMM remains a distinct target capability requiring the target's `SEQ_WC && WG > 1` prerequisites. No RTL, test source or workflow was changed; no tests were executed. The guard implementation remains blocked pending raw-word tests, cycle-level side-effect observability, a manual exact-SHA workflow and the authorised baseline run. Exact DRAM aperture remains unresolved and is not covered by AW overflow alone. Protected `main` remains untouched; no historical RTL groups or PPA were rerun.
