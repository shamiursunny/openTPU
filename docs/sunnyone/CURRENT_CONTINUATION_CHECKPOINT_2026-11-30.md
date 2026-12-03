# SUNNYONE X — current continuation checkpoint
Last updated: 2026-11-30
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`

## Resume instruction

When the user says **“Continue and complete the remaining tasks”**, read this checkpoint first, then:
1. `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-30_HARNESS_RUN_46132183828.md`
2. `docs/sunnyone/ENGINEERING_PROGRESS_LEDGER_2026-11-30.md`
3. `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-30_LIVE_AUDIT.md`
4. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md`
5. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`
6. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`
7. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`
8. `docs/sunnyone/FPGA_PLATFORM_REUSE_AND_PROTOTYPE_ROUTE_2026-11-30.md`
9. `docs/sunnyone/MANUFACTURER_HANDOFF_READINESS_MATRIX.md`

Before any further write or test action, re-resolve the live feature HEAD, main SHA, ahead/behind count, current Actions state and available execution/dispatch capabilities. Do not rely on SHAs in an older checkpoint.

## Repository controls

- Last confirmed feature HEAD after the harness evidence addendum commit: `ff4cb98d9774f74da7cbcf5e87984450780e857a`. This checkpoint itself is being committed next, so re-resolve HEAD on resume.
- Protected/off-limits main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- Compare immediately before the two documentation commits: 1,305 ahead / 0 behind.
- Main is absolutely off-limits: never write to, merge into or modify it.
- All changes in this state-save operation are documentation-only on the feature branch.
- No paid compute, PPA retry, hardware, IP licence, fabrication, packaging or lab spend without explicit approval.

## Newly confirmed workflow evidence

GitHub Actions run `46132183828` (workflow `SUNNYONE workload harness tests (metric fixture correction)`, run #32) is verified successful at exact source SHA `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`.

- Job `harness-unit-tests`: success.
- Exact-SHA checkout: confirmed in job log.
- Python 3.12 setup, Verilator 5.032 installation and Python compilation: successful.
- Deterministic SUNNYONE unittest suite: **47/47 passed**, 52.079 seconds, log ends `OK`.
- No failures, skips or deselections shown in this suite log.
- No artifacts.
- Node.js 20 deprecation annotation is a non-fatal maintenance warning.
- Run URL: https://github.com/shamiursunny/openTPU/actions/runs/46132183828

This is preserved historical software-harness evidence, not a test of current HEAD, not MM guard verification, and not FPGA/board/silicon qualification. Do not rerun it solely for reassurance.

## Current MM pre-dispatch guard release sequence

**0/7 complete (0%)**. This is only the MM release sequence, not the overall AI-X project percentage.

1. MM-01 raw eight-word MM instruction tests — OPEN.
2. MM-02 simulation-only cycle-level side-effect monitor/parser — OPEN.
3. MM-03 manual-only exact-SHA workflow — OPEN.
4. MM-04 authorised pre-guard baseline run — BLOCKED ON AUTHORISED DISPATCH.
5. MM-05 synthesizable widened-arithmetic R-stage guard — BLOCKED BY MM-01..MM-04.
6. MM-06 focused MM suite — BLOCKED BY MM-05 AND EXECUTION ACCESS.
7. MM-07 justified broader regression — BLOCKED BY MM-06.

Safe order: implement and review MM-01/MM-02/MM-03; obtain authorised exact-SHA baseline; only then modify production guard RTL; run focused suite; scope broader regression separately.

Do not edit production guard logic in `rtl/seq/otpu_seq.sv` or `rtl/top/otpu_slice.sv` before MM-01 through MM-04 are satisfied. The connected GitHub tool surface does not expose workflow dispatch. Use a genuine repository execution environment; do not claim tests ran if they did not.

## Preserved restrictions

- Do not rerun RTL groups 3.1, 3.2 or 4 solely to reconfirm historical passes.
- Do not restart cancelled run `45765362426`.
- Do not rerun run `46132183828` just to reconfirm its green result.
- Preserve exact-SHA scope for all historic test evidence.
- No speculative RTL edits or documentation-only progress inflation.

## FPGA and manufacturer status

Existing FPGA integration leads remain YPCB-00338 / Kintex-7 XC7K480T and BCU1525 / VU9P. No board purchase/selection, fresh current-HEAD synthesis or fresh board test is recorded. YPCB-00338 remains the reuse-first option only if the exact card and suitable Vivado entitlement are already accessible; BCU1525 is conditional on board, compatible DDR4 UDIMMs, cooling, host and VU9P-enabled Vivado access.

Manufacturer handoff: **NOT READY**. Outstanding gates include MM guard, lint/width/latch/UNOPTFLAT closure, formal/SVA, CDC/RDC, DFT, SRAM mapping, production PCIe/SerDes/DMA/IOMMU/DDR contracts, FPGA fit, routed physical signoff, measured power/thermal/reliability and manufacturer-specific dossier. No sponsor, free fabrication, packaging, silicon sample or manufacturer acceptance is confirmed.

## Next action

Start with MM-01/MM-02/MM-03 only when a repository checkout and supported simulator/test tools are available. Record exact source SHA and actual test output. If execution access is still absent, report that blocker accurately and do not make speculative source edits. Keep the user informed with concise, evidence-based progress and avoid repeating completed audits.

## Saved continuation state — 2026-11-30 (latest session)

Live branch HEAD at the start of this save: `600edfc929eff3887f26ac1b50a6403b5bea5e7c` (commit message: `docs: save current SUNNYONE continuation checkpoint`). Live comparison against protected main `d84db55712aba0d40811d7762cb052f05d55b7e5`: **1,307 ahead / 0 behind**. The main branch remains untouched. The documentation save commits will advance only the feature branch; re-resolve HEAD after this save.

### Latest session outcome

- Reconfirmed repository and feature branch identity.
- Reconfirmed no branch-scoped Actions runs were queued or in progress during the live audit.
- Reconfirmed historical harness run `46132183828`: **47/47 passed** at exact source SHA `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`. This is not current-HEAD or MM guard evidence; do not rerun merely to reconfirm.
- Re-examined the MM guard contract and identified key required cases: PAIR+W8 rejection; WG=1 RMAX/ASCALE with `M > MCOLS`; grouped port-W requests/returned beats must be monitored alongside other side effects.
- No RTL, tests, or workflows were changed; no tests were run; no engineering task was closed in this session.

### Execution access blocker (reconfirmed)

This session has no checked-out repository and no local Verilator installation. The GitHub connection can inspect and edit files, but the available tool surface has no workflow-dispatch operation. A direct checkout attempt failed because this execution environment could not resolve GitHub. Therefore MM-01/MM-02/MM-03 cannot be implemented and validated safely here; MM-04 cannot be dispatched. Do not make uncompiled RTL changes or claim a workflow ran.

### Exact next step

Obtain a real checkout of this feature branch in an execution environment with Python/pytest and Verilator. Then implement/review MM-01 raw-word tests, MM-02 simulation-only side-effect monitor/parser, and MM-03 manual-only exact-SHA workflow. Obtain the authorised exact-SHA baseline before any production guard RTL change. Keep MM release sequence at **0/7** until evidence closes each gate. Do not rerun excluded RTL groups 3.1/3.2/4 or cancelled run `45765362426`. Manufacturer handoff remains **NOT READY**.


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


## User directive — GitHub Actions automation preference (2026-11-30)

The user explicitly requests that the remaining engineering tests be automated through GitHub Actions workflows, with the assistant doing the repository/workflow work wherever the connected capabilities permit. Treat this as a standing project requirement for future continuation.

Implementation requirements:
- Build a safe, isolated, sequential CI path for remaining test groups, with exact source-SHA assertions, pinned tool versions, deterministic test selection, clear job dependencies, timeouts, concurrency control, and always-uploaded logs/traces/reports.
- Automate MM-01 through MM-07 in the frozen dependency order; do not bypass the authorised pre-guard baseline gate before production MM guard RTL changes.
- Prefer workflow automation for compilation, lint, unit/RTL tests, focused verification, and justified regression. Preserve exact-SHA evidence and publish a concise completion summary/artifacts.
- Do not rerun historical RTL groups 3.1/3.2/4 solely for reassurance; do not restart cancelled run 45765362426; do not rerun successful harness run 46132183828 solely for reassurance.
- Do not trigger the existing broad RTL workflows accidentally. Inspect trigger path fan-out before every workflow/source commit.
- Keep protected `main` untouched; work only on the named feature branch. No paid spend or hardware actions without explicit approval.
- Automation must not mark a task complete merely because a workflow file exists. Completion requires a successful run against the exact intended SHA and reviewed logs/artifacts.
- The connected GitHub tool surface inspected on this date exposes repository file/commit operations and workflow-run inspection/retry operations, but no `workflow_dispatch` or general workflow-dispatch action. Do not claim a manual-only workflow was dispatched. If a dedicated push-triggered MM workflow is selected as the practical route, first document and review the deviation from the frozen manual-only trigger contract, ensure it cannot invoke excluded broad suites, and assert the exact tested SHA in-job.
- Continue to report the execution/dispatch limitation accurately until a supported dispatch path or safe trigger route is actually implemented and verified.

No tests or workflow runs were started by recording this directive. This is a user requirement/continuity update, not engineering completion. MM release remains 0/7; manufacturer handoff remains NOT READY.


## Saved continuation state — 2026-12-01 MM-01 baseline review

Live feature branch HEAD before this checkpoint update: `0e936f3907cafc423164112717533a8b57eb7aa1`. Protected main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`. Latest compare before this save: **1,322 ahead / 0 behind**. Main remains untouched. Re-resolve branch HEAD and comparison on the next continuation.

### MM-01 files and workflow

- `tests/test_mm_guard_rtl.py`: raw eight-word MM instruction encoder plus one encoding test and five initial malformed-command RTL cases.
- `.github/workflows/sunnyone-mm-01.yml`: isolated exact-SHA workflow, Ubuntu 26.04, Python 3.12, Verilator 5.032, serial concurrency, read-only permissions, test log/version artifact.
- `docs/sunnyone/MM_PRE_DISPATCH_GUARD_MM01_IMPLEMENTATION_ADDENDUM_2026-12-01.md`: detailed implementation, failed attempts, evidence and limitations.

### Latest exact-SHA run result

Run `46494716307`, exact tested SHA `f7a471e387d85f19f61453226187fb918fbbd617`, completed **failure**. The test step completed and reported **1 passed, 5 failed in 47.13s**:
- The eight-word encoding test passed.
- The five malformed raw-MM RTL cases all reached simulation, but each failed the expected-rejection assertion because `stats["error"]` was `False`.
- This is a useful pre-guard baseline indication that the unguarded RTL does not currently reject these five malformed command examples. It is not evidence that the synthesizable guard works.
- It is not a compile failure: Verilator 5.032 compiled and ran the tests.
- Artifact ID `15412449574`; run URL: https://github.com/shamiursunny/openTPU/actions/runs/46494716307

Earlier attempts:
- `46494300201`: exact-SHA assertion wiring error; tests did not run.
- `46494382009`: Verilator version mismatch; tests did not run.
- `46494547756`: Verilator 5.020 compile failure on existing `rtl/mxu/otpu_mxu.sv:2781`; no RTL simulation.
These infrastructure attempts are preserved as diagnostics, not test outcomes.

### Important acceptance gap and trigger deviation

The frozen raw-word matrix requires proving no MXU dispatch/start, no stream start/release, no port-A scale request, no port-B weight prefetch, no TMEM write, no ACT write, no grouped port-W return side effect, and no deferred request under back-pressure. The current tests only inspect the sequencer error flag and instruction count. They do **not** establish the full no-side-effect contract. MM-02's simulation-only monitor/parser remains essential.

The frozen workflow contract specifies manual-only `workflow_dispatch`. To enable automatic assistant-started CI, the current workflow was changed to a narrow push trigger matching only `tests/test_mm_guard_rtl.py` and `.github/workflows/sunnyone-mm-01.yml`. This is a documented deviation from the frozen contract. Reconcile/review it before treating the run as the authorised MM-04 baseline. Do not silently claim the manual-only gate was met.

### MM release status

**0/7 complete.** MM-01 implementation is started but incomplete; MM-02 monitor/parser is open; MM-03 trigger contract requires review; MM-04 has preliminary pre-guard evidence but is not formally closed because the run did not satisfy the authorised manual-only dispatch and full observability requirements; MM-05 production guard RTL remains blocked; MM-06 and MM-07 remain blocked.

### Safety and next steps

- No production RTL changed.
- Protected `main` was not modified.
- Do not rerun historical RTL groups 3.1, 3.2 or 4 solely for reassurance; do not restart cancelled run `45765362426`.
- Do not begin MM-05 or edit `rtl/seq/otpu_seq.sv` / `rtl/top/otpu_slice.sv` until the raw-word matrix, side-effect monitor, workflow contract and authorised pre-guard baseline gates are reviewed and satisfied.
- Next: inspect the run artifact and exact current source; expand one-fault-at-a-time raw-word cases against the frozen matrix; implement simulation-only cycle-level side-effect observability (including grouped port-W return beats in their own clock domain); resolve manual-only versus scoped push-trigger policy; then obtain/record the authorised exact-SHA baseline before production RTL work.
- Manufacturer handoff remains **NOT READY**. No FPGA, board, silicon, power, thermal, physical timing or manufacturer qualification is implied by this software run.


## Continuation update — 2026-12-01 MM-02 monitor first run

Live feature branch HEAD before this checkpoint update: `4cfb4559321d273f5d42636d5d29e6e7259f08c6`. Protected `main`: `d84db55712aba0d40811d7762cb052f05d55b7e5`. Live comparison before this save: **1,329 ahead / 0 behind**. No main-branch write.

### New implementation files

- `rtl/top/otpu_slice.sv`: added `ifndef SYNTHESIS` monitor enabled by `+mmguard`. It counts MXU start/release, accepted A/B/W requests, granted MXU TMEM write lanes, ACT/ACT-scale and LDA/LDA-scale writes, and port-W return beats in a separate `p_clk` process.
- `opentpu/rtlsim.py`: parses versioned `MMGUARD` and `MMGUARDW` records into `stats["mm_guard"]` and `stats["mm_guard_w"]`.
- `tests/test_mm_guard_rtl.py`: now enables `+mmguard`, requires both records, and asserts zero monitored side effects for malformed MM cases.
- `docs/sunnyone/MM_PRE_DISPATCH_GUARD_MM02_MONITOR_IMPLEMENTATION_2026-12-01.md`: records design, evidence, limitations and CI trigger incident.

### Exact-SHA run and evidence

Run `46497527319`, exact source SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`, completed **failure**: **1 passed, 5 failed in 52.26 seconds**. Verilator 5.032 compiled the instrumented RTL; all five raw-MM simulations ran. Both structured monitor records were emitted and parsed in the WG=1 configuration.

The five malformed cases all failed the zero-side-effect assertion:
- zero N: MXU start=1, release=1 (no A/B/TMEM/ACT writes).
- PAIR+int8: start=1, release=1, B accepted=1, TMEM write lanes=1.
- RMAX with M>MCOLS at WG=1: start=1, release=1, A accepted=1, B accepted=1, TMEM write lanes=10.
- ASCALE with M>MCOLS at WG=1: start=1, release=1, B accepted=1, TMEM write lanes=5.
- RSC+NVFP4: start=1, release=1, A accepted=1, B accepted=1, TMEM write lanes=1.

ACT and LDA data/scale write counters were zero for all five. Grouped port-W request/return counters were zero, but WG=1 means the grouped port-W path has **not** been tested. This is pre-guard baseline evidence of dispatch and, in four cases, accepted memory/TMEM side effects; it is not a guard pass.

Run URL: https://github.com/shamiursunny/openTPU/actions/runs/46497527319  
Artifact ID: `15414034710`; artifact URL: https://github.com/shamiursunny/openTPU/actions/runs/46497527319/artifacts/15414034710

### CI fan-out incident — must be resolved before further source edits

The monitor change to `rtl/top/otpu_slice.sv` triggered existing workflows at SHA `99f09474f946946620b35add585a3e6b08061bb8`. The parser change to `opentpu/rtlsim.py` triggered another broad fan-out at SHA `e6d4ce4426d330417163d478f11c18a5a17591da`. This was unintended and violated the project's no-duplicate / serial CI objective.

At the latest status check, the following unrelated workflows remained queued, pending or in progress:
- SHA `99f09474...`: runs `46497459473` (ASIC config), `46497459572` (reset audit), `46497459556` (board functional), `46497459641` (FSUM guard), `46497459674` (experimental TMEM).
- SHA `e6d4ce44...`: runs `46497494350` (RTL subsystems), `46497494351` (RTL tail), `46497494388` (AXI-Lite isolation), `46497494424` (Qwen RTL), `46497494442` (software core), `46497494512` (board functional).
Some sibling runs at these SHAs had already completed, been skipped or been cancelled by repository-side logic. The available GitHub connector exposes no cancel-run action; the assistant did not cancel these runs and cannot claim they were stopped. The latest isolated MM workflow run `46497527319` also completed failure, as detailed above.

**Freeze further RTL/Python source commits until the workflow trigger fan-out is inspected and contained.** Do not deliberately start more broad regressions. Do not rerun RTL groups 3.1/3.2/4 merely to reconfirm prior passes; do not restart cancelled run `45765362426`.

### Updated MM gate status

- MM-01: raw-word test file exists; initial encoding test passes. The five malformed cases correctly expose pre-guard failures, so MM-01 remains OPEN pending full matrix, positive controls, sentinel and one-fault isolation.
- MM-02: initial monitor/parser implemented and compiled; basic WG=1 records verified. Still OPEN pending WG>1 port-W request/return proof, measurement-window/reset qualification, and stronger monitor validation.
- MM-03: workflow trigger still deviates from frozen manual-only requirement; reconcile explicitly.
- MM-04: preliminary baseline evidence exists but is not authorised/formally closed.
- MM-05: production guard RTL must remain unchanged until MM-01..MM-04 gates are satisfied.
- MM-06/MM-07: blocked.
- Overall MM sequence remains **0/7 complete**.

### Next safe action

Do not modify production RTL or `opentpu/rtlsim.py` again until the current workflow fan-out is understood and a safe isolated CI mechanism is agreed. Continue with non-mutating source/design review of the WG>1 port-W return timing, monitor reset/measurement window, and frozen MM matrix. Then prepare a controlled change plan that avoids accidental broad workflow triggers. Manufacturer handoff remains **NOT READY**; no FPGA, board, silicon, physical timing, power, thermal or manufacturer qualification is implied.


## New-chat resume instruction — 2026-12-01 (latest saved state)

When the user opens a new chat and types **“continue and complete the remaining tasks”** or **“continue”**, resume this exact project state. Do not restart from an older summary and do not ask the user to repeat repository details.

### First actions in the new chat

1. Re-read this checkpoint and `docs/sunnyone/MM_PRE_DISPATCH_GUARD_MM01_IMPLEMENTATION_ADDENDUM_2026-12-01.md` plus `docs/sunnyone/MM_PRE_DISPATCH_GUARD_MM02_MONITOR_IMPLEMENTATION_2026-12-01.md`.
2. Query live GitHub branch HEAD, compare it with protected main, and inspect current workflow run states before making any changes. The saved HEAD at this checkpoint is `0d486c9812737e653252bac0c44b327c8b3c098b`, branch `sunnyone/commercial-profitability-architecture-2026-11-23`, 1,330 commits ahead / 0 behind main `d84db55712aba0d40811d7762cb052f05d55b7e5`. These are saved values, not assumptions about future live state.
3. Check the following known fan-out runs first and determine which have completed since this checkpoint:
   - SHA `99f09474f946946620b35add585a3e6b08061bb8`: `46497459473`, `46497459572`, `46497459556`, `46497459641`, `46497459674`.
   - SHA `e6d4ce4426d330417163d478f11c18a5a17591da`: `46497494350`, `46497494351`, `46497494388`, `46497494424`, `46497494442`, `46497494512`.
   At the checkpoint save, runs still active/queued included `46497494350` queued; `46497494424`, `46497494351`, `46497494388` in progress; `46497494512` pending; `46497494442` queued; `46497459473`, `46497459572`, `46497459556` in progress. Do not claim cancelled; current GitHub connector exposes no cancel-run action.
4. Do not trigger any new broad workflow or mutate RTL/Python source until workflow fan-out/path filters have been inspected and a safe isolated CI approach is established. Avoid duplicate RTL groups 3.1/3.2/4; never restart cancelled run `45765362426`.
5. Continue MM work with non-mutating design review first: audit WG>1 port-W return beat timing and `p_clk` dump synchronisation; inspect monitor reset and measurement-window semantics; compare the frozen raw-MM matrix and add legal positive controls/one-fault isolation only after validating each encoding.
6. Do not change production RTL with the guard until MM-01 through MM-04 gates are formally satisfied. Keep manufacturer handoff marked **NOT READY** until all required verification and physical/board evidence exists.

### Latest validated MM evidence

- Run `46497527319`, exact SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`: **1 passed, 5 failed**, 52.26 s. Verilator 5.032 compiled instrumented RTL; all five malformed raw-MM simulations ran; MMGUARD and MMGUARDW records were parsed for WG=1.
- All five malformed instructions caused MXU start/release. Four also caused accepted memory request(s) and granted TMEM write lanes: PAIR+int8 (1 lane), RMAX M>MCOLS (10 lanes), ASCALE M>MCOLS (5 lanes), RSC+NVFP4 (1 lane). Zero-N caused start/release only. ACT/LDA write counters were zero. WG=1 means grouped port-W request/return path is not verified.
- This is pre-guard evidence of reject-before-dispatch violations, not a post-guard pass.
- Artifact `15414034710`; run URL https://github.com/shamiursunny/openTPU/actions/runs/46497527319.
- Implementation details and caveats are in `docs/sunnyone/MM_PRE_DISPATCH_GUARD_MM02_MONITOR_IMPLEMENTATION_2026-12-01.md`.

### Project invariants

- Repo: `shamiursunny/openTPU`; feature branch only.
- Never modify protected `main`.
- No invented test, benchmark, FPGA, silicon, physical timing, power, thermal or manufacturer claims.
- User wants GitHub Actions used for automated tests where safely supported; however, frozen MM workflow policy says manual-only dispatch while current MM workflow has a narrowly scoped push trigger. Resolve this conflict explicitly and document it; do not claim both policies are simultaneously met.
- Keep updates concise and evidence-based; preserve run IDs, SHAs, artifact IDs, and exact outcomes in docs.


## Continuation save — 2026-12-01 MM baseline and monitor validation

Authoritative latest addendum: `docs/sunnyone/CONTINUATION_ADDENDUM_2026-12-01_MM01_BASELINE_AND_MONITOR.md`.

- Feature branch HEAD before this checkpoint save: `74e3d971b93b8b4559058599923022ef682b60df`.
- Tracker update commit: `74e3d971b93b8b4559058599923022ef682b60df`.
- Tracker blob after update: `bd7d23856346488ceed6aa3de4c527bca0eb5c03`.
- New MM continuation addendum blob: `d34205c840a42ecae60b01333dea84235d49a557`.
- Protected main remains `d84db55712aba0d40811d7762cb052f05d55b7e5`; no main write. Re-resolve feature HEAD after this checkpoint commit.

### Verified MM progress

- MM-01 raw eight-word test source exists. Run `46497527319` at exact SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`: 1 passed, 5 failed in 52.26s. The five malformed cases all reached MXU start/release; four also caused accepted memory traffic and/or TMEM writes. This is pre-guard failure evidence. Artifact `15414034710`.
- MM-02 monitor/parser is implemented. The same run compiled the simulation-only monitor and parsed one MMGUARD and one MMGUARDW record per slice in WG=1. WG>1 grouped port-W path and back-pressure/reset-window validation remain open.
- Broad CI fan-out from the MM-02 source edits is terminal; outcomes included success, cancelled and skipped. See the authoritative addendum. Do not rerun those suites solely to reconfirm.
- The MM workflow's push trigger remains a documented deviation from the normative manual-only workflow contract. Connected GitHub tools expose no dispatch or cancel-run operation; the push-triggered run is not an authorised MM-04 closure.
- MM release sequence remains **0/7 formally complete**. Do not edit synthesizable guard RTL before MM-01..MM-04 gates are formally satisfied.

### Exact next safe actions

1. Continue non-mutating audit of the monitor's p_clk/core-clock dump timing, reset/measurement window and WG>1 port-W request/return path.
2. Review the frozen raw-word matrix and design one-fault-at-a-time legal positive controls, boundary cases and a meaningful state sentinel; inspect workflow path filters before any source edit.
3. Resolve manual-only versus push-trigger policy with a supported authorised execution path. Do not claim MM-04 complete from run 46497527319.
4. Only after MM-01..MM-04 are satisfied, implement the parameterised widened-arithmetic R-stage guard and run the focused negative/positive suite.
5. Preserve all exclusions: no write to main, no restart of cancelled run `45765362426`, no reassurance reruns of RTL groups 3.1/3.2/4, no PPA retry or unapproved spend.
6. Manufacturer handoff remains **NOT READY**.


## Continuation save — 2026-12-01 MM-01 workflow policy correction

Authoritative addendum: `docs/sunnyone/CONTINUATION_ADDENDUM_2026-12-01_MM01_WORKFLOW_MANUAL_ONLY.md`.

- Updated `.github/workflows/sunnyone-mm-01.yml` to use `workflow_dispatch` only; removed the ordinary feature-branch push trigger.
- The manual workflow requires an explicit ref and full 40-character expected SHA, validates the SHA format, checks out the requested ref and asserts the actual checked-out SHA matches.
- Workflow change commit: `ace0ba602dbb68f2c549a8edda86c85cb0b0b92d`.
- Workflow file blob: `a0ace4f5524438230c1aa266a2f52830cec36c84`.
- Follow-on addendum commit: `d557ed266238f0dd838453d2eb8a12dbedded776`.
- Live branch comparison after the workflow change: 1,335 ahead / 0 behind protected main.
- Main remains untouched at `d84db55712aba0d40811d7762cb052f05d55b7e5`.

Source was fetched back and checked. No Actions run was dispatched; the connected GitHub tools still do not expose dispatch/cancel. This is not a test pass and does not close MM-04. No RTL was changed and no tests were run in this continuation.

Next: expand MM-01 positive/negative matrix and sentinel; validate MM-02 WG>1, reset window and back-pressure; obtain an authorised exact-SHA dispatch and inspect full run evidence before MM-04 closure. Do not touch synthesizable guard RTL before the implementation gates. Preserve historical RTL groups 3.1/3.2/4 and cancelled run 45765362426. Manufacturer handoff remains **NOT READY**.


## Continuation save — 2026-12-01 documentation consistency pass

Additional commits on the feature branch:
- MM-01 historical addendum corrected to mark its earlier push-trigger description as superseded: `bcfd869d4c48c5b6e7f6aa6916ce1fbb78ccfb7e`.
- Frozen raw-word matrix status corrected to reflect the partial test module rather than incorrectly saying no tests exist: `a1fe2f0d2ae8584bc9c320189a6acf9212cb4bda`.

This was a documentation-only consistency pass. No RTL or test source changed; no tests or workflows were run. The matrix is only partially implemented: one encoding test and five malformed-command tests exist. Positive controls, complete one-fault matrix, state-changing sentinel, back-pressure cases and WG>1 port-W validation remain outstanding. Exact DRAM aperture validation remains blocked on interface/parameter propagation.

The manual-only MM-01 workflow correction remains source-verified but undispatched. The available GitHub tools still do not expose workflow dispatch. MM-04 is not closed. No synthesizable guard RTL is authorised yet. Protected main remains untouched; historical RTL groups 3.1/3.2/4 and cancelled run 45765362426 remain excluded. Manufacturer handoff remains **NOT READY**.


## Continuation save — 2026-12-02 MM-01 failure-log forensic review

Live feature branch HEAD before this documentation-only save: `49e3646911ac339c08af0ec9de8a56b051628695`. Protected `main` remains off-limits. The current branch comparison is to be refreshed on the next continuation; no main-branch operation is authorised.

### Exact run evidence recovered

Run `46497527319`, workflow `SUNNYONE MM-01 raw-word guard tests`, exact tested SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`, job `142126318318`, failed at the pytest step. Job setup, exact-SHA assertion, checkout, Python 3.12, Verilator 5.032 installation, project/test dependency installation and artifact upload all succeeded. The actual RTL test step ran for 52.26 seconds and reported **1 passed, 5 failed**. Artifact `15414034710`; run URL https://github.com/shamiursunny/openTPU/actions/runs/46497527319.

The full job log was fetched and independently reviewed. The five malformed-command failures are all the zero-side-effect assertion, not toolchain/compile errors:

| Raw MM case | MXU start | release | A accepts | B accepts | TMEM lanes | ACT/LDA writes | p_we beats |
|---|---:|---:|---:|---:|---:|---:|---:|
| zero N | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| PAIR + int8 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| RMAX, M > MCOLS, WG=1 | 1 | 1 | 1 | 1 | 10 | 0 | 0 |
| ASCALE, M > MCOLS, WG=1 | 1 | 1 | 0 | 1 | 5 | 0 | 0 |
| RSC + NVFP4 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |

Interpretation: **all five malformed instructions were dispatched to MXU start/release**. Four also caused accepted memory traffic and granted TMEM write lanes. No ACT/LDA write or grouped port-W return beat was counted in these tests. Because the configuration is WG=1, the grouped port-W path is untested, not proven safe. The zero-N case shows that dispatch itself violates the contract even without memory/TMEM effects.

### Engineering conclusion

This is a valuable unguarded/pre-guard failure baseline, not evidence of a working guard. Do not add synthesizable guard RTL on the strength of this run. The run does not close MM-01 because the matrix remains partial and has no legal positive controls, state-changing sentinel, complete one-fault coverage, back-pressure tests or WG>1 test. MM-02 is implemented only to initial WG=1 instrumentation; grouped W return timing, monitor measurement-window qualification and WG>1 remain open. MM-03 manual-only workflow source is present, but the connected tool surface has no workflow-dispatch action. MM-04 is therefore not formally authorised/closed.

### Next safe action

Continue non-mutating review of the exact test encodings and monitor measurement window, then expand the matrix and WG>1 monitor validation only after verifying the workflow path filters and avoiding broad CI fan-out. Do not rerun run `46497527319` merely to reproduce the failure. Do not rerun historical RTL groups 3.1/3.2/4 or restart cancelled run `45765362426`. No production RTL was changed and no tests were run during this documentation-only continuation. MM release remains **0/7 formally complete**; manufacturer handoff remains **NOT READY**.


## Continuation update — 2026-12-02 MM-02 reset-window audit

Live feature branch HEAD before this documentation save: `6f71f72c2fb870ea384b65d8b97809b580c19448`. Protected main remains `d84db55712aba0d40811d7762cb052f05d55b7e5`; live compare: **1,341 ahead / 0 behind**. Main was not modified.

### New blocking monitor finding

Read-only inspection of `rtl/top/otpu_slice.sv` confirmed `srst = rst || c_rst || to_err`. Both the core-clock MMGUARD counters and the separate `p_clk` MMGUARDW counter clear whenever `srst` is asserted. Since malformed-command rejection is expected to assert `to_err`, the monitor can erase the pre-error activity that its counters are intended to preserve. A zero record after internal error/reset is therefore not yet a trustworthy proof of zero side effects. This is documented in `docs/sunnyone/MM02_MONITOR_RESET_WINDOW_AUDIT_2026-12-02.md`.

Required correction: use an explicit measurement-start/stop or frozen-snapshot protocol independent of `to_err`/internal reset; keep the port-W counter in `p_clk` and coordinate its stable snapshot safely; qualify dump synchronisation; and add a self-test proving a counted event survives the DUT error/reset path.

### Other audit results

- The parser keeps MMGUARD and MMGUARDW in separate records/domains, which is appropriate.
- All five existing malformed cases are WG=1; grouped port-W request/return behavior remains untested at WG>1.
- The normative contract does not separately require a generic DMA-start counter. The earlier interim observation about a missing DMA/stream-start counter is withdrawn; it should not be treated as a verified defect.
- The current instruction-count assertion still does not replace a state-changing sentinel.
- The workflow source is manual-only, but no dispatch operation is exposed by the connected GitHub tools. No workflow was dispatched.

### Current gates and activity

MM-01 remains OPEN; MM-02 remains OPEN and is not qualified for post-guard zero-side-effect acceptance; MM-03 source exists but is undispatched; MM-04 is not formally closed; MM-05..07 remain blocked. MM sequence remains **0/7 formally complete**. Manufacturer handoff remains **NOT READY**.

This continuation was a source/documentation audit only. No RTL, test or workflow source changed; no tests were run; no Actions run was started. Preserve historical test exclusions and do not modify production guard RTL before MM-01..MM-04 close.


## Continuation correction — 2026-12-02 MM-02 reset-window finding narrowed

The initial 2026-12-02 audit report overstated the counter-reset risk. Cross-file inspection established that ordinary sequencer instruction errors (`sq_err`) are separate from `srst`; `error = sq_err || to_err`, while `srst = rst || c_rst || to_err`. The sequencer's invalid-instruction path sets its own error/halted state and does not, by that path alone, assert `to_err`. The slice source describes `to_err` as the WAITW-timeout path. Therefore there is no evidence that the intended malformed-MM rejection clears the monitor counters. The earlier assertion that guard rejection necessarily triggers `to_err`, and the conclusion that the monitor's zero-side-effect result is invalid for that reason, are withdrawn.

The active Verilator integration also connects `p_clk(clk)` in `rtl/top/otpu_top.sv`; `sim/verilator/tb_top.sv` drives `dump` on that same clock. No independent-clock CDC defect is demonstrated in the current MM test path. The board integration has a separate `p_clk` input and ties `dump` low in inspected slice instances; a future board-level monitor use would need separate treatment.

Revised MM-02 open items: WG>1 grouped port-W request/return coverage; request attribution and measurement-window qualification; monitor self-test/coverage. Counter reset on external reset/chain reset/WAITW timeout is a conditional limitation, not a proven blocker for ordinary malformed-MM rejection. Do not redesign the monitor based solely on the disproven `sq_err`/`to_err` assumption. See the correction appended to `docs/sunnyone/MM02_MONITOR_RESET_WINDOW_AUDIT_2026-12-02.md`.


## Continuation update — 2026-12-02 grouped port-W wiring audit

A second read-only audit confirmed that `mxu_pwreq` is granted by `WG > 1 && pw_rdy`, and the monitor counts `mxu_pwreq && pw_rdy` only when WG>1. This is the correct request/grant handshake predicate for the current adapter wiring. The return monitor counts asserted `p_we[WG-1:0]` channel enables in its `p_clk` process; it is a channel-lane count, not a single transaction count. The active Verilator top ties `p_clk` to `clk`, and the testbench drives dump on that clock. The board top has a separate `p_clk` input and inspected board slice instances tie dump low.

The current malformed tests all use WG=1, so they do not exercise either grouped W request/grant or multi-channel return enables. There are also no grouped legal positive controls, back-pressure/deferred-request checks, per-cycle attribution, or state-changing sentinel. Focused future validation is specified in `docs/sunnyone/MM02_GROUPED_PORT_W_HANDSHAKE_AUDIT_2026-12-02.md`. This remains a source audit only: no RTL/test/workflow source changed and no tests ran. MM release remains 0/7; manufacturer handoff remains NOT READY.



## Continuation update — 2026-12-03 live MM gate audit

Read `docs/sunnyone/CONTINUATION_ADDENDUM_2026-12-03_LIVE_MM_GATE_AUDIT.md` first on the next resume, then this checkpoint's earlier MM implementation and 2026-12-02 audit history.

- Live feature HEAD at start of this audit: `c2e7197300936af843d3f9e6053f0467a317d894`; main remains `d84db55712aba0d40811d7762cb052f05d55b7e5`, off-limits; compare 1,344 ahead / 0 behind.
- Actions filters: 0 queued, 0 in progress, 0 waiting, 0 requested. Latest MM-01 run `46497527319` remains failed (1 passed, 5 failed) at exact source `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`.
- Current MM-01 workflow is manual-only and requires exact `expected_sha`; no authorised dispatch has occurred. Current malformed tests remain WG=1; WG>1 grouped port-W coverage, back-pressure/deferred-request checks, per-cycle attribution and state-changing sentinel remain open.
- Environment check: no local repository checkout; GitHub clone failed due DNS resolution; Python 3.13 and pytest are present but Verilator is absent. Connected GitHub tools do not expose workflow dispatch. Do not claim implementation or test completion.
- MM release remains 0/7. Do not edit production MM guard RTL before MM-01..MM-04 close. Preserve no-main-write, serial CI, no duplicate historical runs, no cancelled run `45765362426`, and no reruns of RTL groups 3.1/3.2/4 solely for reassurance.
- No RTL/test/workflow source changed and no tests ran in this audit. Manufacturer handoff remains **NOT READY**.


## Continuation update — 2026-12-03 MM-02 reset audit correction

Read `docs/sunnyone/CONTINUATION_ADDENDUM_2026-12-03_MM02_RESET_AUDIT_CORRECTION.md` after the live MM gate audit.

Important correction: the prior 2026-12-02 reset-window report overstated the impact of monitor reset. In the active slice, `srst = rst || c_rst || to_err`, but `error = sq_err || to_err`. The sequencer R-stage malformed-command path sets `sq_err` and `halted`, not `srst`. Therefore a correct MM R-stage guard does not by itself reset/erase monitor counters in the isolated raw-MM + HALT test (no preceding DMA timeout). Do not alter monitor reset logic on this premise. CHAIN `c_rst` and DMA timeout `to_err` window semantics remain separate questions.

MM-02 remains OPEN for WG>1 grouped port-W, back-pressure/deferred-request, mixed-workload attribution limits and sentinel. MM-01 full matrix, authorised MM-03 dispatch and MM-04 exact-SHA baseline remain open. Formal gates remain 0/7. No source tests/workflow changed, no tests run, main untouched, no historical groups 3.1/3.2/4 rerun, manufacturer handoff NOT READY.


## Continuation update — 2026-12-03 MM-01 sentinel design

Read `docs/sunnyone/MM01_STATE_CHANGING_SENTINEL_TEST_DESIGN_2026-12-03.md`.

Proposed following-instruction sentinel: reserve one DRAM word containing a distinctive marker, then place `I.ld(marker_dram_offset, marker_tmem_word, 1)` immediately after the malformed raw MM. A correct R-stage reject must leave the TMEM destination unchanged. Include a positive-control test proving the same LD changes the destination to the marker, and keep sentinel addresses outside all MM footprints. This is design only, not yet implemented or run.

Also retain the reset-audit correction in `CONTINUATION_ADDENDUM_2026-12-03_MM02_RESET_AUDIT_CORRECTION.md`: `sq_err` does not itself assert `srst`; do not change monitor reset behavior on the incorrect premise. MM-01/02 remain open; manual dispatch and exact-SHA baseline remain blocked; formal completion 0/7; no main writes or historical RTL group reruns.
