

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
