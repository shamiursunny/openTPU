

## 2026-11-29 live-state and MM test-plan refresh

**Status remains NOT READY.** New records: `CONTINUATION_ADDENDUM_2026-11-29_STATE_REFRESH.md` and `MM_PRE_DISPATCH_GUARD_RAW_WORD_TEST_MATRIX_2026-11-29.md`.

- Branch HEAD at start of the update: `a48545b414016d598e249bef4ca362c835648f50`; main remains `d84db55712aba0d40811d7762cb052f05d55b7e5` and was not modified. The feature branch itself is reported unprotected; user no-main-write rule remains absolute.
- MM guard remains an OPEN critical release blocker. The new matrix defines raw eight-word positive/negative cases, exact legal-boundary/one-past checks, back-pressure behaviour, sentinel non-execution, and cycle-level proof of no MXU start, port-A/port-B request, TMEM write or ACT write.
- No implementation or test execution is claimed. The matrix is a plan awaiting testbench and workflow implementation.
- GALL target capability and exact DRAM_BYTES propagation remain design decisions. Do not infer GALL solely from WG>1 without target proof; do not equate AW overflow with configured physical DRAM aperture.
- CI dispatch remains a manual authorised-actor requirement; connected tools cannot dispatch the manual workflow. Broad existing CI must not be weakened to avoid fan-out.
- All previous successful evidence is retained without duplicate reassurance runs. No rerun of groups 3.1/3.2/4 solely for reassurance; cancelled run `45765362426` remains cancelled.
- Zero spend. No PPA retry, hardware order, licence, fabrication, packaging or lab work without explicit approval.

Manufacturer release gate cannot be promoted until the MM guard, isolated exact-SHA test evidence, lint/formal/CDC/DFT/memory mapping, production interface, physical implementation and silicon validation gates are closed with evidence.
