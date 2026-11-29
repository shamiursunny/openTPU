# MM pre-dispatch guard — R-stage gap and integration audit

Date: 2026-11-30 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Status: source audit only. No RTL/test/workflow implementation and no simulation run.

## Source baseline

- `rtl/seq/otpu_seq.sv`: `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`
- `rtl/top/otpu_slice.sv`: `92d0006245c8fd6878ead9e4f55cf676aee09b35`
- `rtl/top/otpu_top.sv`: `bb41c9e69e2d15efddfc63b30c2d33cedca02499`
- `opentpu/isa.py`: `17c81a0518bcee5284b912fcb4f08fb3bfadc158`
- `opentpu/rtlsim.py`: `08795e7d6004ee44b560b50badb140f4c8408a19`
- `tests/test_wg_rtl.py`: `677af7a0a31430b95b254ef3d4634648744c8f6c`

## R-stage control flow verified

The sequencer already has a dedicated hardware-side R-stage guard for malformed FSUM VOP commands:

- `fsum_bad` is computed from the resolved command.
- In the R-stage default dispatch case, `dunit < 0 || fsum_bad` sets `error` and `halted`.
- Otherwise, only when `r_take` is true does the sequencer enqueue the command into `p_cmd` and advance.

There is no corresponding MM admission predicate in this R-stage condition. The generic footprint pipeline builds ranges/dependencies for MM but is not itself a complete MM legality check. The current MM task therefore belongs at this pre-enqueue decision point, before `p_v/p_cmd` are written and before any MXU stream/start can occur.

Do not mistake the existing simulation-only WAITC/scoreboard assertions or the MXU's downstream parameter assertions for a raw-instruction pre-dispatch guard.

## Parameter propagation gap

The inspected slice has the target facts needed by the normative contract:

- `MCOLS`, `ACT_ROWS`, `ACT_BLOCKS`, `FIFO_DEPTH`, `WG`, `KT`, and `MXU_SPL`.

Its `u_mxu` instance already receives corresponding geometry/capability values. The `u_seq` instance does not currently receive the complete MM guard contract; the source review confirms it is passed `WG`, but not the full set of geometry/capability parameters.

The normative contract's preferred minimal approach remains:
- explicit sequencer parameters for `MCOLS`, `ACT_ROWS`, `ACT_BLOCKS`, `FIFO_DEPTH`, `KT`, and `SPLMM`;
- derive GALL from `WG > 1` rather than adding a redundant GALL parameter;
- connect resolved slice parameters to the sequencer;
- trace every `otpu_seq` instantiation before changing its parameter interface. The single inspected `u_seq` in `otpu_slice` is not a complete repository-wide instantiation census.

DRAM aperture checking remains separately blocked until the exact target `DRAM_BYTES`/DRAM_LOG2 contract is propagated consistently to every supported sequencer integration. AW overflow rejection must not be misrepresented as full configured-aperture validation.

## Existing test coverage

`tests/test_wg_rtl.py` exercises extensive legal grouped-MM behavior (formats, RMAX/ASCALE, replay, native adapter stalls, posted beats, FIFO variants and width lint). It is not the required malformed raw-word admission suite. It does not prove that a single invalid eight-word MM is rejected before dispatch with zero port-A/B, port-W, TMEM and ACT side effects.

The frozen test matrix remains:
`docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`.

## Implementation sequence refined

1. Complete a repository-wide instantiation census of `otpu_seq` and resolved target parameter propagation.
2. Implement raw eight-word one-fault-at-a-time tests using the existing Verilator test infrastructure. Include positive controls and the following sentinel instruction.
3. Implement a simulation-only side-effect monitor, preserving the main-clock versus `p_clk` distinction in the signal mapping addendum.
4. Add a manual-only exact-SHA workflow. It must not run broad RTL groups or any historical group solely for reconfirmation.
5. Run the focused pre-guard baseline; archive logs and structured counters.
6. Implement widened-arithmetic MM predicate at the R-stage admission point, parameterized from the target contract. Do not add DRAM aperture coverage until its interface blocker is resolved.
7. Run focused negative/positive verification, then only the justified regression subset.

## Current status

- MM-01 raw-word tests: not implemented.
- MM-02 side-effect monitor: signal mapping documented; monitor not implemented.
- MM-03 dedicated workflow: not implemented.
- MM-04 baseline run: not run.
- MM-05 synthesizable guard: not implemented.
- MM-06 focused verification: not run.
- MM-07 justified broader regression: not run.
- Tests executed in this continuation: none.
- No RTL or existing test files changed.
- Protected `main` remains at `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- Manufacturer handoff remains **NOT READY**.

The source findings are a design refinement, not completed engineering tasks. Do not increase the 0/7 implementation-and-verification completion count on their basis.
