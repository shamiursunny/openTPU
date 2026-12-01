# SUNNYONE X continuation addendum — MM-01 workflow made manual-only

Date: 2026-12-01 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Protected main: `d84db55712aba0d40811d7762cb052f05d55b7e5`

## Change completed

Updated `.github/workflows/sunnyone-mm-01.yml` so its only trigger is `workflow_dispatch`. Removed the ordinary feature-branch `push` trigger, resolving the previously documented policy deviation in favour of the frozen MM test-matrix contract.

The manual workflow now requires:
- `ref`: branch or commit to check out, defaulting to the active SUNNYONE feature branch.
- `expected_sha`: a required, full 40-character lowercase commit SHA.
- An early SHA-format check and a post-checkout `git rev-parse HEAD` equality assertion.
- Read-only `contents` permission.
- Pinned Python 3.12 and Verilator package version 5.032-1.
- Only `tests/test_mm_guard_rtl.py`, with logs and tool-version evidence uploaded even on failure.

The workflow does not start automatically on ordinary pushes. This prevents MM test-file changes from implicitly launching the MM workflow. No existing broad workflow was disabled or weakened.

## Exact repository evidence

- Workflow change commit: `ace0ba602dbb68f2c549a8edda86c85cb0b0b92d`.
- Workflow file blob after change: `a0ace4f5524438230c1aa266a2f52830cec36c84`.
- Live comparison immediately after the workflow commit: 1,335 commits ahead of protected main, 0 behind.
- Protected main SHA remains `d84db55712aba0d40811d7762cb052f05d55b7e5`.

## Validation boundary

The workflow file was fetched back from the feature branch and its content confirmed. This was a source-level verification only. No GitHub Actions run was dispatched. The connected GitHub action surface in this session does not expose workflow dispatch or cancellation.

Do not claim a workflow pass, MM-04 baseline, or guard correctness from this change. An authorised GitHub actor must dispatch the workflow with:
- `ref` set to the exact commit under test (or a branch that resolves to it), and
- `expected_sha` set to the exact same 40-character SHA.

The current branch head at this addendum creation is the workflow-change commit above. If this addendum/checkpoint save creates later commits, those later documentation commits do not alter the MM RTL/test sources; dispatch against the recorded exact source SHA only when that is the intended test target.

## Remaining engineering work

1. MM-01: expand raw-word matrix, legal positive controls, meaningful state-changing sentinel, and one-fault-at-a-time cases. Current test file is still incomplete.
2. MM-02: validate WG>1 grouped port-W requests and return beats; validate reset/measurement-window behaviour and back-pressure. WG=1 monitor/parser evidence exists from run `46497527319`.
3. MM-03: manual-only exact-SHA workflow trigger policy is now implemented at source level; independent workflow review and authorised dispatch remain outstanding.
4. MM-04: authorised pre-guard baseline run remains blocked on an authorised dispatch and complete evidence review.
5. MM-05 through MM-07: do not implement production guard RTL or start broad regression until prior gates are satisfied.

No production RTL was changed. No test was run in this continuation. Historical successful RTL groups 3.1, 3.2 and 4 were not rerun; cancelled run `45765362426` was not restarted. No PPA retry, purchase, licence spend, fabrication, packaging or lab spend occurred.

Manufacturer handoff remains **NOT READY**.
