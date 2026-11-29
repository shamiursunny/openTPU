# SUNNYONE X — Current Continuation Checkpoint
Last updated: 2026-11-30 (live-state override appended below)

## Resume instruction

When the user says **“Continue and complete the remaining tasks”**, read this file first, then:
1. `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-30_LIVE_AUDIT.md`
2. `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_2332_LIVE_STATE.md`
2. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md`
3. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_PARAMETER_FREEZE_REVIEW_2026-11-29.md`
4. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`
5. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_LIVE_INTEGRATION_CENSUS_2026-11-29.md`
6. `docs/sunnyone/MM_PRE_DISPATCH_GUARD_TESTBENCH_OBSERVABILITY_AUDIT_2026-11-29.md`
7. `docs/sunnyone/PROJECT_TRACKER.md`
8. `docs/sunnyone/MANUFACTURER_HANDOFF_READINESS_MATRIX.md`

Always re-resolve the live feature branch and main refs and current Actions state before any write or test action.

## Repository controls

- Repository: `shamiursunny/openTPU`
- Only working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
- Feature HEAD at checkpoint creation: `dd4c66e4538f6f4bd5d51f9f4adccefc14ce5c40`
- Main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`
- Compare at checkpoint creation: 1,288 ahead / 0 behind.
- GitHub branch metadata reports `protected=false` for both refs. This is a protection-control gap. The user's instruction is still absolute: never write to, merge into, or modify main.
- All changes in this continuation were documentation-only on the feature branch.
- Zero spend. No paid compute, PPA retry, hardware, IP licence, fabrication, packaging or lab testing without explicit approval.

## Live Actions state

- Branch-scoped run collection: 939 historical runs.
- Queued: 0. In progress: 0.
- Latest recorded successful run: `46132183828`, workload trace/correlation harness, 47 passed at exact tested source `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`.
- This is not a test on the current documentation HEAD and is not RTL, FPGA hardware or silicon performance qualification.
- No new workflow was dispatched in this continuation. The connected GitHub tool surface has no workflow-dispatch action.

## Current MM guard status

**Critical release blocker — OPEN.** The synthesizable MM pre-dispatch guard is absent from `rtl/seq/otpu_seq.sv`. Do not edit production sequencer/slice guard logic until the focused baseline gate below is met.

### Reconciled design contract

- GALL is derived as `WG > 1` for supported production targets; no separate redundant GALL parameter.
- SPLMM requires `SEQ_WC && WG > 1`; verify the exact sequencer WAITC mapping at implementation.
- FIFO residency is command-specific. Natural replay applies only when `M > MCOLS`; grouped replay applies only to the documented grouped command/mode and `M > 1`. Do not impose universal `FIFO_DEPTH >= ACT_BLOCKS`.
- PAIR is not a separate target capability. Check format, even `k0`, non-grouped mode and `2*M <= MCOLS`.
- Pre-dispatch parity gaps include PAIR+W8 and WG=1 RMAX/ASCALE with `M > MCOLS`.
- Dynamic KT ACT-memory content validation is separate from static raw instruction predicates.
- Exact DRAM byte-aperture validation is deferred until one correct byte-aperture parameter is propagated consistently through simulation, board and ASIC. AW overflow is not equivalent to aperture validation. Do not claim full simulator aperture parity while deferred.

### Missing implementation work

1. Implement the raw eight-word MM pytest module from the frozen matrix, one fault per case, with legal positive controls and boundary equality/one-past cases.
2. Add a simulation-only monitor and structured output/parser. Observe MXU start/release; accepted port-A and port-B requests; grouped port-W accepted requests and returned beats for WG>1; MXU TMEM write lanes after grant masking; ACT data/scale writes; error/halt; and sentinel non-execution.
3. Add a manual-only `workflow_dispatch` exact-SHA workflow with pinned toolchain, read-only permissions, SHA assertion and always-uploaded logs/traces.
4. Obtain an authorised actor's pre-guard baseline dispatch at an exact SHA. The baseline must demonstrate expected failures without monitor false positives.
5. Only after steps 1–4, implement the smallest synthesizable widened-arithmetic R-stage guard.
6. Run the focused MM suite first; inspect all exact node IDs and artifacts. Broader regression is a separate justified release gate.

The MM monitor must include the distinct grouped port-W path. Existing instruction-count-only observability is insufficient to prove absence of all side effects.

## Preserved historical verification

Use exact-SHA scope and the earlier evidence ledger. In particular preserve:
- Workload trace/correlation: 47 passed at `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`.
- W1/W2/W3 fixture: 37 passed at its recorded exact SHA.
- Resource-event harness: 34 passed at its recorded exact SHA.
- Focused VPU/FSUM, software-core, board-functional, Qwen, STREAM, RTL-tail and subsystem/memory results with all recorded skips/deselections and exact source SHAs.
- Earlier 200+ and subsequent larger test totals are historical scoped evidence, not a blanket current-HEAD regression claim.

Do not rerun RTL groups 3.1, 3.2 or 4 solely for reassurance. Do not restart cancelled run `45765362426`. Do not convert failed, cancelled, skipped or deselected tests into passes.

## Remaining release gates after MM guard

- Semantic width/bounds warning closure and exact UNOPTFLAT dependency analysis.
- Formal/SVA, CDC/RDC and reset-domain verification.
- DFT/test access and technology SRAM/TMEM/IMEM mapping.
- Production PCIe/SerDes, DMA/IOMMU, DDR controller/PHY/training/ECC and host-driver/runtime interfaces.
- FPGA board fit and validated multi-board integration.
- Routed physical implementation, STA, DRC/LVS, IR/EM, power, thermal and reliability evidence.
- Manufacturer-specific PDK, macro, packaging, test, yield and production dossier.
- Reproducible workload/model and commercial evidence, with all metrics labelled measured, simulated, quoted, inferred or assumed.
- Keep Track A full AI-X architecture separate from optional Track B demonstrator.

## Honest release status

Manufacturer handoff: **NOT READY**. Current evidence supports substantial software/RTL simulation and design review, not completed silicon qualification. No sponsor, free fabrication, packaging, test, custody or shipping arrangement is confirmed. No physical sample or manufacturer acceptance is claimed.

## Latest documentation updates

- `CONTINUATION_ADDENDUM_2026-11-29_2332_LIVE_STATE.md`
- `PROJECT_TRACKER.md`, section 173
- `SUNNYONE_AI-X_PROJECT_RESUME.md`, latest continuation pointer

No RTL, test source or workflow implementation changed and no tests ran in this continuation. This checkpoint is a continuity record, not a verification pass.


---

## 2026-11-30 authoritative live-state override

This section supersedes older HEAD, ahead-count and Actions timestamps above.

- Latest feature HEAD before this checkpoint refresh: `df5935730232caca8376b616ef8c6af81721a888`.
- Main remains `d84db55712aba0d40811d7762cb052f05d55b7e5`; live compare is 1,294 ahead / 0 behind.
- Branch-scoped Actions collection: 939 historical runs; 0 queued and 0 in progress. Latest recorded success remains run `46132183828`, 47 passed at exact source `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`.
- The live audit is recorded in `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-30_LIVE_AUDIT.md`. The project tracker section 174 and manufacturer readiness matrix also contain the 2026-11-30 refresh.
- No RTL, test or workflow implementation changed; no tests ran; no new pass is claimed. The GitHub connector does not expose workflow dispatch. An authorised actor must dispatch the exact-SHA baseline.
- The MM guard and its raw-word test/monitor/workflow gates remain OPEN. Exact DRAM aperture remains deferred; AW overflow is not a substitute.
- Main remains absolutely off-limits. Preserve historical successful test evidence and exclusions. No PPA retry or spend.
- Manufacturer handoff remains **NOT READY**.

Resume from the 2026-11-30 live audit, not the stale feature HEAD values in the earlier checkpoint body. The final checkpoint refresh itself is a documentation-only commit; re-resolve the branch ref on the next continuation.


## 2026-11-30 — evidence-based progress ledger pointer

Read `docs/sunnyone/ENGINEERING_PROGRESS_LEDGER_2026-11-30.md` as the authoritative anti-loop task register. It records the seven ordered MM release tasks, stable IDs, completion evidence, current execution blockers and next-chat resume contract. At this reconciliation, MM sequence progress remains 0/7 (0%); this is not an overall project percentage. No RTL/test/workflow source was changed and no tests were run. Do not repeat audits unless a relevant source blob changes; do not count documentation as engineering completion.
