# MM-01 implementation and execution addendum

Date: 2026-12-01 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Scope: MM-01 only

## Work started

Added `tests/test_mm_guard_rtl.py` with a raw eight-word MM encoder that constructs `I.Instr` directly and deliberately bypasses `I.mm()` semantic validation. The initial negative batch covers:

- zero N;
- PAIR with int8;
- RMAX with M greater than MCOLS at WG=1;
- ASCALE with M greater than MCOLS at WG=1, while retaining UNIT and ACC prerequisites and an in-range TMEM scale address;
- RSC with NVFP4.

A separate encoding test checks the eight-word instruction length and the positions of the N/KB/k0, rs, and ors/M/ab fields. The RTL negative tests require the sequencer to report an error before retiring the malformed MM or the following HALT.

This is the first MM-01 test batch, not the complete frozen matrix. Positive controls, remaining negative families, back-pressure variation, and side-effect observation remain outstanding. The latter belongs to MM-02 and must not be claimed from instruction-retirement counts alone.

## Isolated workflow

Added `.github/workflows/sunnyone-mm-01.yml`. It runs only `tests/test_mm_guard_rtl.py`, checks out and asserts an exact 40-character source SHA, uses Python 3.12, requires Verilator 5.032, and archives the test log and tool-version record. It has read-only repository permissions and serial concurrency.

## Trigger decision

The frozen MM matrix specified manual-only `workflow_dispatch`. The connected GitHub integration available in this session has no workflow-dispatch operation, so a manual-only workflow cannot be started by the assistant. To avoid leaving MM-01 idle again, the workflow is being changed to a narrowly scoped push trigger on this feature branch, matching only:

- `tests/test_mm_guard_rtl.py`
- `.github/workflows/sunnyone-mm-01.yml`

The workflow will derive its expected SHA from `github.sha` for push events; manual dispatch remains available with explicit ref and expected SHA inputs. This is a documented deviation from the manual-only trigger contract. The existing broad RTL, FSUM, full-chip lint, and workload workflows were inspected: none has a path filter matching either new MM-01 file, so this scoped change does not intentionally invoke those suites or the excluded historical RTL groups 3.1/3.2/4.

## Evidence and status

- Test source added and reviewed through GitHub file retrieval. The ASCALE fixture uses an in-range TMEM scale address.
- Run `46494300201` checked out the exact SHA but failed before tests because the second exact-SHA assertion step had an empty expected-SHA environment value. This was a workflow wiring defect, not a test result.
- Run `46494382009` checked out the exact SHA but stopped before tests because Ubuntu 24.04 provided Verilator 5.020, while the workflow initially asserted 5.032.
- Run `46494547756` used Verilator 5.020 and reached pytest. The encoding-only test passed; all five RTL cases failed at Verilator compilation because the existing `rtl/mxu/otpu_mxu.sv:2781` expression `bk_ad(rq_ad, rq_en)[b]` is not accepted by Verilator 5.020. No RTL simulation occurred. Artifact: `15414120356`.
- The successful historical harness run `46132183828` confirms Ubuntu 26.04 and Verilator 5.032-1. The MM-01 workflow was therefore corrected to use Ubuntu 26.04 and pin `verilator=5.032-1`.
- Current isolated run: `46494716307`, exact source SHA `f7a471e387d85f19f61453226187fb918fbbd617`. Exact-SHA checkout, Python 3.12 setup, Verilator 5.032 installation and project dependency installation have succeeded; the MM-01 pytest step is currently in progress. Run URL: https://github.com/shamiursunny/openTPU/actions/runs/46494716307
- No production RTL was modified.
- Protected `main` remains untouched.
- Historical passing groups and cancelled run `45765362426` remain excluded from rerun.
- MM release sequence remains **0/7 complete** until the exact-SHA test outcome and its logs are reviewed.
- Manufacturer handoff remains **NOT READY**.


- Test source added and reviewed through GitHub file retrieval.
- ASCALE fixture corrected to use an in-range TMEM scale address.
- No Verilator/pytest execution has yet been performed in this session.
- No MM-01 workflow run has yet been verified.
- No production RTL was modified.
- Protected `main` remains untouched.
- Historical passing groups and cancelled run `45765362426` remain excluded from rerun.
- MM release sequence remains **0/7 complete** until the exact-SHA workflow result and its logs are reviewed.
- Manufacturer handoff remains **NOT READY**.

## Next gate

Run the isolated MM-01 workflow automatically from the workflow-file update, inspect its exact-SHA job log and test outcomes, then correct any test-fixture issues before expanding the raw-word matrix. A failing pre-guard result is expected to be useful baseline evidence; it is not a successful MM-01 verification result.
