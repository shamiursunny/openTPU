# MM-01 state-changing sentinel — focused test design

Date: 2026-12-03 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Branch: `sunnyone/commercial-profitability-architecture-2026-11-23`

## Purpose

The current helper checks `stats["instructions"] == [0]`, but the frozen MM contract explicitly requires evidence that the instruction after a malformed MM did not execute. Add an observable, deterministic state-changing instruction after the malformed MM; do not treat instruction count alone as the sentinel.

## Source-verified ISA mechanism

- `opentpu/isa.py` defines `ld(dram, tmem, nwords)` as a DMA load from DRAM into TMEM.
- `opentpu/rtlsim.py::run` returns `(drams, tmems, stats)`; TMEM images are `numpy.uint32` arrays.
- Existing tests use `I.ld(xa, ta, x.size)`, where `x.size` is the number of 32-bit words loaded.
- Therefore a valid sentinel can load one nonzero 32-bit marker from a reserved DRAM image offset into a reserved TMEM word after the malformed MM.

## Proposed isolated test shape

1. Start from the existing cold-reset one-slice raw-word test.
2. Reserve a DRAM source offset that does not overlap the malformed MM's weight/scale address ranges; populate one 32-bit word there with a distinctive marker, e.g. `0xC0FFEE42`.
3. Reserve a TMEM destination word that no prior instruction writes; initialise the corresponding image/TMEM location to zero.
4. Execute program: `[malformed_raw_mm, I.ld(marker_dram_byte_offset, marker_tmem_word, 1), I.halt()]`.
5. After `rtlsim.run`, assert the sentinel TMEM word remains zero, the MM error is reported, and the full MMGUARD/MMGUARDW side-effect checks pass.
6. Add a separate sentinel-control test with the malformed MM removed (or a legal no-op prefix) to prove the same `I.ld` changes that TMEM word to the marker. This prevents a broken sentinel setup from passing vacuously.

## Interpretation safeguards

- The positive sentinel control is mandatory: without it, an unchanged TMEM word does not prove the post-MM instruction was suppressed.
- Preserve the sentinel source/destination outside all MM footprints and confirm the raw MM test's addresses cannot overlap them.
- Keep the sentinel test one-fault-at-a-time; do not use a malformed MM whose downstream behaviour independently prevents later execution as the sole proof of the R-stage guard.
- Keep the existing per-cycle/aggregate no-side-effect evidence; the sentinel is an additional independent check, not a replacement.
- If the sequencer's dispatch window can accept the following LD before a downstream MM failure, the sentinel is especially useful. The intended post-guard behavior is that the malformed MM is rejected in R-stage and the following LD is never dispatched.
- Confirm actual output TMEM indexing and image byte placement in a focused run before freezing expected values.

## Execution status

This is a design-only note. No test source, RTL or workflow was changed; no tests were run. Implement only when a supported local/CI Verilator execution path is available, then validate the sentinel positive control first. MM-01 remains OPEN and formal MM completion remains 0/7. Protected main remains untouched; manufacturer handoff remains NOT READY.
