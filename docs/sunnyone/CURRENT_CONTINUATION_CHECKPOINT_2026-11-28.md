

## 2026-11-29 live-state refresh and raw-word MM test plan

Read these two new records before the next engineering change:
- `docs/sunnyone/CONTINUATION_ADDENDUM_2026-11-29_STATE_REFRESH.md`
- `docs/sunnyone/MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`

- Live feature branch HEAD at start of this update: `a48545b414016d598e249bef4ca362c835648f50`; parent `e6208ce9d2d071ef149499ff125da9a9ee761892`. The subsequent commits in this continuation are documentation-only and are listed in the addendum; re-resolve HEAD before any source edit.
- Main independently resolved to `d84db55712aba0d40811d7762cb052f05d55b7e5`, unchanged and off-limits. Live compare at start: 1,249 ahead / 0 behind. GitHub reports the feature branch unprotected; that does not relax the explicit no-main-write rule.
- Added a detailed raw-eight-word MM test matrix, no-side-effect observability contract, boundary cases and isolated manual-only CI requirements. This is test design, not implemented pytest or RTL.
- MM guard remains OPEN. GALL must be an explicitly resolved target capability; do not infer it from WG>1 without proving the target invariant. Exact DRAM_BYTES is not uniformly propagated through simulation, board and ASIC tops; AW overflow is not equivalent to aperture validation.
- No RTL/test/workflow implementation changed and no tests ran. No new passing result is claimed. Existing evidence remains exact-SHA bounded in the 2026-11-29 fast-track audit.
- Do not rerun groups 3.1/3.2/4 solely for reassurance; do not restart cancelled run `45765362426`. Zero spend; no PPA retry or hardware purchase.
- Manufacturer handoff remains **NOT READY**.

Next sequence: freeze target parameters and aperture scope; implement raw-word tests plus cycle-level no-side-effect monitoring; add and manually dispatch the isolated exact-SHA workflow through an authorised actor; then implement the widened synthesizable R-stage guard. Follow with focused tests and a deliberately scoped final regression.
