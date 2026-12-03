# MM-02 reset-window audit correction — sequencer error versus slice reset

Date: 2026-12-03 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Audited branch HEAD: `010e7c44c98a654a20727849bf041adca2ab717d`  
Protected main: `d84db55712aba0d40811d7762cb052f05d55b7e5`

## Why this correction is necessary

The 2026-12-02 report `MM02_MONITOR_RESET_WINDOW_AUDIT_2026-12-02.md` correctly identifies that the monitor counters reset on `srst`, but its conclusion that the expected MM R-stage rejection itself asserts the reset path is not supported by the RTL wiring. It conflated the externally visible `error` output with the internal `srst` reset expression.

## Exact RTL distinction

In `rtl/top/otpu_slice.sv`:

```systemverilog
assign srst = rst || c_rst || to_err;
assign error = sq_err || to_err;
```

The sequencer's R-stage invalid-command branch in `rtl/seq/otpu_seq.sv` does:

```systemverilog
if (dunit < 0 || fsum_bad) begin
  error <= 1'b1;
  halted <= 1'b1;
end
```

At the slice integration, that sequencer error is the `sq_err` component of the output error; it is not an input to `srst`. The separate `to_err` path is driven by the DMA timeout/error handling in the slice's HALT/CHAIN logic. Therefore a future MM R-stage guard using the same sequencer error/halt mechanism does **not**, by that mechanism alone, assert `srst` and does not clear the monitor counters.

## Consequence for the current isolated MM test

The current MM test executes one raw MM followed by HALT, with an initial external reset and no preceding WAITW/DMA-timeout operation. In this specific test shape:
- external `rst` clears the monitor during initial reset;
- the monitor counts after `rst` is released;
- an R-stage `sq_err` does not itself clear counters;
- the testbench waits for halt, allows the memory path to drain, then pulses `dump`;
- the Verilator top connects slice `p_clk` to the same `clk` and emits the MMGUARDW record after the run.

Thus the prior statement that a correct MM pre-dispatch rejection necessarily erases the measured counters is **retracted** for the current isolated test architecture.

## What remains valid / what remains open

The following observations from the 2026-12-02 audit remain valid:
- monitor reset on `srst` also resets on `c_rst` and `to_err`; future tests that include those events must define whether they are inside or outside the measurement window;
- the monitor is aggregate, not per-instruction attribution for mixed workloads;
- WG>1 grouped port-W request/grant and return-lane paths have not been validated by the current WG=1 cases;
- the test still lacks legal positive controls, complete one-fault raw-word coverage, a state-changing sentinel, and back-pressure/deferred-request cases;
- the board integration's independent `p_clk` must not inherit the Verilator shared-clock assumption without a CDC-safe snapshot/dump design.

The appropriate MM-02 acceptance action is **not** to change the monitor reset logic automatically. First add a monitor self-test or focused test demonstrating counter retention across an actual sequencer `sq_err` event, and separately test the `to_err`/CHAIN reset cases only if they are in scope. Avoid a monitor change that would silently broaden its measurement window or alter existing trace semantics without a test.

## Updated gate interpretation

- MM-02 reset-lifetime issue: **not a demonstrated blocker for the isolated MM R-stage rejection test**; broader reset-window semantics remain scoped/open.
- MM-02 grouped port-W WG>1, attribution, back-pressure and sentinel coverage: still OPEN.
- MM-01 full matrix: OPEN.
- MM-03 manual-only workflow source: present; authorised dispatch capability unavailable in this connected session.
- MM-04 authorised exact-SHA baseline: OPEN.
- MM-05..07: blocked pending prior gates.
- Formal MM release completion remains **0/7**. Manufacturer handoff remains **NOT READY**.

## Safety and scope

This is a documentation correction based on live source inspection. No RTL, test, or workflow source changed; no test was run; no workflow was dispatched. Protected main was not modified. Do not rerun historical RTL groups 3.1/3.2/4 solely for reassurance, and do not restart cancelled run `45765362426`.
