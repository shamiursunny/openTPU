# MM pre-dispatch guard — signal mapping addendum

Date: 2026-11-30 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Status: source inspection only; no RTL, tests or workflow implementation; no tests run.

## Purpose

This addendum records a second-pass check of the exact slice-level signal names and clock domains before writing the simulation-only side-effect monitor. It supplements, and does not replace, the 2026-11-29 observability audit.

## Exact source mapping verified

Source blob SHAs on the inspected feature branch:

- `rtl/top/otpu_slice.sv`: `92d0006245c8fd6878ead9e4f55cf676aee09b35`
- `rtl/mxu/otpu_mxu.sv`: `3dfdec588933cdc5823d1780bd8b251aba0098e7`
- `rtl/seq/otpu_seq.sv`: `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`
- `rtl/top/otpu_top.sv`: `bb41c9e69e2d15efddfc63b30c2d33cedca02499`

### Port A

- MXU request: `mxu_areq`.
- MXU grant: `mxu_agnt`, assigned from `a_rdy_i`.
- Candidate accepted event: `mxu_areq && mxu_agnt`.
- Slice's port-A output register captures the request on `a_rdy_i && mxu_areq`; this is the appropriate request-acceptance boundary, not a count of later DRAM response beats.

### Port B

- MXU request: `mxu_breq`.
- MXU grant: `mxu_bgnt`, assigned as `!dma_breq && b_rdy_i && !ic_req`.
- Candidate accepted event: `mxu_breq && mxu_bgnt`.
- Do not count `b_req_c) as an MXU event: it multiplexes DMA and MXU requests and can be overridden by loader or instruction-cache traffic.

### Grouped port W

- MXU request: `mxu_pwreq), connected to the MXU instance's `.w_req`.
- MXU grant: the MXU instance receives `WG > 1 && pw_rdy` on `.w_gnt`.
- The slice exports `pw_req = WG > 1 && mxu_pwreq`.
- Candidate accepted event at the slice boundary: `mxu_pwreq && pw_rdy && (WG > 1)`.
- Returned grouped beats arrive on `p_we[WG-1:0]` at `p_clk), not necessarily the main `clk). Count asserted channel beats in the `p_clk` domain; do not OR-reduce them into a main-clock event or count cycles as beats.
- Preserve the associated `p_slot`, `p_q`, and `p_cnt` only if needed to diagnose duplicate/missing returns; the minimum rejection proof is zero returned beats.

### TMEM writes

- `mxu_wen` is the MXU's write request.
- The slice's TMEM arbiter masks `w_en[W_MXU]` when the MXU is not granted (and applies replay freeze rules).
- Count actual MXU-granted write lanes at `w_en[W_MXU]), not raw `mxu_wen`. Count lanes/bits, not merely whether any lane is high.

### ACT RAM writes

The ACT RAM instance receives:

- Quantizer writes: `act_we` and `asc_we`.
- DMA/QONCE writes: `la_we` and `la_swe`.

These are real ACT RAM write enables, but they are not all semantically MXU-owned. For a cold-reset isolated malformed-MM test with no quantizer or DMA instruction preceding it, assert all four are zero in the measurement window. If a future test runs mixed instructions, separate attribution is mandatory and cannot be inferred from these enables alone.

### MXU dispatch/release

- MXU start: `ustart[U_MXU]`, connected to the MXU instance's `.start`.
- MXU release/go: `urel`, connected to `.go`.
- Count both in the main `clk` domain.

## Monitor design constraints

1. Keep the monitor under `ifndef SYNTHESIS`; add no synthesizable interface ports.
2. Count port-A and port-B accepted request handshakes in the main clock domain.
3. Count port-W accepted requests in the main clock domain and returned `p_we` beats in the `p_clk` domain. Do not assume the two clocks are interchangeable.
4. Count actual TMEM write lanes after grant masking.
5. In the isolated negative test, require all ACT write enables to remain zero. Document that this is an isolated-test invariant, not a general source-attribution mechanism.
6. Clear counters only after reset and instruction-image loading are complete and before the malformed MM is allowed to execute.
7. Print one structured per-slice record after the run. Parser keys and field order must be versioned and tested.
8. A zero counter is only meaningful if the test proves the monitor was enabled, the expected slice was sampled, and the test actually reached the malformed instruction.

## Status

This is a source-mapping refinement only. It does not complete MM-01, MM-02 or MM-03. No implementation, simulation, CI dispatch or regression was performed. Protected `main` must remain untouched; historical RTL groups 3.1, 3.2 and 4 must not be rerun merely for confirmation. Manufacturer handoff remains **NOT READY**.
