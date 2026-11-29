# MM pre-dispatch guard — integration census and testability audit

Audit date: 2026-11-29
Inspected source commit: `c3f1f842432d98649acf0dd4c7063f8f7ba0423b`
Repository: `shamiursunny/openTPU`
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Status: source census substantially completed; no RTL or test source modified; guard remains OPEN.

## 1. Direct sequencer instantiation census

The RTL source census located one direct `otpu_seq` instantiation:
- `rtl/top/otpu_slice.sv`, instance `u_seq`, around lines 355–367 at the inspected SHA.
- No separate direct `otpu_seq` instance was found in the inspected top-level integration wrappers.

The `otpu_slice` is instantiated through these integration paths:
- `rtl/top/otpu_top.sv`: one slice per generated slice index `s`.
- `rtl/asic/otpu_asic_top.sv`: one compute slice.
- `rtl/shell/otpu_board.sv`: one fixed slice `u_slice` plus generated `g_slice[s]` instances for additional slices.
- `rtl/asic/otpu_asic_chip_top.sv` wraps `otpu_asic_top`; it does not instantiate `otpu_seq` or `otpu_slice` directly.
- Board-specific tops wrap the board/shell integration rather than instantiating `otpu_seq` directly.

This establishes one sequencer module integration point, with several upstream parameter-propagation paths. It is not a claim that every one of the repository's 128 SystemVerilog files was exhaustively parsed by a compiler-based instance scanner; the direct integration paths above were source-inspected.

## 2. Exact current parameter propagation

At `otpu_slice.sv`:
- Available local parameters include `D`, `MCOLS`, `ACT_BLOCKS`, `ACT_ROWS`, `FIFO_DEPTH`, `WG`, `KT`, `MXU_SPL`, and `AW`.
- `u_seq` currently receives `D`, `WG`, `AW`, and unrelated existing sequencer settings.
- `u_seq` does **not** currently receive `MCOLS`, `ACT_BLOCKS`, `ACT_ROWS`, `FIFO_DEPTH`, `KT`, or `MXU_SPL`.
- `u_mxu` receives `MCOLS`, `ROWS(ACT_ROWS)`, `DEPTH(FIFO_DEPTH)`, `WG`, `KT`, `SPL(MXU_SPL != 0)`, and `DAW(AW)`.

Implication: the sequencer currently has enough information to identify WG mode but not enough elaboration-time information to perform the complete target-dependent MM static admission checks. The guard cannot be added safely as a one-file edit to `otpu_seq.sv`.

## 3. Upstream target paths and unresolved aperture

- `otpu_top.sv` carries `DRAM_WORDS` and `AW`; its slice instantiation passes AW but does not expose a named DRAM aperture parameter to the sequencer.
- `otpu_asic_top.sv` carries AW and external memory interface widths; the inspected top-level parameter list does not declare an exact DRAM_BYTES/DRAM_LOG2 aperture.
- `otpu_board.sv` declares `DRAM_LOG2` and derives `CH_LOG2`, but its slice parameter map passes AW and does not pass DRAM_LOG2 to the slice.
- Therefore AW overflow rejection is not equivalent to the configured physical DRAM aperture check. Do not claim full simulator DRAM-range parity until the aperture source and propagation are defined for each integration target.

## 4. Resolved capability rules

- `WG` is already passed to `otpu_seq`.
- GALL is the all-grouped mode when WG>1. The later parameter-freeze review confirms the production invariant in both `opentpu/target.py` (`GALL` defaults to `WG > 1`) and `otpu_mxu.sv` (`GA = WG > 1`). The sequencer already receives WG, so derive GALL from WG; no separate GALL input is required for supported hardware target builds.
- `KT` and `MXU_SPL` are already resolved parameters at slice level and are passed to `u_mxu`, but not `u_seq`.
- `SPLMM` requires the target's documented `SEQ_WC && WG > 1` prerequisites. Do not infer SPLMM from the presence of an MXU SPL datapath alone.
- `MM_HLD` is 20 bits per `opentpu/isa.py`; the simulator computes the split HLD by extracting the 11-bit KiB field at `w7[30:20]` and shifting it by 10. Confirm all package constants and arithmetic widths at the implementation point.

## 5. Existing RTL test harness findings

- `tests/test_quant_rtl.py` covers MXU datapath multiply and replay, not sequencer malformed raw-word admission.
- `tests/test_rtl.py` already has a useful raw-instruction FSUM pattern: construct a raw `I.Instr`, run it with `rtlsim.run(..., error_ok=True)`, and assert `stats["error"] is True` and `stats["instructions"] == [0]`.
- That FSUM pattern establishes pre-dispatch rejection at the sequencer boundary, but does not alone prove that every external request signal or every memory write port remained inactive.
- `rtl/top/otpu_pkg.sv` footprint generation for OP_MM checks only basic nonzero dimensions before calculating ranges. This footprint logic is for hazard tracking and is not a substitute for a malformed-command admission guard.
- `rtl/seq/otpu_seq.sv` already has a synthesizable FSUM rejection pattern near the resolved command (`dcmd`) logic. The MM guard should use the same architectural stage discipline: validate the resolved command before it can enter the R→P→S→Q→C dispatch pipeline.
- `seq_ev_t` exposes dispatch/start events, but the current public simulation helper's basic instruction count is not a direct proof of no DRAM prefetch, no port-A scale request, no TMEM write and no ACT write. A dedicated guard harness must observe these signals or provide reliable cycle-level counters/assertions.

## 6. CI containment audit

- `.github/workflows/sunnyone-rtl-subsystems.yml` has a broad push path on `rtl/**`, `opentpu/**`, `sim/verilator/**`, and related tests. Its matrix includes MX multiply and replay RTL. Editing the sequencer or slice will trigger this broad workflow.
- `.github/workflows/sunnyone-fsum-guard.yml` separately triggers on `rtl/seq/otpu_seq.sv`, `rtl/top/otpu_slice.sv`, and `tests/test_rtl.py`. A sequencer patch will also trigger this guard.
- Both workflows define `workflow_dispatch`, but the connected GitHub integration does not expose a workflow-dispatch action. Do not confuse a YAML manual trigger with a capability to invoke it from this session.
- The next workflow design should be a focused MM guard suite with no push trigger on the protected feature branch; manual exact-SHA execution must be performed through an authorised GitHub UI/API actor. Do not weaken or disable existing CI protections.
- No test source or workflow was changed in this audit.

## 7. Required next implementation sequence

1. Finalise an explicit parameter contract for `otpu_seq`: MCOLS, ACT_ROWS, ACT_BLOCKS, FIFO_DEPTH, KT, SPLMM, and a resolved GALL invariant; define whether DRAM aperture is intentionally excluded from the first hardware guard or add a target-correct DRAM_BYTES path through all top variants.
2. Write the raw eight-word MM test matrix before RTL changes. Each invalid case must isolate one predicate. Include legal equality and one-past boundaries, and positive controls for WG=1, grouped WG>1, PAIR, SPL and KT where the target permits them.
3. Add cycle-level assertions for no MXU start, no port-B weight prefetch, no port-A scale request, no TMEM write and no ACT write from the rejected instruction. Assert that a following instruction cannot execute.
4. Add a dedicated MM guard workflow and have an authorised actor dispatch it at a recorded exact SHA before changing broad RTL-triggered paths.
5. Implement the minimal synthesizable R-stage guard with widened intermediates and a single error/halt path. Do not duplicate the MXU datapath checks as simulation-only assertions.
6. Run the focused guard suite first. Only then run the justified final regression set, respecting preserved successful groups and avoiding duplicate CI fan-out.

## 8. Explicit exclusions

- Do not add the withdrawn universal `FIFO_DEPTH >= ACT_BLOCKS` rule.
- Do not treat dynamic KT ACT-memory upper-half validation as a static instruction-bit predicate.
- Do not claim DRAM aperture validation from AW alone.
- Do not re-run historical RTL groups 3.1/3.2/4 solely for reassurance; do not restart cancelled run `45765362426`.
- No PPA retry, hardware order, spend, fabrication or silicon claim is authorised.
- Manufacturer handoff remains **NOT READY**.
