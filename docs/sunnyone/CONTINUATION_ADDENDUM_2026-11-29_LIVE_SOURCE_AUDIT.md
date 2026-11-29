# SUNNYONE X — 2026-11-29 continuation: live-source and release-gate audit

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Live feature HEAD before this documentation update: `1561c866a6b102311b14aff32a939d3fbb336e3b`
Parent: `203c0249a2acd190782ce9a5c8cf2b77b9265e6b`
Main: `d84db55712aba0d40811d7762cb052f05d55b7e5` (unchanged; no writes)
Live compare: 1,255 commits ahead, 0 behind.
Status: read-only source/workflow audit plus documentation handoff; no RTL, tests or workflow implementation changed; no tests executed.

## 1. Live state and CI containment

- Re-resolved the feature branch using the repository's commit listing: HEAD `1561c866a6b102311b14aff32a939d3fbb336e3b`.
- Independently re-resolved `main`: `d84db55712aba0d40811d7762cb052f05d55b7e5`.
- GitHub compare reports 1,255 ahead / 0 behind. The feature branch remains the only permitted write target; main remains absolutely off-limits regardless of protection metadata.
- Actions collection reports 964 runs. Branch-scoped status queries returned 0 in-progress and 0 queued runs. No new workflow was dispatched. The connected GitHub tool surface has no workflow-dispatch operation.
- Preserve prior exact-SHA evidence from `CONTINUATION_ADDENDUM_2026-11-29_FAST_TRACK_AUDIT.md`; do not relabel historical results as tests on this documentation HEAD.

## 2. Current MM guard source facts rechecked

Current feature-branch source blobs:
- `rtl/seq/otpu_seq.sv`: blob `c8fbaf00f278edd883059cd9d1e4571780b7dd5e`.
- `rtl/top/otpu_slice.sv`: blob `92d0006245c8fd6878ead9e4f55cf676aee09b35`.
- `rtl/top/otpu_top.sv`: blob `bb41c9e69e2d15efddfc63b30c2d33cedca02499`.
- `rtl/asic/otpu_asic_top.sv`: blob `e7bafc437fa4a5a73c18ffbee8ae7aa0d764f480`.

Findings:
1. The current `otpu_seq` parameter header includes WG and general sequencer controls but does not declare the MM geometry/capability parameter set needed by the proposed synthesizable guard. The inspected header has no KT or SPLMM parameter. A direct source scan of the current module found no MM guard implementation.
2. The slice declares the needed geometry/capability sources, including MCOLS, ACT_BLOCKS, ACT_ROWS, FIFO_DEPTH, WG, KT and MXU_SPL. The current integration contract still needs explicit parameter propagation and target-level definitions before the sequencer interface can safely change.
3. The ASIC wrapper instantiates the slice and passes its current parameter map, including KT and MXU_SPL. The previously recorded census identified the slice's direct `u_seq` instance and the simulation/board/ASIC slice wrappers; that census is source-inspected, not a compiler-generated exhaustive AST proof.
4. Exact DRAM aperture is still not uniformly represented at the sequencer/slice boundary. AW overflow cannot be described as equivalent to DRAM_BYTES/DRAM_LOG2 aperture validation.
5. Existing MXU simulation-only command checks and scoreboard footprint generation are not a synthesizable reject-before-dispatch guard. A guard must reject the malformed raw MM instruction before any dispatch/prefetch/scale/TMEM/ACT side effect.

## 3. Required safe implementation order

Do not patch `rtl/seq/otpu_seq.sv` or `rtl/top/otpu_slice.sv` yet.

1. Freeze the target parameter contract: MCOLS, ACT_ROWS, ACT_BLOCKS, FIFO_DEPTH, WG/GALL policy, KT, SPLMM/SEQ_WC and the exact DRAM aperture policy. Do not infer GALL from WG without an explicit target invariant.
2. Finish the repository-wide `otpu_seq` instantiation/variant census and resolve the parameter path for simulation, board and ASIC wrappers.
3. Implement the raw eight-word MM tests and cycle-level observability for MXU start, port-B prefetch, port-A scale request, TMEM writes and ACT writes. Invalid commands must also prevent the following sentinel instruction from executing.
4. Add/review the dedicated manual-only, exact-SHA MM workflow without broad push fan-out or weakening existing CI.
5. Have an authorised GitHub actor dispatch the focused baseline tests at an exact SHA. Only after the baseline and monitor are trustworthy should the smallest synthesizable widened-arithmetic R-stage guard be implemented.
6. Run the focused MM suite first; then plan a separate, justified release regression. Preserve historical successful groups and exact skip/deselection accounting.

The normative contract and raw-word matrix remain the governing design/test references. Do not restore the withdrawn universal FIFO_DEPTH >= ACT_BLOCKS rule. Keep dynamic KT ACT-memory-content validation separate from static instruction-bit predicates.

## 4. Preserved constraints and honest status

- No RTL/test/workflow implementation changed and no tests were run in this continuation.
- No PPA retry, hardware purchase, licence, fabrication, packaging or lab spend.
- Do not rerun RTL groups 3.1/3.2/4 solely for reassurance; do not restart cancelled run 45765362426.
- Keep Track A full product separate from Track B optional demonstrator.
- Existing simulation evidence is substantial but exact-SHA bounded; it is not a single frozen release-candidate qualification.
- Manufacturer handoff remains **NOT READY**. MM guard, formal/SVA, CDC/RDC, lint/width closure, DFT, SRAM mapping, production host/memory interfaces, board fit and physical signoff remain open or partial.

Next continuation trigger remains: “Continue and complete the remaining tasks.” First re-resolve branch/main and Actions, then follow the ordered MM guard gate above.
