# MM pre-dispatch guard — raw-word verification matrix and CI contract

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Baseline contract: `MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md`
Status: frozen test design; partial initial test implementation exists, but the matrix is incomplete and must not be treated as fully implemented or verified.

## 1. Purpose and acceptance rule

This document converts the normative MM contract into an executable test plan. Every case must construct the complete eight-word instruction encoding, run it through the sequencer, and distinguish static admission failure from dynamic memory-content failure. No test may infer which predicate failed from a command containing several simultaneous errors.

An invalid command passes only if all of the following hold:
1. Sequencer reports ERROR and reaches the documented halted/error state.
2. The invalid MM never asserts MXU dispatch/start or stream-start/stream-release.
3. No port-B weight prefetch attributable to that MM occurs.
4. No port-A scale request attributable to that MM occurs.
5. No TMEM write or ACT RAM write attributable to that MM occurs.
6. A following sentinel instruction does not execute.
7. The result is stable when request-ready/back-pressure inputs are varied over the supported test pattern.

A legal command passes only if it is admitted, completes, and agrees bit-for-bit with the ISA simulator for the observed state. Legal tests must not be reduced to merely “no error”.

## 2. Testbench observability contract

The existing high-level `rtlsim.run` result (error and retired instruction count) is useful but insufficient to prove absence of all memory side effects. The focused harness must expose or count, per cycle:
- sequencer MM dispatch and MXU start/release;
- slice DRAM port-A and port-B request/valid/accept events, with request attribution;
- TMEM write enables and addresses;
- ACT RAM write enables and addresses;
- sequencer error/halted and instruction-retirement/sentinel state.

Prefer bindable internal signals or a small simulation-only monitor in the Verilator harness. Do not add synthesizable observability ports solely for this test. If attribution cannot be made unambiguously from public signals, document and implement a narrow test-only trace hook before claiming the no-side-effect property.

For back-pressure, hold each relevant ready signal low at the rejection boundary and then release it; confirm no deferred request appears. Also run an unconstrained-ready negative case. Reset and instruction loading must be completed before counters are cleared and the malformed instruction is presented.

## 3. Raw-word case matrix

Each row below is a separate one-fault-at-a-time case. Parameterised loops may instantiate several raw words from a row, but the test report must retain each parameter tuple and expected rejection reason.

### A. Universal dimensions and ACT geometry
- Reject N=0.
- Reject KB=0.
- Reject M=0.
- Reject PAIR-derived R=0 / invalid zero row geometry.
- Reject R>ACT_ROWS; accept R=ACT_ROWS.
- Accept ab+n_ab=ACT_BLOCKS; reject ab+n_ab=ACT_BLOCKS+1.
- Include widened-intermediate overflow/one-past checks for additions and products; no field-width truncation before comparison.

### B. Output columns, PAIR and flags
- With WG=1 and WG>1, independently reject M>MCOLS when RMAX is set.
- With WG=1 and WG>1, independently reject M>MCOLS when ASCALE is set.
- Accept legal PAIR packed-4 command with even k0 and 2*M=MCOLS.
- Reject PAIR with 2*M=MCOLS+2.
- Reject PAIR with odd k0.
- Reject PAIR with W8/int8.
- Reject PAIR in grouped mode.
- Do not invent a separate PAIR target capability: PAIR legality is determined by format, even k0, non-grouped mode and the `2*M <= MCOLS` bound.
- Reject RSC with NVFP4.
- Reject ASCALE when UNIT is absent; reject ASCALE when ACC is absent. Keep these as separate cases.

### C. Grouped weight mode and alignment
- Positive grouped int8 with Rg=WG and exact legal geometry.
- Positive grouped packed-4 with Rg=2*WG and exact legal geometry.
- Reject grouped int8 with Rg!=WG.
- Reject grouped packed-4 with Rg!=2*WG.
- Reject GALL target mode when an MM is not grouped.
- Reject grouped RMAX/ASCALE when GALL is disabled; positive control when GALL is explicitly enabled and M<=MCOLS.
- For grouped int8 and packed-4, separately reject sa%P!=0 and effective-rs%P!=0.
- For grouped SPL, separately reject HLD%P!=0.
- For supported production hardware targets, GALL is derived as `WG > 1` by both `opentpu/target.py` and `otpu_mxu.sv`; test WG=1 and WG>1 directly and do not add a redundant GALL parameter.

### D. SPL mode
- Positive SPL KB=2 and KB=3 on an SPLMM + SEQ_WC + WG>1 target with all other prerequisites met.
- Independently reject SPL when target SPLMM is disabled.
- Independently reject SPL when SEQ_WC is disabled or WG<=1.
- Reject KB outside {2,3}.
- Reject non-int8 format.
- Reject missing RSC.
- Reject nonzero k0.
- Reject KT, UNIT, PAIR, RMAX and ASCALE individually.
- Reject HLD=0.
- Verify SPL reads KB-1 ACT blocks, and its low-part wait-count footprint remains consistent with SEQ_WC/FOLLOW semantics.

### E. KT mode
- Positive grouped KT command at rs=(2*KB-1)*P.
- Reject rs one D-aligned step below the required minimum.
- Independently reject KT when target KT is disabled, grouping is absent, k0!=0, or WF=NVFP4.
- Keep the last ACT block upper-half-zero requirement in separate dynamic memory-content tests. It is not statically decidable from instruction words.

### F. FIFO residency
- Natural WG=1 replay with M>MCOLS: int8 at KB=FIFO_DEPTH legal; KB=FIFO_DEPTH+1 rejected.
- Natural WG=1 packed-4 replay with M>MCOLS: ceil(KB/2)=FIFO_DEPTH legal; one beyond rejected.
- Grouped WG>1/GALL replay with M>1: KB=FIFO_DEPTH legal; KB=FIFO_DEPTH+1 rejected.
- Include non-replay controls proving these residency bounds are not applied universally.
- Do not add `FIFO_DEPTH >= ACT_BLOCKS`.

### G. DRAM address range
- Test sa and effective-rs D-byte alignment independently.
- Test exclusive end exactly equal to configured DRAM_BYTES as legal.
- Test one byte beyond the configured aperture as illegal.
- Test widened arithmetic overflow separately.
- **Blocked pending interface decision:** exact DRAM_BYTES is not consistently propagated to the slice/sequencer across simulation, board and ASIC tops. Do not implement or claim exact aperture checks until a target-correct parameter is defined for every supported integration. AW overflow is a separate predicate, not a substitute for DRAM aperture validation.

## 4. Test naming and evidence

Use stable pytest IDs that include mode, parameter tuple and reason, for example:
- `mm_guard_rejects_zero_n`
- `mm_guard_pair_accepts_exact_column_boundary`
- `mm_guard_rejects_pair_int8`
- `mm_guard_grouped_alignment_rejects_rs`
- `mm_guard_spl_kb3_positive`
- `mm_guard_kt_minimum_stride_boundary`
- `mm_guard_natural_fifo_exact_capacity`
- `mm_guard_dram_exclusive_end_boundary`

The final report must include the test node IDs, exact source SHA, tool versions, pytest summary, archived raw log and a short waveform/trace excerpt for at least one negative case from each predicate family. Report passed, failed, skipped and deselected separately.

## 5. Isolated CI contract

Create a dedicated workflow, for example `.github/workflows/sunnyone-mm-pre-dispatch-guard.yml`, with:
- `workflow_dispatch` only; no push or pull_request trigger.
- Explicit branch/ref input defaulting to the active SUNNYONE feature branch; the authorised dispatcher must select the exact commit SHA/ref under review.
- Checkout of that exact SHA, and an early assertion that checked-out `git rev-parse HEAD` equals the requested SHA.
- Pinned Python, Verilator and dependencies; no floating “latest” toolchain.
- Only the new MM guard test module and required focused support tests.
- Always-uploaded test log and any generated trace/waveform artifact.
- No PPA, synthesis, broad subsystem matrix or unrelated suites.
- Read-only repository permissions.

A YAML manual trigger is not proof of execution. The connected GitHub tool surface in this session does not expose workflow dispatch. An authorised GitHub actor must manually dispatch the workflow at the recorded exact SHA and preserve its run URL, job IDs and artifacts. Do not disable or weaken the broad existing workflows to avoid their triggers.

## 6. Implementation gate

Do not edit `rtl/seq/otpu_seq.sv` or `rtl/top/otpu_slice.sv` until:
1. Target parameter contract (including GALL/SPLMM and DRAM aperture scope) is reviewed and frozen.
2. Raw-word test source and side-effect monitor are committed on the feature branch.
3. The manual-only workflow exists and is independently reviewed.
4. The focused workflow has been dispatched by an authorised actor on an exact SHA and the pre-guard tests demonstrate the expected failing baseline without false positives.

Then implement the synthesizable widened-arithmetic R-stage guard and rerun only the focused MM suite first. Broader final regression is a separate release gate and must be explicitly scoped.

## 7. Exclusions

- No writes to protected project main.
- No rerun of historical RTL groups 3.1, 3.2 or 4 merely for reassurance; do not restart cancelled run 45765362426.
- No PPA retry, hardware purchase, licence spend, fabrication, packaging or lab work without explicit authorisation.
- No claim of FPGA fit, physical timing, power, thermal, yield, silicon or production readiness from this test matrix.
- Manufacturer handoff remains NOT READY until all readiness-matrix gates are closed.


## Implementation status correction — 2026-12-01

A partial test module now exists at `tests/test_mm_guard_rtl.py`: it contains one raw encoding test and five malformed-command RTL cases. The initial cases have historical pre-guard execution evidence recorded in the MM-01/MM-02 implementation addenda. This is not the full matrix specified above.

Still absent from the implemented test module are legal positive controls, meaningful state-changing sentinel verification, systematic one-fault boundary coverage across the listed families, back-pressure variation, and WG>1 grouped port-W validation. The exact-DRAM-aperture cases remain blocked on the target-correct parameter/interface decision described in section 3G.

The dedicated MM-01 workflow was subsequently restored to manual-only `workflow_dispatch`; see `docs/sunnyone/CONTINUATION_ADDENDUM_2026-12-01_MM01_WORKFLOW_MANUAL_ONLY.md`. Source-level workflow correction does not constitute a dispatched run or MM-04 closure.
