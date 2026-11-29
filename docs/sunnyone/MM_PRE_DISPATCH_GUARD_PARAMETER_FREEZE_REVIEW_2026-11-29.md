# SUNNYONE MM guard — parameter freeze and RTL parity review

Date: 2026-11-29 (Asia/Dhaka)
Repository: `shamiursunny/openTPU`
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`
Reviewed feature HEAD: `c52316a3db3eb6e734a42c23062d866e0da3c74f`
Status: source-backed parameter decisions and RTL/simulator parity findings; no RTL/test/workflow edits; no tests executed.

## 1. Parameter decisions now supported by source

### GALL

- `opentpu/target.py` declares GALL a derived target field: its module-level documentation says GALL is WG>1, and `config()` uses `a.setdefault("GALL", a["WG"] > 1)` (lines 461–471 at the reviewed source).
- `rtl/mxu/otpu_mxu.sv` defines `localparam bit GA = (WG > 1)` (line 261); its GALL assertions and datapath mode use GA.
- Therefore the production target invariant is **GALL = (WG > 1)**. Do not add a redundant GALL sequencer parameter for standard target builds. Keep any simulator-only override explicitly outside the supported hardware target contract; the generic Config override is not evidence of a separate hardware mode.
- The sequencer guard can use the already-present WG parameter to derive grouped mode.

### SPLMM

- `opentpu/target.py` rejects SPLMM unless `SEQ_WC && WG > 1` (lines 336–338), and the board parameter generation maps SPLMM to `MXU_SPL` (line 692).
- `otpu_slice` exposes `MXU_SPL` and passes `.SPL(MXU_SPL != 0)` to the MXU; the MXU defines `SPE = SPL && GA` (MXU lines 150 and 271).
- For sequencer admission, the resolved capability is therefore target SPLMM, not merely the existence of the MXU SPL datapath. The supported-target invariant is `MXU_SPL != 0 && WAITC && WG > 1` (confirm the exact slice WAITC-to-sequencer parameter name during implementation).
- The target's SPLMM prerequisite is source-verified; no hard-coded feature assumption is permitted.

### FIFO residency

The current MXU source now resolves the two FIFO predicates directly (simulation-only assertions under `ifndef SYNTHESIS`, lines 308–328):
1. Natural/non-grouped replay: only when `M > MCOLS`; int8 requires `KB <= DEPTH`, packed 4-bit requires `ceil(KB/2) <= DEPTH`.
2. Grouped replay: only when `WG > 1`, grouped command, and `M > 1`; requires `KB <= DEPTH`.
3. No universal `FIFO_DEPTH >= ACT_BLOCKS` rule exists in the inspected RTL. Do not add it.

These source assertions are simulation checks, not a synthesizable sequencer admission guard. They also fatal at MXU start, after dispatch, which is too late for the required pre-dispatch rejection contract.

## 2. Confirmed simulator/RTL parity gaps the guard must close

The ISA simulator `opentpu/isasim.py::_mm` checks the following before doing MM work:
- `N != 0`, `KB != 0`, legal ACT row and block ranges;
- `M <= MCOLS` for RMAX or ASCALE regardless of WG;
- PAIR is 4-bit only, has even k0, and obeys its column bound;
- RSC is not NVFP4;
- ASCALE requires UNIT and ACC;
- correct grouped mode, target GALL, grouped alignment, KT and SPL rules;
- target FIFO replay bounds;
- D-byte alignment and configured DRAM exclusive-end range.

The current MXU simulation assertions are incomplete as a replacement:
- PAIR's 2*M check is conditioned on 4-bit format; no corresponding assertion rejects PAIR with W8.
- RMAX/ASCALE's M<=MCOLS assertion is conditioned on GA (WG>1), while the ISA simulator applies it for WG=1 too.
- These are examples of why a simulator-only MXU assertion or a late MXU fatal is not an acceptable substitute for the sequencer guard.

The sequencer source already has a synthesizable FSUM pre-dispatch rejection path, but the reviewed `otpu_seq` parameter header does not yet expose the MM-specific MCOLS, ACT_ROWS, ACT_BLOCKS, FIFO_DEPTH, KT and SPLMM inputs needed for the full MM predicate set. The slice has the corresponding target geometry/capability values, so explicit parameter wiring is required.

## 3. DRAM aperture remains a separate unresolved integration item

- `otpu_board.sv` has `DRAM_LOG2` and validates it against AW; the board's memory address geometry is therefore known there.
- `otpu_slice.sv` exposes AW but not a DRAM_LOG2/DRAM_BYTES parameter.
- `otpu_top.sv` uses `DRAM_WORDS` for the simulation DRAM, but no unified aperture parameter currently reaches the sequencer through the slice.
- `otpu_asic_top.sv` does not expose the same exact aperture parameter in the inspected interface.
- Thus AW overflow can be guarded in the sequencer, but it is not equal to configured DRAM aperture validation. Exact DRAM end checking must either be explicitly deferred from phase-1 hardware guard with a documented limitation, or be implemented only after a target-correct aperture parameter is propagated through every supported integration. Do not claim full simulator parity until then.

## 4. Phase-1 parameter interface proposal (not yet implemented)

The smallest source-supported parameter set to pass from `otpu_slice` into its sole `u_seq` instance is:
- `MCOLS`, `ACT_ROWS`, `ACT_BLOCKS`, `FIFO_DEPTH`;
- `KT` (already a slice target parameter);
- `SPLMM_EN`, derived from the actual target SPLMM setting and its WAITC/WG prerequisites, not from MXU_SPL alone.

Derive `GALL_EN = (WG > 1)` from the existing WG parameter. Do not duplicate GALL as an independent input. Retain `AW` for widened overflow checking. Keep exact DRAM_BYTES/aperture parity as a separately tracked integration blocker unless the parameter is propagated consistently.

Before editing RTL, verify the exact `otpu_slice` `u_seq` parameter map and all top-level slice parameter paths against the live branch again.

## 5. Required next actions

1. Review this parameter decision with the existing normative contract and reconcile its GALL wording.
2. Add raw-word tests for the parity gaps (at minimum PAIR+W8 and WG=1 RMAX/ASCALE M>MCOLS) plus universal bounds.
3. Add cycle-level test-only monitors for MXU start, DRAM A/B requests, TMEM writes and ACT writes; the current `rtlsim.run` error/instruction counters alone do not prove the full no-side-effect contract.
4. Add a manual-only exact-SHA focused workflow, with tool versions pinned or explicit limitations documented, and obtain an authorised dispatch.
5. Only then implement the widened synthesizable R-stage guard and run focused tests.
6. Treat exact DRAM aperture as a separate release gate unless a complete target parameter path is implemented.

## 6. Safety and evidence

- No RTL, test or workflow source was changed; no tests were run.
- No new pass/fail claim is made.
- Main remains off-limits; no PPA retry or spending; preserve historical successful RTL groups and the cancelled run exclusion.
- Manufacturer handoff remains **NOT READY**.
