# SUNNYONE X — 2026-11-29 live-state refresh and next-gate review

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Live branch HEAD at start of this update: `a48545b414016d598e249bef4ca362c835648f50`
Parent: `e6208ce9d2d071ef149499ff125da9a9ee761892`
Protected project main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`
Compare at start: 1,249 commits ahead, 0 behind.
Status: documentation/test-plan update only; no RTL/test/workflow implementation changed; no tests executed; manufacturer handoff NOT READY.

## 1. Live ref validation

- Resolved the feature branch directly through GitHub's branch endpoint: HEAD `a48545b414016d598e249bef4ca362c835648f50`.
- Resolved `main` independently: `d84db55712aba0d40811d7762cb052f05d55b7e5`; unchanged from the protected baseline recorded in the project.
- GitHub reports the feature branch itself as unprotected. This does not change the user's no-write rule for `main`; all writes in this continuation are explicitly scoped to the feature branch.
- Live compare: 1,249 ahead, 0 behind. The previous checkpoint's 1,248/1,240 values are stale and are superseded by this direct ref resolution.
- The branch's latest commit is a documentation-only continuation pointer refresh. No implementation SHA is claimed as newly tested.

## 2. What was actually completed in this continuation

- Re-read the governing current checkpoint, fast-track audit, MM normative contract, integration census, master execution plan, project tracker and manufacturer readiness matrix.
- Revalidated the exact current branch and main refs.
- Converted the normative MM guard into a detailed raw-eight-word verification matrix and isolated manual-CI contract at `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`.
- This is a design/test-plan artefact only. No pytest tests, SystemVerilog assertions, workflow file or RTL guard were implemented. No new test result is claimed.

## 3. MM guard technical findings carried forward

- One direct `otpu_seq` instance was source-inspected at `rtl/top/otpu_slice.sv:u_seq`; the slice is integrated by simulation, ASIC and board paths. This is a source-inspected census, not compiler-AST proof of every SystemVerilog instantiation.
- `otpu_seq` currently lacks the resolved MM geometry/capability parameters needed for the normative checks; the slice has these parameters and passes a different subset to the MXU.
- The raw-word matrix requires explicit no-side-effect observation: no MXU start/release, port-B prefetch, port-A scale request, TMEM write or ACT write, including back-pressure and sentinel-following-instruction cases.
- GALL must be a resolved target capability. Do not silently infer it from WG>1 without proving the target-level invariant.
- Exact DRAM_BYTES is not uniformly available at the slice/sequencer boundary across simulation, board and ASIC integration. AW overflow and physical aperture checking are distinct. Freeze whether v1 guard excludes exact aperture validation or propagate an explicit target-correct DRAM_BYTES before claiming simulator parity.
- The test matrix preserves the command-specific FIFO residency rules and explicitly forbids the withdrawn universal `FIFO_DEPTH >= ACT_BLOCKS` predicate.
- SPL, KT, grouped formats, PAIR, RMAX/ASCALE, ACT bounds, widened arithmetic and exclusive-end DRAM boundary tests are enumerated in the new matrix.

## 4. CI state and limitations

- Existing successful workflow evidence remains historical and exact-SHA bounded as recorded in `CONTINUATION_ADDENDUM_2026-11-29_FAST_TRACK_AUDIT.md`.
- The Actions collection contains 939 historical runs; the latest relevant workload harness remains run `46132183828`, source `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b`, 47 passed.
- No new test was launched in this continuation. The connected GitHub tool surface supports inspection and selected rerun operations but does not expose workflow dispatch.
- The manual-only MM workflow can be authored, but an authorised GitHub actor must dispatch it at an exact SHA. Do not make an untested sequencer/slice edit that fans out to broad push workflows.
- Preserve the historical no-rerun rule for groups 3.1/3.2/4 and cancelled run 45765362426.

## 5. Remaining ordered tasks

1. Review/freeze the target-level parameter contract: MCOLS, ACT_ROWS, ACT_BLOCKS, FIFO_DEPTH, WG, GALL, KT, SPLMM/SEQ_WC and exact DRAM aperture scope.
2. Implement the raw-word MM pytest module and a narrow cycle-level monitor for all no-side-effect observables.
3. Add the dedicated manual-only exact-SHA workflow; have an authorised actor dispatch it and preserve evidence.
4. Implement the synthesizable R-stage guard with widened arithmetic and one well-defined error/halt path.
5. Run focused MM positive/negative tests, including legal equality and one-past boundaries, then plan a justified final regression.
6. Close semantic lint/width/latch/UNOPTFLAT warnings, formal/SVA, CDC/RDC, DFT and SRAM technology mapping.
7. Complete production PCIe/SerDes, DMA/IOMMU, DDR controller/PHY/training/ECC, host driver/runtime and board fit.
8. Obtain manufacturer-specific PDK/macro/physical-design/STA/DRC/LVS/IR/EM/thermal/reliability evidence; these cannot be completed by software simulation alone.
9. Finish reproducible software/model/workload/quality and commercial evidence, with every metric labelled measured, simulated, quoted, inferred or assumed.
10. Keep Track A full product separate from optional Track B ready-board demonstrator. Existing VCU118, Icicle Kit and conditional VPK180 shortlist is not a verified compatible pair or purchase approval.

## 6. Controls and decision

- Feature branch only; main remains untouched.
- Zero spend; no PPA retry, hardware purchase, fabrication, package, licence or lab test.
- Preserve all previous successful evidence and exact source SHAs; no duplicate reassurance runs.
- No claim that the new test matrix is executed or that the MM guard is implemented.
- Manufacturer handoff remains **NOT READY**.
- Next chat trigger remains: “Continue and complete the remaining tasks”. First re-resolve live branch/main refs and read this addendum plus the raw-word test matrix.
