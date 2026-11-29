

## 2026-11-29 continuation resume pointer — MM raw-word test plan

Latest continuation records:
- `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_STATE_REFRESH.md`
- `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`
- `docs/sunnyone/CURRENT_CONTINUATION_CHECKPOINT_2026-11-28.md`

At the start of the latest refresh, live feature HEAD was `a48545b414016d598e249bef4ca362c835648f50` (parent `e6208ce9d2d071ef149499ff125da9a9ee761892`); main was independently re-resolved as `d84db55712aba0d40811d7762cb052f05d55b7e5`. Documentation-only commits followed; re-resolve live refs before further source edits. Main is off-limits regardless of GitHub's reported branch-protection metadata.

The MM raw-eight-word test matrix and CI contract are now documented, but not implemented or executed. The synthesizable MM pre-dispatch guard remains OPEN. Freeze GALL/SPLMM/SEQ_WC and DRAM aperture parameters, implement cycle-level no-side-effect test observability, add the manual-only exact-SHA workflow, and obtain authorised dispatch before modifying sequencer/slice RTL. AW overflow must not be represented as configured DRAM aperture validation. Preserve historical successful test evidence and do not rerun groups 3.1/3.2/4 for reassurance or restart cancelled run 45765362426.

Zero spend remains mandatory. Manufacturer handoff remains NOT READY. Use the trigger phrase “Continue and complete the remaining tasks”; first read the two new records above and re-resolve live GitHub refs.


## 2026-11-29 latest continuation pointer — live MM source audit

Read `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_LIVE_SOURCE_AUDIT.md` first, then the raw-word matrix and normative MM guard contract.

The latest audited feature HEAD before documentation updates was `1561c866a6b102311b14aff32a939d3fbb336e3b`; main remains `d84db55712aba0d40811d7762cb052f05d55b7e5` and off-limits. Current sequencer source still has no MM pre-dispatch guard and lacks required geometry/capability parameters. The MM guard is the next critical gate; freeze target parameters/aperture, complete instantiation census, implement raw-word tests and cycle-level no-side-effect monitoring, prepare the manual exact-SHA workflow, obtain authorised dispatch, then implement and verify the synthesizable guard.

No RTL/tests/workflow source changed and no tests ran in this continuation. Preserve prior test evidence, zero-spend rule, cancelled run 45765362426 and the no-duplicate successful RTL group rules. Manufacturer handoff remains NOT READY.

## 2026-11-29 follow-on — MM parameter freeze review

Read `docs/sunnyone/MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md` after the live-source audit. It resolves GALL=WG>1 for production targets, confirms mode-specific FIFO residency from MXU assertions, and records two important simulator/RTL parity gaps (PAIR+W8 and WG=1 RMAX/ASCALE column bounds). The next implementation gate remains raw-word tests plus cycle-level no-side-effect monitors, followed by manual exact-SHA workflow execution and then the synthesizable R-stage guard. Exact DRAM aperture propagation is still unresolved. No RTL/tests/workflow changed and no tests ran in this continuation; manufacturer handoff remains NOT READY.


## 2026-11-29 GALL contract reconciliation

The normative MM guard contract, raw-word test matrix and integration census were reconciled against the source-backed parameter freeze review. For supported production hardware targets, GALL is derived as `WG > 1` by `opentpu/target.py` and `otpu_mxu.sv`; the sequencer already receives WG, so no separate GALL parameter is required. Removed the unsupported idea of a separate PAIR target capability. SPLMM remains a distinct target capability requiring the target's `SEQ_WC && WG > 1` prerequisites. No RTL, test source or workflow was changed; no tests were executed. The guard implementation remains blocked pending raw-word tests, cycle-level side-effect observability, a manual exact-SHA workflow and the authorised baseline run. Exact DRAM aperture remains unresolved and is not covered by AW overflow alone. Protected `main` remains untouched; no historical RTL groups or PPA were rerun.


## 2026-11-29 latest continuation pointer — live MM guard execution gate

Read `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_2332_LIVE_STATE.md` first, then the normative MM guard contract, parameter-freeze review, raw-word test matrix, live integration census and testbench observability audit.

Live feature HEAD at the start of that update: `a4319eb34f29e427a8f648cf1004767922c35c0a`; main baseline `d84db55712aba0d40811d7762cb052f05d55b7e5`; compare 1,285 ahead / 0 behind. GitHub reports both branch refs as unprotected; the explicit no-write-to-main rule remains absolute.

The MM guard is still absent. GALL=WG>1, SPLMM requires SEQ_WC && WG>1, FIFO checks are mode-specific, and exact DRAM byte-aperture validation is deferred pending common wrapper propagation. Raw-word tests, simulation-only accepted-side-effect monitor/parser, manual exact-SHA workflow and authorised baseline run remain prerequisites before production sequencer/slice guard edits. No RTL/test/workflow code or test result is claimed by the state refresh. Preserve exact-SHA historical evidence and all rerun/spend exclusions. Manufacturer handoff remains NOT READY.

Use the trigger phrase “Continue and complete the remaining tasks”; first re-resolve the live feature/main refs and Actions status.


## Primary continuation checkpoint — 2026-11-29

The authoritative resume file is now `docs/sunnyone/CURRENT_CONTINUATION_CHECKPOINT_2026-11-29.md`. Read it first on every new chat, then follow its ordered MM guard references and re-resolve live GitHub refs before acting. The detailed live-state addendum is `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_2332_LIVE_STATE.md`. Resume trigger remains “Continue and complete the remaining tasks”.
