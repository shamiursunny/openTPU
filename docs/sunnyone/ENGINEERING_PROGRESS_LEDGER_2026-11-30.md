# SUNNYONE X — engineering progress ledger

Last reconciled: 2026-11-30
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Feature HEAD at the start of this continuation: `597c24c40a19de4809881b53fc54dfdc95852f09` (documentation-only platform/checkpoint updates follow)
Protected/off-limits main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`
Live comparison: 1,295 ahead / 0 behind.
Manufacturer handoff: **NOT READY**.

## Purpose and anti-loop rule

This ledger is the single progress register for the current MM pre-dispatch guard release sequence. Each task has a stable ID, a completion condition and an evidence requirement. A task is not complete because a document describes it. Once a task is verified complete, do not repeat it unless a relevant source change invalidates its evidence. Do not rerun historical excluded test groups for reassurance.

## Measured progress

- MM release sequence: **0 of 7 tasks completed (0%)**. This percentage applies only to the seven ordered MM release tasks below, not the whole chip project.
- Overall AI-X project completion: **not assigned a percentage**. There is not yet a frozen, weighted, evidence-backed denominator covering architecture, software, RTL, FPGA, physical design, silicon and manufacturer gates. A single percentage would be misleading.
- No tests were run during this reconciliation.
- No RTL, test source or workflow source was modified during this reconciliation.
- This commit, if created, is documentation/continuity only and does not increase engineering completion.

## Ordered MM release tasks

| ID | Task | Status | Completion evidence |
|---|---|---|---|
| MM-01 | Implement raw eight-word MM instruction pytest cases from the frozen matrix | OPEN | Test source committed; one-fault-per-case node IDs; legal positive controls; equality and one-past-boundary cases; exact SHA |
| MM-02 | Implement simulation-only cycle-level side-effect monitor and structured parser | OPEN | Counts MXU start/release, accepted A/B requests, grouped W requests and returned beats, grant-masked MXU TMEM write lanes, ACT data/scale writes, error/halt and sentinel effect; reset/counter clearing and positive-control equivalence demonstrated |
| MM-03 | Add manual-only exact-SHA workflow | OPEN | `workflow_dispatch` only; pinned toolchain; read-only permissions; exact SHA assertion; always-uploaded logs/traces; workflow source reviewed |
| MM-04 | Obtain authorised pre-guard baseline run | BLOCKED ON AUTHORISED DISPATCH | Exact-SHA run URL, job IDs, artifacts and baseline failure analysis; no monitor false positives |
| MM-05 | Implement smallest synthesizable widened-arithmetic R-stage guard | BLOCKED BY MM-01..MM-04 | RTL diff on feature branch; contract-to-predicate mapping; no main changes |
| MM-06 | Run focused MM suite and review evidence | BLOCKED BY MM-05 AND EXECUTION ACCESS | Exact pytest node IDs, tool versions, full pass/fail/skip/deselect counts, logs/traces and exact tested SHA |
| MM-07 | Scope and execute justified broader regression | BLOCKED BY MM-06 | Changed-source trigger fan-out review, explicit test selection, preserved historical evidence, no excluded-group reassurance reruns |

## Live source anchors

- `rtl/seq/otpu_seq.sv`: blob `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`; the synthesizable MM guard is absent.
- `rtl/top/otpu_slice.sv`: blob `92d0006245c8fd6878ead9e4f55cf676aee09b35`; the slice has geometry/target sources, but the sequencer parameter/monitor work remains open.
- `sim/verilator/tb_top.sv`: blob `2b0e1dbeac815a9fe9806a6173c555fa9884a0e3`; existing harness does not emit the required structured MM side-effect counters.
- `opentpu/rtlsim.py`: blob `08795e7d6004ee44b560b50badb140f4c8408a19`; existing result parsing lacks the required MM monitor record.
- Frozen contracts: `MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md`, `MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`, `MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`, and `MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`.

## Current execution blockers

1. The available connected GitHub tool surface can inspect and edit repository files but does not expose workflow dispatch.
2. The current session has no checked-out repository or local Verilator/pytest execution environment. GitHub file edits cannot substitute for compiling or running the focused suite.
3. Therefore this session cannot truthfully complete MM-01/MM-02 with verified implementation, cannot execute MM-04/MM-06, and must not edit production guard RTL ahead of the baseline gate.
4. The next engineering action requires a repository execution environment (local checkout or CI runner) to implement and validate MM-01/MM-02/MM-03. Then an authorised GitHub actor must dispatch the baseline at the exact SHA.

These are execution-capability blockers, not design completion. Do not label the tasks complete or silently substitute another documentation-only update.

## Frozen design decisions

- For supported production targets, GALL derives from `WG > 1`; do not add a redundant GALL parameter.
- SPLMM admission requires `(MXU_SPL != 0) && SEQ_WC && (WG > 1)`; confirm exact WAITC mapping during implementation.
- FIFO residency checks are mode-specific: natural replay only when `M > MCOLS`; grouped replay only in its documented grouped mode with `M > 1`. Do not impose universal `FIFO_DEPTH >= ACT_BLOCKS`.
- PAIR is not a separate target capability. Check format, even `k0`, non-grouped mode and `2*M <= MCOLS`.
- Simulator/RTL parity gaps include PAIR+W8 and WG=1 RMAX/ASCALE when `M > MCOLS`.
- Dynamic KT ACT-memory content validation is separate from static raw-word predicates.
- Exact DRAM byte-aperture validation remains deferred until one correct aperture parameter is propagated across simulation, board and ASIC wrappers. AW overflow is not equivalent.

## Preserved restrictions and historical evidence

- Never write to, merge into or modify `main`, regardless of GitHub branch-protection metadata.
- Do not rerun RTL groups 3.1, 3.2 or 4 solely for reassurance.
- Do not restart cancelled run `45765362426`.
- Preserve successful historical exact-SHA evidence, including run `46132183828` (47 passed at source `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`); it is not a test of current HEAD.
- No PPA retry, paid compute, hardware purchase, IP licence, fabrication, packaging or lab spend without explicit approval.
- No claim of FPGA fit, physical timing, power, thermal, yield, silicon or production readiness from simulation-only evidence.

## Next-chat resume contract

When the user says **“Continue and complete the remaining tasks”**:

1. Read this ledger and `CURRENT_CONTINUATION_CHECKPOINT_2026-11-30.md`.
2. Re-resolve feature HEAD, main SHA and ahead/behind count. Inspect current Actions state and available execution/dispatch capabilities.
3. Check whether a real repository checkout and Verilator/pytest runner are available. If available, start with MM-01/MM-02/MM-03 and record exact source SHA and actual test evidence. If not, state the blocker and do not make speculative RTL/test edits.
4. Do not repeat source audits already captured here unless a relevant source blob changed.
5. Do not edit `otpu_seq.sv` or `otpu_slice.sv` with production guard logic until MM-01 through MM-04 are satisfied.
6. Keep the progress count evidence-based. Increment only when the task's completion evidence exists.
7. Keep manufacturer handoff **NOT READY** until all independent readiness gates are closed.



## FPGA platform reuse review — 2026-11-30

See `FPGA_PLATFORM_REUSE_AND_PROTOTYPE_ROUTE_2026-11-30.md`.

- Source review confirms two existing FPGA integrations in this repository: YPCB-00338 / Kintex-7 XC7K480T (`targets/ypcb-00338.toml`) and BCU1525 / VU9P (`targets/bcu1525-wg.toml`). These are stronger prototype leads than buying a new Versal/Alveo/Lattice board.
- YPCB-00338 is preferred for reuse if the exact card and compatible Vivado entitlement are already accessible. Its docs record historical production bitstreams, board tests and real-model execution. Vivado licensing for XC7K480T is not included in the free edition.
- BCU1525 is a higher-capacity alternative only if the card, four compatible DDR4 UDIMMs, cooling, Linux XDMA/JTAG host and VU9P-enabled Vivado are already accessible. The board documentation contains explicit hardware/DIMM identity caveats.
- Historical documentation and measured build reports are not fresh current-feature-HEAD synthesis or board-test evidence. No board was selected for purchase, no new target was added, and no hardware/build was run.
- The report was created in commit `b1db77c156c2851b3ec6d42725b9b6c3bcc9c226`, read-back blob `28ad7e7f9e3474fbf3148986f825df7e194af575`. The continuation checkpoint was updated in commit `597c24c40a19de4809881b53fc54dfdc95852f09`, blob `7e7c2599045ff7b6bef487bd0cc9421dc9da4ab3`.
- MM release progress remains **0/7**. This platform review does not count as MM implementation or verification. Manufacturer handoff remains **NOT READY**.


## Continuation save — 2026-11-30 (latest session)

- Feature branch HEAD observed immediately before the save: `600edfc929eff3887f26ac1b50a6403b5bea5e7c`.
- Protected main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`; comparison at that point: 1,307 ahead / 0 behind.
- Current session found no queued or in-progress branch workflows.
- No engineering source, tests, or workflow files were changed; no tests were run; no MM task was completed. This state-save is documentation-only and does not increase the 0/7 MM release count.
- Execution blocker remains: no local repository checkout, no Verilator executable, GitHub DNS/checkout unavailable in the current container, and no workflow-dispatch action exposed by the connected GitHub tools.
- Historical 47/47 harness result remains valid only for exact SHA `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b` (run `46132183828`); it is not current-HEAD or MM guard evidence.
- Next: obtain an executable checkout with Python/pytest and Verilator; implement and validate MM-01/MM-02/MM-03; obtain authorised exact-SHA baseline before production RTL guard edits. Preserve all no-rerun and main-branch restrictions in the checkpoint.
- Manufacturer handoff remains **NOT READY**.


## Live continuation refresh — 2026-11-30 19:31 Asia/Dhaka

- Live feature branch HEAD before this documentation refresh: `93e9932f0fdacd3cdd46e7f736af13a1bd0406c1`.
- Protected/off-limits `main` remains `d84db55712aba0d40811d7762cb052f05d55b7e5`; live comparison: **1,309 ahead / 0 behind**. No write or merge to main.
- Branch-scoped Actions queries explicitly returned **0 in-progress / 0 queued** runs.
- Latest confirmed harness success remains run `46132183828`, exact tested SHA `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`, **47/47 passed**. It is historical evidence only, not a current-HEAD or MM-guard test. Do not rerun it for reassurance.
- Re-read the current checkpoint, progress ledger, harness evidence, live audit, MM instantiation census, R-stage gap audit, signal mapping and FPGA reuse report. No new implementation or execution evidence was found; MM release sequence remains **0/7**.
- Current connected environment still provides repository inspection/file operations but no checked-out working tree, Verilator/pytest execution runner, or workflow-dispatch action. Do not create speculative/uncompiled test or RTL changes. MM-01/MM-02/MM-03 require an actual checkout and simulator; MM-04 requires an authorised exact-SHA dispatch.
- No tests were run and no RTL, testbench or workflow implementation was changed in this refresh. This is a documentation-only continuity update and does not increase engineering completion.
- Preserve exclusions: no rerun of RTL groups 3.1/3.2/4 solely for reassurance; do not restart cancelled run `45765362426`; do not edit production MM guard RTL before MM-01 through MM-04 are satisfied; no paid expenditure.
- Manufacturer handoff remains **NOT READY**. Overall project completion percentage remains unassigned; MM sequence is **0/7 (0%)**.


## User directive — automate remaining verification in GitHub Actions (2026-11-30)

Standing requirement: implement the remaining engineering verification as a safe, maintainable GitHub Actions pipeline wherever possible. The intended end state is an ordered, exact-SHA workflow suite that runs the required remaining checks and produces durable logs/artifacts and a clear pass/fail summary, rather than relying on repeated manual instructions.

The pipeline must respect the frozen MM-01..MM-07 dependency order, the pre-guard baseline gate, branch isolation, deterministic test selection, pinned toolchains, concurrency/timeouts, and exact-SHA assertions. It must not rerun historical RTL groups 3.1/3.2/4 just to reconfirm them, restart cancelled run 45765362426, or rerun successful run 46132183828 for reassurance. Existing broad workflow trigger fan-out must be inspected before any push-triggering commit. Protected main remains untouched. A workflow definition alone is not test evidence; each task closes only after a successful exact-SHA run and review of its logs/artifacts.

Current capability caveat: the connected GitHub tools currently expose file/commit operations and workflow-run inspection/retry, but no workflow-dispatch action. A dedicated push-triggered workflow may be considered only after explicitly reviewing and documenting any deviation from the frozen manual-only MM workflow contract, and only if it is isolated from excluded broad RTL suites. Never claim dispatch or execution without returned GitHub evidence.

This directive does not itself close any engineering task. MM remains 0/7; manufacturer handoff remains NOT READY.
