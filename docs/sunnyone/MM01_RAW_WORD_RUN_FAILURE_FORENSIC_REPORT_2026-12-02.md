# MM-01 raw-word run — failure-log forensic report

Date: 2026-12-02 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`

## Run identity and toolchain

- Workflow run: `46497527319`
- Job: `142126318318`
- Tested commit: `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`
- Result: **failure — 1 passed, 5 failed in 52.26 s**
- Artifact: `15414034710`
- URL: https://github.com/shamiursunny/openTPU/actions/runs/46497527319
- Exact-SHA validation, checkout, Python 3.12, Verilator 5.032 install, project dependencies and artifact upload succeeded.
- The pytest step compiled and executed the instrumented RTL. Failures were functional assertions, not compilation or setup errors.

## Per-case evidence

| Raw MM case | MXU start | release | A accepts | B accepts | TMEM lanes | ACT/LDA writes | grouped p_we beats |
|---|---:|---:|---:|---:|---:|---:|---:|
| zero N | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| PAIR + int8 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| RMAX, M > MCOLS, WG=1 | 1 | 1 | 1 | 1 | 10 | 0 | 0 |
| ASCALE, M > MCOLS, WG=1 | 1 | 1 | 0 | 1 | 5 | 0 | 0 |
| RSC + NVFP4 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |

The eight-word encoding test passed. Each of the five malformed cases failed the assertion that all monitored effects must be zero. All five reached MXU start and release; four generated accepted A/B memory requests and/or granted TMEM write lanes. ACT and LDA data/scale write counters were zero in these isolated runs.

## What this proves and does not prove

**Proves:** the current pre-guard RTL admits these five malformed raw instructions far enough to start/release the MXU. For four cases, the monitor also observed accepted memory traffic and TMEM write lanes. This is direct evidence that a sequencer error/retirement-only check would be insufficient and that the guard must reject before dispatch.

**Does not prove:** a post-guard pass; safety of grouped port-W; WG>1 behavior; back-pressure/deferred-request safety; ACT write safety for mixed workloads; legal command correctness; full MM matrix coverage; DRAM aperture enforcement; or any FPGA/silicon/physical qualification.

The observed grouped port-W return count is zero, but all cases use WG=1. This is not a meaningful test of the WG>1 port-W interface.

## Required next work

1. Keep production R-stage guard RTL unchanged until MM-01 through MM-04 gates are satisfied.
2. Complete raw eight-word malformed cases one fault at a time, with validated legal positive controls and a state-changing sentinel.
3. Verify the MM-02 monitor's reset/measurement window and WG>1 port-W request/return counts, preserving the separate `p_clk` domain.
4. Include back-pressure cases and verify no deferred request appears after release.
5. Resolve the manual-only workflow dispatch limitation through an actually supported authorised path. A workflow file existing is not a workflow run.
6. Only after authorised pre-guard baseline closure may the synthesizable guard be implemented and verified.

## Repository and CI safety

This report is documentation only. No RTL, test source or workflow source was changed. No tests were run by this documentation save. Do not repeat this failed run solely to reproduce its result. Avoid accidental broad CI fan-out; do not rerun historical RTL groups 3.1/3.2/4 or restart cancelled run `45765362426`. Protected `main` must remain untouched.

MM release status: **0/7 formally complete**. Manufacturer handoff: **NOT READY**.
