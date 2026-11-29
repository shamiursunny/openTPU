# SUNNYONE X — MM guard execution-gate refresh

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`

## Live state at start of this documentation update

- Feature branch HEAD: `da141ca46433ce0b684343d315b4c1a727e0c48e`.
- Protected/off-limits main: `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- GitHub compare: 1,272 commits ahead, 0 behind.
- Branch-scoped Actions poll: 0 in-progress runs and 0 queued runs.
- No workflow was dispatched. The connected GitHub action surface does not expose workflow dispatch.
- This addendum is documentation-only. It does not change RTL, tests or workflow implementation and does not claim any new test result.

## Reconciled MM guard contract

The parameter-freeze review and raw-word matrix remain controlling. Source-backed decisions:

1. For supported hardware targets, GALL is derived as `WG > 1`; do not add a redundant independent GALL parameter.
2. SPLMM admission is a target capability requiring `SEQ_WC && WG > 1`; verify the exact sequencer-side WAITC parameter name at implementation.
3. FIFO residency is conditional, not universal:
   - Natural replay when `M > MCOLS`: int8 requires `KB <= FIFO_DEPTH`; packed-4 requires `ceil(KB/2) <= FIFO_DEPTH`.
   - Grouped replay when `WG > 1`, grouped command and `M > 1`: `KB <= FIFO_DEPTH`.
   - Do not add `FIFO_DEPTH >= ACT_BLOCKS`.
4. Simulator/RTL parity gaps requiring pre-dispatch rejection include PAIR+W8 and WG=1 RMAX/ASCALE with `M > MCOLS`, in addition to the full raw-word matrix.
5. Dynamic KT validation of ACT-memory contents must remain separate from static instruction-bit predicates.

## Current implementation facts

- Current sequencer blob: `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`.
- Current slice blob: `92d0006245c8fd6878ead9e4f55cf676aee09b35`.
- Current sequencer has no synthesizable MM pre-dispatch guard and lacks the MM geometry/capability parameter declarations.
- Slice-level geometry and target capability sources exist, but exact propagation through every supported wrapper must be verified before changing the sequencer interface.
- Exact DRAM aperture is not uniformly represented at the sequencer/slice boundary. AW overflow is not equivalent to a configured DRAM_BYTES/DRAM_LOG2 exclusive-end check.

## Safe next sequence

1. Finish and freeze the all-variant parameter path, including exact WAITC/SPLMM derivation and the phase-1 DRAM aperture scope. If exact aperture is deferred, label that limitation explicitly; do not claim full ISA-simulator parity.
2. Implement the raw-word MM tests from `MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`.
3. Add cycle-level test-only monitors proving invalid commands cause no MXU start, DRAM port-A scale request, DRAM port-B prefetch, TMEM write or ACT write, and that the following sentinel instruction does not execute.
4. Add a dedicated `workflow_dispatch`-only, read-only, exact-SHA workflow with pinned toolchain and always-uploaded logs/traces. Do not add broad push triggers or weaken existing CI.
5. Obtain an authorised manual dispatch on the exact pre-guard baseline SHA. The expected negative baseline must be demonstrated without false positives.
6. Only after that baseline is trustworthy, implement the smallest synthesizable widened-arithmetic R-stage guard and run only the focused MM suite first.
7. Broader regression is a separate, explicitly scoped release gate. Preserve all historical passing evidence and exclusions.

The FSUM raw-word test pattern in `tests/test_rtl.py` is a useful structural reference, but its instruction-count check alone is not sufficient for the MM no-side-effect contract. Do not copy it as if it were a complete MM monitor.

## Constraints and release status

- No writes to main.
- No rerun of historical RTL groups 3.1, 3.2 or 4 solely for reassurance; do not restart cancelled run `45765362426`.
- No PPA retry, paid compute, hardware purchase, licence, fabrication, packaging or lab spend without explicit approval.
- Keep Track A full product separate from Track B demonstrator.
- Manufacturer handoff remains **NOT READY**. No RTL change, focused MM baseline, MM guard implementation, or new test pass is claimed by this update.
