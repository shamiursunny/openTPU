# MM pre-dispatch guard — live integration census

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Audit baseline: `1b033959b081cdddf832307f2072e38b7228563f`
Status: source-only census; no RTL/test/workflow changes and no tests run.

## 1. Sequencer parameter gap

The current `otpu_seq` parameter list ends with `QONCE` and `FSUM`. It does not currently accept the MM geometry needed for static pre-dispatch checks:

- `MCOLS`
- `ACT_ROWS`
- `ACT_BLOCKS`
- `FIFO_DEPTH`
- target `KT`
- target SPLMM capability / WAITC prerequisite

The current `otpu_slice` already declares `MCOLS`, `ACT_BLOCKS`, `ACT_ROWS`, `FIFO_DEPTH`, `WG`, `KT`, `MXU_SPL`, and `SEQ_WC`. It passes `WG`, `WAITC(SEQ_WC)`, and `AW` to its sole `u_seq`, but does not pass the remaining MM geometry/capability inputs. This makes `otpu_slice` the common and narrow parameter handoff point.

Source blobs at audit baseline:
- `rtl/seq/otpu_seq.sv`: `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`
- `rtl/top/otpu_slice.sv`: `92d0006245c8fd6878ead9e4f55cf676aee09b35`

## 2. Supported integration paths found

The recursive Git tree contains the following production-facing slice paths:

| Integration | Slice instantiation | Geometry path | Aperture path |
|---|---|---|---|
| Behavioural simulation | `rtl/top/otpu_top.sv` | `MCOLS/ACT_ROWS/ACT_BLOCKS/FIFO_DEPTH` are passed to slice | Top has `DRAM_WORDS`; no exact byte aperture passed to slice/seq |
| FPGA board shell | `rtl/shell/otpu_board.sv` | Both S=1 and generated S>1 slice instances pass geometry and FIFO depth | Board has `DRAM_LOG2` and checks it against AW, but slice receives AW only |
| ASIC single-slice top | `rtl/asic/otpu_asic_top.sv` | Geometry and FIFO depth are passed to slice | Inspected interface does not expose a matching exact aperture parameter |
| ASIC chip wrapper | `rtl/asic/otpu_asic_chip_top.sv` | Passes geometry into `otpu_asic_top` | Does not add a common exact aperture contract |

The `otpu_slice` instantiations in `otpu_board` are at source lines 478 and 645 at this baseline; simulation top's is at line 382; ASIC top's is at line 92. Re-check line positions and blob hashes before editing.

## 3. Proposed phase-1 guard interface

Pass from `otpu_slice` to `otpu_seq`:
- `MCOLS`
- `ACT_ROWS`
- `ACT_BLOCKS`
- `FIFO_DEPTH`
- `KT`
- a derived `SPLMM_EN = (MXU_SPL != 0) && SEQ_WC && (WG > 1)`

Derive grouped mode from `WG > 1`; do not add GALL as a redundant independent parameter. The SPLMM expression is a capability gate, not a separate ISA mode. Preserve the exact production target restrictions already enforced in `opentpu/target.py`.

## 4. DRAM aperture decision

Do not silently equate any of the following:
- address width `AW`;
- simulation memory size `DRAM_WORDS * 4`;
- board `2**DRAM_LOG2`;
- ASIC physical memory map / externally decoded aperture.

A single exact aperture value cannot be safely inferred at the sequencer from AW alone. Phase-1 can implement widened AW wrap/overflow checks, but exact exclusive-end aperture checks remain deferred until a single byte-count contract is propagated through simulation, board and ASIC wrappers and aligned with the ASIC global address map. This limitation must remain explicit in the release notes.

## 5. Verification implications

- Raw-word tests can exercise the sequencer via the existing Verilator simulation top once `Config` / top-parameter plumbing supports the new geometry and capability parameters.
- The current Python `rtlsim.run(..., error_ok=True)` exposes error and per-slice instruction counts, but not a structured cycle-by-cycle MXU/DRAM/TMEM side-effect record.
- Therefore instruction count alone is not an adequate proof of the no-side-effect contract. Add explicit test-only event counters/trace points at the sequencer-to-MXU start/release boundary, MXU port-A and port-B request boundaries, TMEM writes, and ACT writes; make the invalid-MM result assert all relevant deltas are zero and the sentinel did not execute.
- Keep the monitor synthesizability-neutral (under `ifndef SYNTHESIS`) and ensure it observes accepted handshakes, not merely combinational requests that may be back-pressured.

## 6. Next ordered engineering work

1. Freeze the above phase-1 parameter list and the explicit aperture deferral with an independent review.
2. Add sequencer/slice/top-level parameter plumbing, including all three production integration paths and the simulation test top. Do not change predicate logic in this step.
3. Add a dedicated raw-word test module with a legal control, one-fault negative cases, and sentinel; add accepted-handshake side-effect monitors.
4. Add a manual-only exact-SHA workflow with pinned tools and always-uploaded logs/traces.
5. Obtain an authorised dispatch of the exact pre-guard baseline. Confirm expected baseline failures, and reject false positives.
6. Implement the synthesizable widened R-stage guard only after the baseline is trustworthy; run focused MM tests first.

## 7. Constraints

No writes to protected main. Do not rerun historical RTL groups 3.1/3.2/4 or cancelled run `45765362426`. No PPA retry, spend, board purchase, licence, fabrication or lab work without explicit approval. No manufacturer-readiness promotion from source inspection alone.


## 2026-11-29 testbench observability correction

See `MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`. The earlier monitor scope omitted the distinct grouped port-W path used by WG>1. The complete candidate monitor now includes MXU start/release, accepted port-A and port-B requests, accepted port-W requests and returned W beats, MXU TMEM write lanes after grant masking, and ACT data/scale writes. The common implementation point is simulation-only instrumentation inside `otpu_slice`, with structured counters printed on the existing dump event; `tb_top` currently emits only RESULT and per-slice instruction counts, and `rtlsim.py` does not parse these MM side-effect counters. This is a design refinement only: no RTL/test/workflow code changed and no tests ran.
