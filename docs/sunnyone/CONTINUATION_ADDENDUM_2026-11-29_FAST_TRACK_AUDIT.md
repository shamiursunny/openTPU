# SUNNYONE X — 2026-11-29 fast-track workflow audit

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Live branch HEAD at audit: `d315f69bc83875120037c15a88de020f5c204d55`
Main baseline: `d84db55712aba0d40811d7762cb052f05d55b7e5`
Status: workflow audit completed; no RTL/test/workflow source changed; manufacturer handoff remains **NOT READY**.

## 1. Live Git state

- GitHub branch ref independently resolves to `d315f69bc83875120037c15a88de020f5c204d55`.
- Main ref independently resolves to `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- Compare: 1,240 commits ahead, 0 behind; merge base is main.
- The 56-commit interval from the last workload-harness tested source `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b` to current HEAD contains documentation-only changes (including `docs/isa.md` and SUNNYONE continuation/plan files); no RTL, Python implementation, test or workflow file changed in that interval. Thus the recorded code-test results below remain applicable to the unchanged executable source scope, but they are not new runs on the documentation HEAD.
- The branch-protection endpoint returned HTTP 403 (resource not accessible by integration). Do not infer current protection metadata. Main remains strictly off-limits regardless.

## 2. Actions state re-polled

- Queried the active feature branch's Actions run collection: 939 total historical runs.
- Separate status queries returned 0 queued, 0 in-progress, 0 waiting and 0 requested runs.
- No new run was dispatched. The connected GitHub action surface exposes run inspection and rerun operations, but no workflow-dispatch operation. Do not claim a new workflow execution or attempt to rerun successful jobs merely to create activity.
- Historical failed/cancelled runs remain recorded as such; they are not converted into passes.

## 3. Verified workflow evidence retained

| Workflow/run | Exact tested source | Verified result | Scope / limitation |
|---|---|---|---|
| Workload trace/correlation harness `46132183828`, job `140939555937` | `3cc1ec1d0aaee797022cc355e68e8451a13c4e6b` | **47 passed**, 52.079 s | Deterministic W1/W2/W3, event ordering, trace validation, trace correlation and adapter unit tests. Not calibrated hardware performance. |
| W1/W2/W3 fixture workflow `46090474983`, job `140809944012` | `28704f25f87179e5653188bf0cc40f43ee681168` | **37 passed**, 0.557 s | Fixture/schema/determinism tests only; not RTL execution or performance calibration. |
| Resource-event model harness `46081103514` | `0ab52a61659a4746eb3375d7e5f146f3fbf192ae` | **34 passed** | Separate exact-SHA evidence. |
| Focused VPU/FSUM `46053471843`, job `140690259477` | `40ce5cbd6f615215fbb8b7ee21b04aa541f451b6` | **31 VPU tests + 11 selected FSUM RTL tests passed**; 219 deselected in the FSUM selection | Does not close MXU MM command bounds or formal verification. |
| Software/ISA matrix `46053311585`, attempt 3 | `05879ea34eafc2559c54722c6c940b2acb9ac3ee` | **15/15 jobs SUCCESS**; WAITC module 268 passed, 2 skipped | The optional skips remain skips; this does not prove RTL/MM guard correctness. |
| Board-functional `46053311399` | `05879ea34eafc2559c54722c6c940b2acb9ac3ee` | **198 passed, 8 skipped, 1 deselected** | Skips/deselection retained; not physical FPGA or silicon validation. |
| Qwen real-checkpoint `46053311477` | `05879ea34eafc2559c54722c6c940b2acb9ac3ee` | **6 real-checkpoint RTL cases + 8 tiny board-model cases passed** | Does not demonstrate fine-tuning, physical performance or production deployment. |
| RTL-tail `46053311551`, subsystem/memory `46053311328`, reset audit `46053311560`, ASIC config `46053311358` | `05879ea34eafc2559c54722c6c940b2acb9ac3ee` | Workflow summaries SUCCESS | Preserve each workflow's original selection and skips; not a complete release qualification. |
| Full-chip lint `46053311384` | `05879ea34eafc2559c54722c6c940b2acb9ac3ee` | Completed successfully with warnings | 52 WIDTHEXPAND, 7 WIDTHTRUNC, 7 LATCH diagnostics and 3 UNOPTFLAT remain in the recorded inventory; successful lint completion is not warning closure. |
| Isolated STREAM software `46037445046`, job `140636330408` | `5ef0c28bdbbb1e8b2b7219b5d37d24e0d6d8a942` | **46 passed** | Only `tests/test_stream.py`; other software modules were not rerun. |

The above is a preserved evidence ledger, not a claim that every repository test has run on one frozen release candidate. The full final release regression remains pending after the outstanding RTL guard and other release blockers are resolved.

## 4. Critical unresolved engineering blocker — MM pre-dispatch guard

The latest normative contract is `docs/sunnyone/MM_PRE_DISPATCH_GUARD_NORMATIVE_CONTRACT_2026-11-28.md` (created in commit `d315f69bc83875120037c15a88de020f5c204d55`).

Current source facts re-confirmed:
- `otpu_seq` exposes WG but does not receive the full resolved MM geometry/capability set required by the guard.
- The reviewed `otpu_slice` instance `u_seq` passes WG, but not MCOLS, effective ACT_ROWS, ACT_BLOCKS, FIFO_DEPTH, KT or SPLMM capability.
- MXU command-shape checks are simulation-only; they do not provide synthesizable reject-before-dispatch protection.
- The guard must use widened arithmetic, reject invalid raw MM words before dispatch and prove no DRAM prefetch, TMEM write or ACT write occurs.
- Do not add the withdrawn universal `FIFO_DEPTH >= ACT_BLOCKS` rule. FIFO admission is command-dependent and must follow the normative contract.
- The repository-wide sequencer-instantiation census and resolved target/variant propagation audit remain required before changing the module interface.
- The connected GitHub tools do not provide workflow dispatch. A dedicated MM-guard workflow/test route must be prepared and verified without weakening existing broad CI or silently duplicating successful suites. Do not push an untested sequencer/slice change into the broad feature-branch workflow.

## 5. Remaining release work

1. Finish repository-wide `otpu_seq` instantiation and target/variant parameter census.
2. Finalise raw-word MM positive/negative tests, including no-side-effect assertions and boundary equality/one-past cases.
3. Establish isolated exact-SHA MM-guard CI; only then implement the synthesizable R-stage guard.
4. Close remaining semantic width/bounds warnings and prove the unresolved combinational paths.
5. Expand formal/SVA and CDC/RDC evidence.
6. Define DFT/test-access and map SRAM/TMEM/IMEM to actual technology macros.
7. Complete production host/PCIe/SerDes, DMA/IOMMU and DDR controller/PHY/training/ECC interface contracts.
8. Resolve routed physical implementation, timing, power, thermal and reliability through a named technology flow or manufacturer.
9. Complete source/licence/SBOM, software API/driver/runtime and manufacturer dossier.
10. Keep Track A full product separate from optional Track B demonstrator. Prototype board shortlist remains VCU118 + PolarFire SoC Icicle Kit, with VPK180 as a conditional larger-FPGA alternative; no pair compatibility or purchase is approved.

## 6. Controls and conclusion

- Main SHA unchanged and off-limits.
- Zero spend; no PPA retry, hardware order, fabrication, package, licence or lab test.
- Do not restart cancelled run `45765362426`.
- Do not rerun historical RTL groups 3.1, 3.2 or 4 solely for reassurance. A final regression after relevant source changes is a distinct release gate and must be planned deliberately.
- No RTL/test/workflow source was changed and no new tests were run in this audit.
- Manufacturer handoff remains **NOT READY**. The project can truthfully report substantial simulation evidence, not a fully simulation-qualified release candidate yet.
