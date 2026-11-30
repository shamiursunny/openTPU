# MM pre-dispatch guard — MM-02 monitor implementation record

Date: 2026-12-01 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Scope: simulation-only MM side-effect monitor and parser

## Implemented on the feature branch

### RTL instrumentation

Added a `ifndef SYNTHESIS` monitor in `rtl/top/otpu_slice.sv`, enabled only by `+mmguard`. It adds no module ports and no synthesizable logic. The monitor counts:

- MXU starts: `ustart[U_MXU]`
- MXU releases: `urel`
- accepted MXU port-A requests: `mxu_areq && mxu_agnt`
- accepted MXU port-B requests: `mxu_breq && mxu_bgnt`
- accepted grouped port-W requests: `WG > 1 && mxu_pwreq && pw_rdy`
- actual granted MXU TMEM write lanes: `w_en[W_MXU]` after arbiter masking
- ACT quantizer data and scale writes: `act_we`, `asc_we`
- ACT LDA data and scale writes: `la_we`, `la_swe`
- returned grouped port-W beats: asserted lanes of `p_we[WG-1:0]`, counted in a separate `p_clk` process

The main-clock record is `MMGUARD`; the independent port-W return record is `MMGUARDW`. Each includes a schema version. The separate records intentionally preserve the port-W clock-domain distinction.

### Python parser and test integration

- `opentpu/rtlsim.py` parses `MMGUARD` into `stats["mm_guard"]` and `MMGUARDW` into `stats["mm_guard_w"]`.
- `tests/test_mm_guard_rtl.py` runs with `+mmguard`, requires one record of each type per configured slice, and asserts zero monitored effects before it checks the sequencer error and retirement count.

## Current validation run

Run `46497527319` was created for exact source SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`.

- Exact-SHA validation: passed.
- Python 3.12 setup: passed.
- Verilator 5.032 installation: passed.
- Project/test dependency installation: passed.
- MM test step: in progress at the time of this record.
- No test result is claimed until the run completes and its log/artifact is reviewed.

Run URL: https://github.com/shamiursunny/openTPU/actions/runs/46497527319

## CI trigger incident and containment

The two source commits that implemented this monitor/parser unexpectedly triggered existing broad workflows because their path filters include `rtl/top/otpu_slice.sv` and `opentpu/rtlsim.py`. This was contrary to the intended isolated MM-only execution.

Observed workflow fan-out includes runs `46497459473`, `46497459502`, `46497459556`, `46497459572`, `46497459641`, `46497459674`, `46497494350`, `46497494351`, `46497494388`, `46497494424`, and `46497494442`. Some were already completed, skipped or cancelled by repository-side workflow logic; others were queued or running when checked. The connected GitHub tools do not expose a cancel-run operation, so no claim is made that the assistant cancelled them. Do not trigger another broad run to reconfirm already passing groups.

Before any further source edits, review and repair workflow path filters / trigger policy so MM work cannot fan out into unrelated regressions. The isolated MM workflow itself is still narrowly scoped to its test and workflow paths. The manual-only versus scoped push-trigger deviation remains open for explicit project reconciliation.

## First validation result — run 46497527319

The exact-SHA run completed on source SHA `77e95ba5aae836e8f73a99bd3d62788ff2a75a21`.

- Verilator 5.032 compiled the instrumented RTL and executed the full focused test file.
- Result: **1 passed, 5 failed in 52.26 seconds**.
- The eight-word encoding test passed.
- All five malformed-MM simulations produced both `MMGUARD` and `MMGUARDW` records; parser cardinality checks passed for the single-slice configuration. This verifies the basic monitor/record/parser path for WG=1.
- Each malformed case failed the intended no-side-effect assertion. The recorded effects were:
  - `zero_n`: start=1, release=1; no accepted A/B request and no TMEM/ACT write.
  - `pair_int8`: start=1, release=1, B accepted=1, TMEM write lanes=1.
  - `rmax_columns_exceed_mcols_wg1`: start=1, release=1, A accepted=1, B accepted=1, TMEM write lanes=10.
  - `ascale_columns_exceed_mcols_wg1`: start=1, release=1, B accepted=1, TMEM write lanes=5.
  - `rsc_nvfp4`: start=1, release=1, A accepted=1, B accepted=1, TMEM write lanes=1.
- All five cases recorded zero ACT data/scale writes and zero LDA data/scale writes. All five recorded zero grouped port-W accepted requests and returned beats, but the configuration is WG=1, so this does **not** validate the WG>1 port-W path.
- Run: https://github.com/shamiursunny/openTPU/actions/runs/46497527319
- Artifact ID: `15414034710`; [download the run artifact](https://github.com/shamiursunny/openTPU/actions/runs/46497527319/artifacts/15414034710)

Interpretation: this is valuable pre-guard evidence that these malformed encodings reach MXU start/release, and four of the five also cause accepted memory requests and/or granted TMEM writes. The current pre-guard design therefore violates the desired reject-before-dispatch/no-side-effect behaviour for these cases. This is not a guard pass. It also demonstrates that the new monitor is compiling and producing parseable data for the WG=1 configuration.

## Limitations and remaining MM-02 work

This is an initial monitor implementation, not a completed proof:
- The monitor has not yet passed its first Verilator compile/run at this SHA.
- The two-domain `p_clk` counter and its dump timing need confirmation from the run log; the separate record must be present exactly once per slice.
- Counter reset/measurement-window behaviour must be validated against the actual reset/loader sequence.
- ACT write counters are aggregate isolated-test sentinels, not general attribution to a particular instruction.
- The tests still lack a legal MM positive control, a state-effect sentinel, comprehensive one-fault-at-a-time raw encodings, and the full frozen matrix.
- Back-pressure-specific tests remain open.
- The current sequencer-only pre-guard baseline is not an authorised MM-04 closure.

## Safety

No synthesizable guard logic was changed. Protected `main` remains untouched. Historical RTL groups 3.1/3.2/4 and cancelled run `45765362426` must not be rerun merely for reassurance. Manufacturer handoff remains **NOT READY**.
