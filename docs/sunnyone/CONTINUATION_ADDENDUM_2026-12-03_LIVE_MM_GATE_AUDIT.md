# SUNNYONE continuation addendum — live MM gate audit

Date: 2026-12-03 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`

## Live repository state

- Feature branch HEAD at audit: `c2e7197300936af843d3f9e6053f0467a317d894` (commit: `docs: audit MM grouped port-W monitor coverage`, 2026-12-02 14:29:29 UTC).
- Protected/off-limits main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- GitHub compare: 1,344 commits ahead / 0 behind. No main write or merge.
- Latest feature-branch commit is documentation-only. Current MM-01 test source and workflow blobs were re-fetched from the live branch.
- Repository clone attempt in this execution environment failed because `github.com` DNS could not be resolved. No local checkout is available; Python 3.13 and pytest exist, but Verilator is absent.
- Connected GitHub operations allow repository/file and workflow-run inspection, but do not expose a workflow-dispatch or cancel-run operation.

## Actions status

- Branch-scoped Actions totals: 962 runs.
- Explicit API filters returned 0 queued, 0 in progress, 0 waiting and 0 requested.
- Latest branch run: `46497527319`, workflow `SUNNYONE MM-01 raw-word guard tests`, event `push`, exact tested SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`, completed failure.
- Preserve the recorded result: 1 encoding test passed; 5 malformed-command tests failed because malformed commands were not rejected before dispatch and observable side effects occurred. This is pre-guard failure evidence, not guard verification.
- Do not rerun this failed run merely to reproduce it. Do not rerun historical RTL groups 3.1, 3.2 or 4 solely for reassurance; do not restart cancelled run `45765362426`.

## Current source and workflow review

- Current `.github/workflows/sunnyone-mm-01.yml` is manual-only with `workflow_dispatch`, required `ref` and exact `expected_sha` inputs, read-only contents permission, serial concurrency and a SHA assertion. The historical push-triggered run above came from an earlier workflow revision; it is not evidence that the current manual-only contract was dispatched.
- Current `tests/test_mm_guard_rtl.py` contains the eight-word encoding check and five malformed raw-MM cases. The helper requires both MMGUARD and MMGUARDW records, zero observed side effects, error=true and zero retired instructions.
- The 2026-12-02 grouped port-W audit remains controlling: current malformed cases are WG=1, so WG>1 request/grant and multi-lane return observations remain untested. Legal grouped int8/packed-4 controls, back-pressure/deferred-request checks, per-cycle attribution and a state-changing sentinel are still required.
- MM-02 monitor's grouped request predicate matches the slice grant wiring; MMGUARDW counts asserted per-channel return enables, not aggregate transactions. The active Verilator top uses p_clk=clk; do not generalise this to independent-clock board use.

## Gate status and next safe work

MM release remains **0/7 formally complete**:
- MM-01: OPEN; current matrix is incomplete.
- MM-02: OPEN; WG>1 grouped port-W coverage and measurement-window/attribution/self-test evidence remain open.
- MM-03: current manual-only exact-SHA workflow source is present; no authorised dispatch occurred.
- MM-04: BLOCKED pending an authorised exact-SHA pre-guard baseline.
- MM-05: BLOCKED until MM-01..MM-04 close.
- MM-06: BLOCKED pending MM-05 and focused execution.
- MM-07: BLOCKED pending MM-06 and justified scope.

Do not modify production guard RTL in `rtl/seq/otpu_seq.sv` or `rtl/top/otpu_slice.sv` before the required baseline gate. Do not create uncompiled source/test changes. The next implementation step requires a real checkout with Python/pytest and Verilator, followed by review of the raw-word matrix and monitor tests, then an authorised manual dispatch at an exact SHA. Preserve serial CI and inspect workflow fan-out before every source/workflow change.

No RTL, tests or workflow source changed in this audit. No tests were run and no workflow was dispatched. No new passing evidence is claimed. Zero spend; no PPA retry or hardware purchase. Manufacturer handoff remains **NOT READY**.
