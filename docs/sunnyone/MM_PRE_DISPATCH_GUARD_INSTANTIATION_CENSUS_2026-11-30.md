# MM pre-dispatch guard — sequencer instantiation census

Date: 2026-11-30 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Status: scoped source census; no RTL/test/workflow changes and no simulation run.

## Verified active RTL hierarchy

Source blob SHAs:

- `rtl/seq/otpu_seq.sv`: `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`
- `rtl/top/otpu_slice.sv`: `92d0006245c8fd6878ead9e4f55cf676aee09b35`
- `rtl/top/otpu_top.sv`: `bb41c9e69e2d15efddfc63b30c2d33cedca02499`
- `sim/verilator/tb_top.sv`: `2b0e1dbeac815a9fe9806a6173c555fa9884a0e3`
- `rtl/exp/seq_vpu/abl/otpu_seq.sv`: `9378afa527a5a70e891cb0ad675c42efb1103c19`

### Production/active module

- The active module definition is `rtl/seq/otpu_seq.sv`.
- The direct instantiation *site* in the active hierarchy is `u_seq` in `rtl/top/otpu_slice.sv` (near line 355). `rtl/top/otpu_top.sv` generates one `otpu_slice` per `s` in `for (genvar s = 0; s < S; s++)`, so elaboration creates `S` sequencer instances from this single site.
- `rtl/top/otpu_top.sv` is the slice-level integration layer; the simulation top `sim/verilator/tb_top.sv` instantiates `otpu_top`.
- Board integration wrappers route through the supported top hierarchy rather than adding a separately observed `otpu_seq` instance.
- The active `u_seq` instance currently passes `WG`, `AW`, `QONCE`, `FSUM` and existing sequencer configuration parameters, but not the full MM geometry/capability contract (`MCOLS`, `ACT_ROWS`, `ACT_BLOCKS`, `FIFO_DEPTH`, `KT`, `SPLMM`).
- Therefore the minimum parameter-interface change is local to the active `otpu_seq` module and its single production instance in `otpu_slice`; the resolved parameter values must still be propagated through `otpu_top` and board/ASIC top parameter maps as appropriate.

### Experimental duplicate module

`rtl/exp/seq_vpu/abl/otpu_seq.sv` also declares a module named `otpu_seq`. Its file header explicitly describes it as an experimental ablation copy and says it is never built into a design. Do not accidentally edit or include it in the production MM guard build. If any future experiment explicitly builds this file, it will need a deliberate compatibility decision; it is outside this production guard change.

## Scope limitation

This is a targeted hierarchy census of the production sequencer and its principal simulation/board integration path, not a machine-generated exhaustive proof over every source file in the repository. Before changing interfaces, the build file lists for all supported targets should be checked to confirm they select `rtl/seq/otpu_seq.sv` and do not include the experimental ablation copy. The GitHub code-search index did not return usable source matches in this session, so no claim of a complete repository-wide text search is made.

## Implementation implications

1. Keep the MM guard in the active production `rtl/seq/otpu_seq.sv` R-stage admission path.
2. Add target MM parameters to the active sequencer and connect them at `u_seq` in `rtl/top/otpu_slice.sv`.
3. Trace `rtl/top/otpu_top.sv` and the board/ASIC parameter maps to ensure values are not defaulted or dropped.
4. Confirm all build manifests exclude the experimental ablation duplicate from production compilation.
5. Keep exact DRAM aperture validation blocked until the configured aperture is propagated consistently; AW overflow alone is not equivalent.
6. Implement raw-word tests and the simulation-only side-effect monitor before synthesizable RTL changes, as required by the frozen MM contract.

## Status

This census narrows the likely interface-change scope; it is not an implementation or verification milestone.

- MM-01 raw-word tests: not implemented.
- MM-02 side-effect monitor: signal mapping documented; monitor not implemented.
- MM-03 dedicated manual workflow: not implemented.
- MM-04 pre-guard baseline: not run.
- MM-05 synthesizable MM guard: not implemented.
- MM-06 focused verification: not run.
- MM-07 justified broader regression: not run.
- No tests executed in this continuation.
- Protected `main` remains untouched.
- Manufacturer handoff remains **NOT READY**.
