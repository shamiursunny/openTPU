# MM pre-dispatch guard — testbench observability audit

Date: 2026-11-29 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Audit commit before this documentation update: `8db1607aa764166199133caadf8e2007c833d552`  
Protected `main`: `d84db55712aba0d40811d7762cb052f05d55b7e5`  
Status: source-only audit and test design refinement; no RTL/test/workflow implementation and no tests run.

## 1. What the current harness proves — and does not prove

The Verilator harness `sim/verilator/tb_top.sv` prints only the overall `RESULT cycles/halted/error` and per-slice `icount` summary at completion. `opentpu/rtlsim.py` parses those fields; with `trace=True` it preserves the complete output, but it does not expose structured MM dispatch or accepted-side-effect counters. Thus the existing error + instruction-count pattern used by the FSUM tests is a useful rejection check, but is not by itself the required MM no-side-effect proof.

The top-level slice generate label is `otpu_top.g_slice[s].u_slice`. The more maintainable instrumentation point is inside `otpu_slice` under `ifndef SYNTHESIS`, where the relevant signals already exist. That avoids a testbench dependency on deep generated hierarchy and adds no synthesizable ports or logic.

## 2. Signal-level monitor design

For an isolated negative test whose malformed MM is the first executable instruction after reset, add simulation-only counters inside `otpu_slice` and print one structured `MMGUARD` record when the existing `dump` input is asserted.

| Contract event | Candidate signal(s) | Counting rule |
|---|---|---|
| MXU start | `ustart[U_MXU]` | Count each asserted start edge |
| MXU release | `urel` | Count each asserted release edge |
| Port A scale request accepted | `mxu_areq && mxu_agnt` | Count handshake edges; source assigns `mxu_agnt = a_rdy_i` |
| Port B request accepted | `mxu_breq && mxu_bgnt` | Count handshake edges; `mxu_bgnt` includes DMA priority, `b_rdy_i`, and `!ic_req` |
| Grouped port-W request accepted | `mxu_pwreq && pw_rdy` | Count handshake edges; this is a separate path and must not be omitted for WG>1 |
| Grouped port-W returned beats | `p_we` | Count asserted channel beats, not merely cycles |
| MXU TMEM writes | `w_en[W_MXU]` | Count asserted lanes after the arbiter's grant masking; do not count raw `wq_en` requests |
| ACT data writes | `act_we`, `la_we` | Count asserted byte lanes |
| ACT scale writes | `asc_we`, `la_swe` | Count asserted write events |

Important refinement: the earlier integration census listed MXU port-A and port-B activity but did not explicitly include the separate grouped port-W request/return path. For WG>1, the monitor must include port W (`mxu_pwreq/pw_rdy` and returned `p_we` beats), otherwise it could miss grouped-weight prefetch activity. This is a correction to the monitor scope, not a claim that a guard or monitor exists today.

The port-A and port-B equations above are grounded in the current slice source. Before implementing the monitor, confirm the exact cycle semantics of `w_en` at the `otpu_tmem` input and `p_we` at the grouped return boundary, then count accepted lanes/beats rather than OR-reduced activity cycles. Do not conflate the sequencer-side `ustart_s` with an accepted external DRAM transaction.

## 3. Test isolation and assertions

- Use a cold-reset, single-slice, one-instruction malformed-MM program followed by a sentinel that has an unmistakable state effect (for example, a TMEM write).
- Ensure the instruction image is loaded and the core is released before the measurement window; reset/clear counters before the malformed MM can be fetched.
- Assert error/halted, zero retired instructions as applicable, zero MXU start/release, zero accepted A/B/W requests, zero W return beats, zero MXU TMEM writes, and zero ACT data/scale writes.
- Assert the sentinel's state effect is absent. Instruction count alone is not the sentinel proof.
- Keep a legal MM positive control that completes and changes the expected output; compare its state against the ISA simulator.
- Add back-pressure only after the unconstrained-ready case is trustworthy. The existing harness's AXI stall controls must be shown to affect the relevant accepted boundary; a generic stall setting is not proof of a specific request being held.

## 4. Ordered implementation gate

1. Implement the `ifndef SYNTHESIS` monitor in `otpu_slice`, including the WG>1 port-W path and structured dump output.
2. Extend `rtlsim.py` to parse the structured counters into `stats` without changing existing result semantics.
3. Add the raw-word MM builder and one-fault-at-a-time tests, negative sentinel test, and legal positive control.
4. Compile the focused Verilator test target and run only the new MM tests; preserve logs and exact source SHA.
5. Add and authorise a manual-only exact-SHA workflow, then run the agreed baseline before production guard logic is edited.
6. Implement the synthesizable guard only after the baseline and observability are proven; then run focused MM tests and the explicitly scoped regression.

## 5. Current status and constraints

No RTL, test, simulator, or workflow source was changed by this audit. No tests or workflows were executed. The branch was compared with protected `main`: 1,280 commits ahead and 0 behind. The current branch commit verified for this audit was `8db1607aa764166199133caadf8e2007c833d552`; `main` remains `d84db55712aba0d40811d7762cb052f05d55b7e5`.

No write to `main`; no duplicate historical RTL groups 3.1/3.2/4; do not restart cancelled run `45765362426`; no paid compute, PPA retry, board purchase, licence, fabrication or lab spend without explicit approval. Manufacturer handoff remains **NOT READY**.
