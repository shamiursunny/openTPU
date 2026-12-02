# MM-02 grouped port-W handshake and dump-path audit

Date: 2026-12-02 (Asia/Dhaka)  
Audited feature-branch source: `8489c371ff09aa8e79f3d6a22138fe88f083ae30`

## Confirmed wiring

In `rtl/top/otpu_slice.sv`:
- The MXU's grouped port-W request is `mxu_pwreq`.
- Its grant input is connected as `.w_gnt(WG > 1 && pw_rdy)`.
- The simulation monitor increments `mmg_w_accepts` on `WG > 1 && mxu_pwreq && pw_rdy`. This matches the request/grant handshake predicate for this adapter connection; it is not merely counting request assertions.
- The port-W return observation is `p_we[WG-1:0]`, counted using `$countones` in the `p_clk` process. It counts asserted return-channel write enables, not a single aggregate transaction count.
- The monitor reports core-clock request/grant observations in `MMGUARD` and port-W return-channel counts in `MMGUARDW`.

In the active Verilator integration:
- `rtl/top/otpu_top.sv` connects `.p_clk(clk)` to each slice.
- `sim/verilator/tb_top.sv` generates `clk` and drives the `dump` pulse in the same clock domain.
- Therefore the current Verilator MM test path uses a common clock for the two monitor processes and dump. `clk_f` is a separate optional pumped clock and is not the slice's port-W monitor clock in this integration.
- The board integration has a separate `p_clk` input, but the inspected board slice instances tie `dump` low. Do not generalise the Verilator clock conclusion to a future board-level monitor setup.

## Verified remaining coverage gap

The current `tests/test_mm_guard_rtl.py` constructs `Config(S=1, MCOLS=4, ACT_ROWS=8, ACT_BLOCKS=8)` and all five malformed-command cases use the default `grp=1`, hence WG=1 configuration. Consequently:
- `WG > 1 && mxu_pwreq && pw_rdy` is never exercised.
- The `p_we[WG-1:0]` grouped return-channel observation is not validated with multiple active lanes.
- No grouped positive control exists to prove that a legal grouped MM can use the same path.
- Existing tests assert aggregate counters after simulation; they do not yet provide per-cycle request attribution, ready/back-pressure variation, or a state-changing sentinel.

The frozen matrix already requires WG=1 and WG>1 RMAX/ASCALE negatives, grouped int8 and packed-4 positives, and back-pressure/deferred-request checks. No new ISA requirement is inferred here.

## Recommended focused validation when a safe execution path exists

1. Use a supported target configuration with WG>1 and the target-derived GALL invariant; do not invent a redundant GALL parameter.
2. Add one legal grouped int8 positive control and one legal grouped packed-4 positive control, each with exact group geometry.
3. Add one malformed grouped command with an isolated predicate failure; hold the relevant W-ready input low across the rejection boundary, then release it and prove no deferred request or return lane appears.
4. Preserve separate request/grant handshake counts and per-channel return-lane counts; include exact cycle or trace evidence if the harness can expose it without synthesizable ports.
5. Keep the Verilator monitor's shared-clock assumption explicit. If reusing it in a board simulation with independent `p_clk`, design and verify a CDC-safe snapshot and dump handshake first.
6. Keep the existing reset behaviour pending evidence that the specific sequencer error path resets the monitor. Ordinary `sq_err` is distinct from `srst` and does not by itself demonstrate that failure mode.

## Decision

This was a read-only audit. No RTL, test, workflow, or configuration source changed; no tests or workflows were run. MM-02 remains OPEN due to unvalidated WG>1 grouped port-W coverage and insufficient attribution/back-pressure/sentinel coverage. MM-01 remains OPEN; MM-03 is source-present but undispatched; MM-04 is not formally closed; MM-05..07 remain blocked. MM sequence remains **0/7 formally complete**; manufacturer handoff remains **NOT READY**.
