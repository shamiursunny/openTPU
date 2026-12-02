# MM-02 monitor reset and measurement-window audit

Date: 2026-12-02 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Audited source HEAD: `6f71f72c2fb870ea384b65d8b97809b580c19448`  
Protected main: `d84db55712aba0d40811d7762cb052f05d55b7e5`

## Scope

Read-only source review of:
- `rtl/top/otpu_slice.sv` simulation-only `+mmguard` monitor;
- `opentpu/rtlsim.py` MMGUARD/MMGUARDW record parser;
- `tests/test_mm_guard_rtl.py` assertions;
- normative contract and frozen raw-word test matrix.

No source, test, or workflow implementation was changed by this audit. No tests or workflows were run.

## Blocking defect: monitor counters clear on the error they must measure

In `rtl/top/otpu_slice.sv`, the slice defines:

```systemverilog
assign srst = rst || c_rst || to_err;
```

The core-clock monitor resets every MMGUARD counter whenever `srst` is high. The port-W return counter in the separate `p_clk` process is also reset whenever `srst` is high.

This couples the observation window to the DUT's internal error-reset path. A correctly functioning pre-dispatch guard is expected to report an error for malformed input; when `to_err` asserts, `srst` can clear the counters that are supposed to prove no side effects occurred before rejection. Therefore a later zero counter record cannot, without additional proof about dump timing and reset duration, establish zero pre-error activity. Depending on the exact dump edge, the report may show pre-reset values once and zeros on later edges; this is not a robust measurement contract.

**Acceptance impact:** MM-02 is not qualified for post-guard zero-side-effect acceptance. The current monitor must not be treated as a reliable no-side-effect oracle until its measurement lifetime is decoupled from `to_err`/internal reset.

## Required monitor correction design

Before implementation, agree and document the exact window:

1. Clear counters on an explicit measurement-start event after external reset and instruction loading are complete.
2. Keep counters alive through `to_err`, `c_rst`, and the DUT's halted/error state.
3. Freeze counters on an explicit measurement-stop event, or take a stable snapshot before any reset can clear them.
4. Keep the port-W return counter in `p_clk`; do not sample multi-bit counter state unsafely across clock domains. Use a stable handshake/snapshot protocol or report the domains independently with a coordinated stop condition.
5. Make the dump record indicate the measurement generation/window and whether it is a final frozen snapshot.
6. Add a monitor self-test that deliberately causes a counted event, then raises the DUT error/reset path and proves the recorded event count is retained.
7. Verify dump pulse synchronisation/hold semantics between `clk` and `p_clk`; a raw shared `dump` level must not be assumed synchronous without checking its source and timing.
8. Keep the monitor under `ifndef SYNTHESIS`; do not add synthesizable ports or change production guard behavior as part of the monitor fix.

## Other verified coverage observations

- The parser independently extracts `MMGUARD` and `MMGUARDW` records, which is appropriate for keeping the core and `p_clk` observations distinct.
- The current test requires one record of each type per configured slice, then asserts zero across the available fields. This is useful structural checking but does not repair the reset-lifetime defect.
- The current five malformed cases all use `WG=1`. The `WG>1` grouped port-W request and returned-beat path remains untested.
- The monitor's `w_accepts` counter is conditional on `WG > 1`; the return counter sums `p_we[WG-1:0]` lanes in `p_clk`. A WG>1 test is still required to prove both directions and their timing.
- The frozen normative acceptance contract requires no MXU dispatch/start, no port-B weight prefetch, no port-A scale request, no TMEM write, no ACT write, and no following sentinel execution. It does not separately specify a generic DMA start counter. The relevant current monitor gap is its reset lifetime and unverified WG>1 path, not an assumed missing DMA counter.
- The current test's zero instruction count is not a substitute for a state-changing sentinel that proves the following instruction did not execute.

## Current decision

- MM-01 remains OPEN: one encoding test and five malformed cases are only a partial matrix; legal positive controls, full one-fault coverage, state-changing sentinel and back-pressure cases remain outstanding.
- MM-02 remains OPEN and is **not qualified** for post-guard zero-side-effect acceptance because counters clear on `srst`, which includes `to_err`; WG>1 port-W validation also remains open.
- MM-03: manual-only workflow source exists, but no supported dispatch action is exposed by the connected GitHub tool inventory.
- MM-04: not formally authorised/closed.
- MM-05 through MM-07 remain blocked by the preceding gates.
- MM sequence: **0/7 formally complete**.
- Manufacturer handoff: **NOT READY**.

## Repository and CI safety

The live branch was verified at `6f71f72c2fb870ea384b65d8b97809b580c19448`; protected main remained `d84db55712aba0d40811d7762cb052f05d55b7e5`; comparison was 1,341 ahead / 0 behind. This report is documentation only. No test was run and no workflow was dispatched. Do not rerun historical RTL groups 3.1/3.2/4 solely for reassurance and do not restart cancelled run `45765362426`. Do not modify production MM guard RTL until MM-01 through MM-04 are satisfied.


## Correction — 2026-12-02 sequencer error versus slice reset

A subsequent cross-file audit of `rtl/seq/otpu_seq.sv`, `rtl/top/otpu_top.sv` and `sim/verilator/tb_top.sv` narrows the earlier finding and supersedes its acceptance conclusion:

- `otpu_slice.sv` does define `srst = rst || c_rst || to_err`, and the monitor counters clear while `srst` is asserted.
- However, the sequencer's ordinary instruction/decode error is `sq_err`, exposed as `error = sq_err || to_err`; it is not itself included in `srst`. The sequencer's invalid-instruction path sets its own `error` and `halted` state. The source comment identifies `to_err` as the WAITW-timeout path. There is therefore no source evidence that an ordinary malformed-MM guard rejection necessarily asserts `to_err` or clears these counters.
- In the active Verilator test integration, `otpu_top` connects slice `p_clk` directly to `clk`; `tb_top.sv` drives `dump` from that same simulation clock. Thus the current MM-01 Verilator monitor does not have the previously implied independent-clock CDC problem. `clk_f` is a separate optional pumped clock and is not the port-W monitor clock in this top.
- The board integration accepts a separate `p_clk` and ties the slice `dump` input low in the inspected board instances. Any future board-level use of `+mmguard` would need explicit clock/dump-domain treatment, but that is not evidence of a defect in the current Verilator test path.

**Revised conclusion:** counter clearing on external reset, chain reset or WAITW timeout is a conditional observability limitation, but it is **not a confirmed blocker** for the present malformed-MM pre-dispatch test path. The previous report's statement that a guard rejection is expected to assert `to_err`, and its resulting claim that post-guard zero-side-effect acceptance is invalidated, were too strong and are withdrawn. Keep the existing counter-reset behaviour unchanged pending a test-path-specific requirement. MM-02 remains OPEN for its independently verified gaps: WG>1 grouped port-W request/return coverage, request attribution/measurement-window qualification, and monitor self-test/coverage. No monitor redesign should be made solely on the disproven assumption that sequencer `sq_err` resets the slice.
