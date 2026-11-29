# SUNNYONE X — 2026-11-29 continuation state refresh (23:32 Asia/Dhaka)

Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Feature HEAD at start of this continuation: `a4319eb34f29e427a8f648cf1004767922c35c0a`
Main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`
Live compare: 1,285 commits ahead, 0 behind.
Manufacturer handoff: **NOT READY**.

## Live repository and CI verification

- The GitHub branches endpoint resolved the active feature ref to `a4319eb34f29e427a8f648cf1004767922c35c0a` and main to `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- GitHub's branch listing reports `protected=false` for both main and the feature branch. This is a repository control gap. It does not relax the user's absolute instruction: do not write to main, merge to main, or modify main in any way.
- Branch-scoped Actions query: 939 historical runs; 0 queued and 0 in progress.
- Latest recorded branch run: `46132183828`, SUCCESS, exact tested source `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`, 47 tests passed. This is the workload trace/correlation harness result, not RTL or hardware performance qualification.
- The feature HEAD is later than that test source. The recorded intervening work is documentation-only. No new workflow was dispatched in this continuation.
- The connected GitHub tool surface has no workflow-dispatch operation. Do not claim that a manual-only MM workflow ran or that any test passed on the current documentation HEAD.

## Current source audit

The live feature branch still contains the audited source blobs:
- `rtl/seq/otpu_seq.sv`: `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`
- `rtl/top/otpu_slice.sv`: `92d0006245c8fd6878ead9e4f55cf676aee09b35`
- `opentpu/rtlsim.py`: `08795e7d6004ee44b560b50badb140f4c8408a19`
- `sim/verilator/tb_top.sv`: `2b0e1dbeac815a9fe9806a6173c555fa9884a0e3`
- `tests/test_rtl.py`: `d962667919d9245771d100cdd347a669d5923966`

The synthesizable MM pre-dispatch guard remains absent from `otpu_seq`. Its required geometry/capability parameter plumbing is absent. The current testbench exposes overall result and instruction counts, not structured MM accepted-side-effect counters. The separate grouped port-W path must be observed for WG>1.

## Reconciled contract to carry forward

- For supported production targets, GALL is derived from `WG > 1`; do not add a redundant independent GALL parameter.
- SPLMM admission requires `SEQ_WC && WG > 1`, with the implementation mapping to the exact sequencer WAITC parameter verified before coding.
- FIFO residency is command/mode-specific: natural replay applies only when `M > MCOLS`; grouped replay applies only to the documented grouped mode and `M > 1`. Do not add the withdrawn universal `FIFO_DEPTH >= ACT_BLOCKS` predicate.
- PAIR is not a separate target capability. PAIR legality depends on format, even `k0`, non-grouped mode and the `2*M <= MCOLS` bound.
- Simulator/RTL parity gaps explicitly requiring pre-dispatch rejection include PAIR+W8 and WG=1 RMAX/ASCALE with `M > MCOLS`.
- Exact DRAM byte-aperture validation remains out of scope for a phase-1 guard until one target-correct byte-aperture contract is propagated consistently through simulation, board and ASIC paths. AW-width overflow is not a substitute. Any phase-1 implementation must state this limitation and must not claim complete DRAM-aperture parity.

## MM execution gate — still open

The controlling design references are:
- `MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md`
- `MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`
- `MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`
- `MM_PRE_DISPATCH_GUARD_LIVE_INTEGRATION_CENSUS_2026-11-29.md`
- `MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`

Not yet implemented:
1. Raw eight-word MM pytest module and one-fault-at-a-time builders.
2. Simulation-only, cycle-level monitor and structured output/parser for MXU start/release, accepted port-A/port-B/port-W requests, returned port-W beats, MXU TMEM write lanes after grant masking, ACT data/scale writes, and sentinel non-execution.
3. Manual-only `workflow_dispatch` exact-SHA workflow with pinned toolchain, read-only permissions and always-uploaded logs/traces.
4. Authorised pre-guard baseline dispatch at an exact SHA.
5. Synthesizable widened-arithmetic R-stage guard and focused positive/negative verification.

Do not modify `otpu_seq.sv` or `otpu_slice.sv` with production guard logic before the test/monitor/workflow baseline gate is met. Do not weaken broad CI. The manual dispatch must be performed by an authorised GitHub actor; no dispatch operation is available in this session.

## Preserved verification and exclusions

- Preserve historical exact-SHA test evidence from `CONTINUATION_ADDENDUM_2026-11-29_FAST_TRACK_AUDIT.md` and earlier addenda.
- Latest workload harness: 47 passed at `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`.
- Preserve the documented W1/W2/W3 fixture, resource-event model, VPU/FSUM, software-core, board, Qwen, STREAM, RTL-tail and subsystem evidence with their exact skips/deselections and SHA scope.
- Do not rerun RTL groups 3.1, 3.2 or 4 solely for reassurance.
- Do not restart cancelled Actions run `45765362426`.
- No PPA retry, paid compute, hardware purchase, licence, fabrication, packaging or lab spend without explicit approval.
- Track A full AI-X product architecture remains separate from optional Track B demonstrator.
- Simulation results are not physical FPGA or silicon validation.

## Next sequence

1. Re-resolve feature HEAD and main before every source write.
2. Implement and independently review raw-word test builders and the simulation-only side-effect monitor/parser without changing synthesizable datapath behaviour.
3. Add the isolated manual exact-SHA workflow and review its trigger, permissions, pinned tools and artifact retention.
4. Obtain authorised dispatch of the pre-guard baseline; inspect the exact failing/passing cases and monitor behaviour.
5. Only then implement the minimal synthesizable R-stage guard and run the focused MM suite.
6. After focused evidence, plan a separate justified release regression; retain historical passing evidence without duplicate reassurance runs.
7. Continue lint/width/latch/UNOPTFLAT, formal/SVA, CDC/RDC, DFT, SRAM mapping, production interface, routed physical, power/thermal/reliability and manufacturer evidence gates.

No RTL, test or workflow implementation changed and no tests were run in this continuation. No new pass is claimed. Main was not modified. Zero spend. Manufacturer handoff remains **NOT READY**.
