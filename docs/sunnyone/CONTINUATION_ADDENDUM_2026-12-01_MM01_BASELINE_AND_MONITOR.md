# SUNNYONE X continuation addendum — MM-01 baseline and MM-02 monitor validation

Date: 2026-12-01 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Scope: live continuation audit and MM pre-dispatch guard execution evidence

## 1. Live repository state

- Feature branch HEAD at audit: `42865732ebd8107057f44dd929376ac8b1b526b0`.
- Protected/off-limits `main`: `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- Compare: 1,331 commits ahead / 0 behind.
- GitHub branch metadata reports the feature branch as unprotected; this does not relax the absolute no-write-to-main rule.
- All workflow runs observed in the branch-scoped recent Actions poll were terminal; no queued or in-progress run was present in the returned first page.
- No production guard RTL was changed in this continuation.

## 2. MM-01 exact-SHA baseline — run 46497527319

Workflow: `SUNNYONE MM-01 raw-word guard tests`  
Tested SHA: `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`  
Result: **1 passed, 5 failed in 52.26 seconds**  
Toolchain: Python 3.12; Verilator 5.032  
Run: https://github.com/shamiursunny/openTPU/actions/runs/46497527319  
Artifact ID: `15414034710`

The exact-SHA assertion, tool installation and dependency installation succeeded. Verilator compiled the instrumented RTL and ran the six tests. The eight-word encoding test passed. The five malformed-MM cases failed the required zero-side-effect assertion:

| Case | Start | Release | A accepts | B accepts | TMEM write lanes |
|---|---:|---:|---:|---:|---:|
| zero N | 1 | 1 | 0 | 0 | 0 |
| PAIR + int8 | 1 | 1 | 0 | 1 | 1 |
| RMAX, WG=1, M>MCOLS | 1 | 1 | 1 | 1 | 10 |
| ASCALE, WG=1, M>MCOLS | 1 | 1 | 0 | 1 | 5 |
| RSC + NVFP4 | 1 | 1 | 1 | 1 | 1 |

ACT data/scale and LDA data/scale write counters were zero in these cases. Grouped port-W request/return counters were also zero, but this was a WG=1 test configuration and does not exercise the WG>1 path.

Interpretation: the pre-guard RTL allows all five malformed cases to reach MXU start/release; four cause accepted memory traffic and/or granted TMEM writes. This is a concrete pre-guard reject-before-dispatch/no-side-effect failure baseline. It is not a guard pass, and the run is not an authorised MM-04 closure because the workflow's frozen manual-only dispatch requirement was not met.

## 3. MM-02 monitor/parser status

The simulation-only monitor and Python parser are present on the feature branch:

- `rtl/top/otpu_slice.sv`: blob `18db2b564199c8ef466769ccdf705bf7e73f3b1c`.
- `opentpu/rtlsim.py`: blob `bc224b116b72f3884fd483d2000b9cd70968dabd`.
- `tests/test_mm_guard_rtl.py`: raw eight-word tests; current test file is on the feature branch.
- The monitor is under `ifndef SYNTHESIS`, enabled by `+mmguard`, and adds no synthesizable ports or datapath logic.
- `MMGUARD` counts MXU start/release, accepted A/B/W requests, MXU-granted TMEM lanes, ACT data/scale writes and LDA data/scale writes.
- `MMGUARDW` counts returned grouped port-W beats in the separate `p_clk` domain.
- The Python parser emits `stats["mm_guard"]` and `stats["mm_guard_w"]`.

Run 46497527319 compiled the monitor, emitted both record types, and passed the per-slice record-cardinality checks in the WG=1 test configuration. This validates the basic WG=1 instrumentation/parser path. It does not validate grouped port-W request/return behaviour for WG>1, p_clk/core-clock dump synchronisation under a real grouped transfer, back-pressure behaviour, or all reset/measurement-window cases.

The monitor uses aggregate counters. Attribution is acceptable for the current isolated one-MM test shape, but a future mixed-command test must not infer per-instruction attribution from these aggregate counters alone.

## 4. Accidental broad workflow fan-out

The MM-02 source commits touched `rtl/top/otpu_slice.sv` and `opentpu/rtlsim.py`, matching existing broad workflow path filters. The following observed fan-out is now terminal; do not rerun it for reassurance:

- SHA `99f09474f946946620b35add585a3e6b08061bb8`: runs `46497459473`, `46497459502`, `46497459556`, `46497459572`, `46497459641`, `46497459674`; outcomes included SUCCESS, CANCELLED and SKIPPED.
- SHA `e6d4ce4426d330417163d478f11c18a5a17591da`: runs `46497494350`, `46497494351`, `46497494388`, `46497494424`, `46497494442`, `46497494512`; outcomes included SUCCESS, CANCELLED and SKIPPED.

No claim is made that the assistant cancelled these runs. The available GitHub tool surface exposes no cancel-run or workflow-dispatch action. Preserve the individual run records and do not repeat historical RTL groups 3.1/3.2/4 solely to reconfirm them.

## 5. Trigger-policy deviation

The normative test-matrix document requires a manual-only `workflow_dispatch` workflow. The current `.github/workflows/sunnyone-mm-01.yml` has both `workflow_dispatch` and a narrowly path-scoped push trigger on the feature branch. This deviation allowed the focused workflow to execute without a dispatch operation, but it is not compliant with the manual-only contract. The connected GitHub integration has no workflow-dispatch action.

Do not describe run 46497527319 as an authorised manual baseline. Resolve the trigger-policy conflict before MM-04 can be closed. Do not change the workflow merely to claim compliance unless the required authorised execution path is available.

## 6. Remaining MM release gates

The MM sequence remains **0/7 formally complete**; implementation activity and useful baseline evidence do not close a release gate.

1. **MM-01:** expand and review the full one-fault-at-a-time raw-word matrix; add legal positive controls, boundary cases and a meaningful following-state sentinel.
2. **MM-02:** complete WG>1 grouped port-W request/return validation, p_clk/core-clock timing review, reset/window checks and back-pressure observation.
3. **MM-03:** reconcile manual-only exact-SHA workflow policy with available authorised dispatch capability.
4. **MM-04:** obtain an authorised exact-SHA pre-guard baseline under the approved trigger policy.
5. **MM-05:** only after MM-01..MM-04, implement the smallest synthesizable widened-arithmetic R-stage guard with source-verified parameter propagation.
6. **MM-06:** focused negative and positive MM verification at exact SHA.
7. **MM-07:** only justified broader regression, after workflow path fan-out and exclusions are reviewed.

Do not modify production `rtl/seq/otpu_seq.sv` or guard-related synthesizable logic in `rtl/top/otpu_slice.sv` before the prerequisite gates are satisfied. Exact configured DRAM aperture validation remains deferred until a correct DRAM_BYTES/DRAM_LOG2 contract is propagated across supported integrations; AW overflow is not a substitute.

## 7. Preserved project constraints

- Never modify or merge into `main`.
- Do not restart cancelled run `45765362426`.
- Do not rerun historical RTL groups 3.1, 3.2 or 4 solely for reassurance.
- No PPA retry, paid compute, hardware purchase, IP licence, fabrication, packaging or lab spend without explicit user approval.
- Track A full AI-X product remains distinct from Track B demonstrator.
- Manufacturer handoff remains **NOT READY**. No formal/CDC closure, routed physical signoff, production-interface completion, FPGA fit, silicon performance, measured power/thermal, yield, reliability or manufacturer qualification is implied.
