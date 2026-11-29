# SUNNYONE / openTPU — FPGA platform reuse and prototype route

Date: 2026-11-30 (Asia/Dhaka)  
Repository: `shamiursunny/openTPU`  
Working branch: `sunnyone/commercial-profitability-architecture-2026-11-23`  
Status: source/documentation review; no new synthesis, board test, RTL change or purchase performed.

## Executive decision

Do not select or purchase a new FPGA board yet. The repository already contains two established FPGA platform integrations:

1. **Inspur YPCB-00338 / Kintex-7 XC7K480T** — the strongest evidence-backed reuse path. The repository documents a production image, actual card operation, two DDR3 channels, PCIe Gen2 x8 and model execution. Its target file is `targets/ypcb-00338.toml`.
2. **BCU1525 / Virtex UltraScale+ VU9P** — a higher-capacity path with documented one-slice WG8 and multi-slice/card variants. The repository contains a board build, DDR4 MIG integration, PCIe Gen3 x16, and reported on-card model runs. Its principal WG8 target is `targets/bcu1525-wg.toml`.

These are not hypothetical platform suggestions. They are existing project integrations described in the source tree. However, the claims are bounded to the documented board/build revisions and do not establish that a current feature-branch source snapshot has been freshly synthesized, programmed or re-qualified.

The YPCB-00338 is the preferred **reuse/bring-up baseline** where the exact card is already available. The BCU1525 is a higher-resource alternative only if a compatible card, required DDR4 UDIMMs, cooling, host and licensed Vivado environment are already accessible. Do not buy either card as a first step.

## Source evidence inspected

| Source | Evidence established | Limitation |
|---|---|---|
| `README.md` | Describes real-model operation on YPCB-00338 and BCU1525, with bit-exact simulator comparison claims | README summary; not a fresh test report for this branch head |
| `docs/board.md` | YPCB-00338 build architecture, Kintex-7 part, LiteDRAM DDR3, XDMA/PCIe, build and timing/resource history | Reports are tied to historical build/source revisions; power estimates explicitly low confidence |
| `targets/ypcb-00338.toml` | Exact platform target: XC7K480T, D=128, MCOLS=4 default, two DDR3 channels, PCIe Gen2 x8, 133.33 MHz target | Configuration declaration is not a current synthesis result |
| `boards/ypcb-00338/` (documented by `docs/board.md`) | Existing board constraints, Vivado Tcl, LiteDRAM core, build/program scripts and self-test | Requires compatible physical card and Vivado device entitlement |
| `boards/bcu1525/README.md` | Build and bring-up instructions, four DDR4 UDIMMs, cooling, Linux XDMA host and JTAG | BCU1525/VCU1525 board identity and DIMM compatibility need physical verification |
| `targets/bcu1525-wg.toml` | VU9P, WG=8, 8 virtual channels, 32 GiB address space, DDR4 MIG, PCIe Gen3 x16 | Target file does not prove a particular available board is correctly populated or operational |
| `docs/bcu1525_wg.md` | Reports 150 MHz build and real-weight model runs on card, with bit-exact simulator comparison | Historical result; timing margins are documented as small |
| `docs/targets.md` | Describes target-derived source lists, technology families, target parameters and target build model | New target would still need its own verified board flow and tests |
| `docs/tourney.md` and root `Makefile` | Yosys + slang XC7 synthesis evaluation and remote Vivado implementation/timing evaluation exist | Yosys fmax is a ranking estimate, not timing sign-off; remote Vivado depends on build-host access |

## Platform decision

### Route A — reuse YPCB-00338

Choose this first if an existing YPCB-00338 card is available through the user, a collaborator, a lab or a manufacturer.

- Existing supported target and board-specific RTL/build flow.
- Kintex-7 XC7K480T, two DDR3 channels, PCIe Gen2 x8.
- Default target is one slice, D=128, MCOLS=4, 8 VPU lanes, 64K-word TMEM, 4 GiB DRAM aperture.
- The board documentation records historical resource/timing reports and a production image at 133.33 MHz.
- Critical cost constraint: the documentation states Vivado 2026.1 needs a licence covering XC7K480T; the free edition does not include this device. It describes a 30-day evaluation licence, not a permanent no-cost build entitlement.

This is the lowest-risk engineering reuse route, not necessarily the lowest-cost route if no card or Vivado access exists.

### Route B — reuse BCU1525 / VU9P

Consider only if the card and supporting equipment are already accessible.

- Larger UltraScale+ VU9P fabric, four DDR4 DIMM slots, PCIe Gen3 x16.
- WG8 target uses four DDR4-2400 UDIMMs, 8 virtual memory channels and a 32 GiB address aperture.
- Documented build needs Vivado with VU9P entitlement, a host with at least 32 GB RAM, four compatible UDIMMs, cooling/fan, Linux XDMA and JTAG access.
- Board README says one-slice routing peaks around 21.6 GB RAM and takes about 1 h 50 min.
- The 150 MHz timing closure has small reported margins; treat timing as configuration-specific.
- Board documentation explicitly distinguishes BCU1525 hardware details from VCU1525 reference data; physical board identity, DIMMs and cooling must be verified before relying on assumptions.

This is a stronger high-capacity prototype route, but it has a substantial infrastructure and licensing burden.

### Route C — new FPGA family (Versal, Alveo, Lattice or other)

Do not adopt a new family until there is a clear need. A new family requires a new target, technology mapping, board top, memory/host interfaces, constraints, build flow, and full target-specific regression. An AMD Versal or Alveo card is not automatically compatible just because it has more advertised compute or memory resources.

## Important separation: accelerator versus host CPU

The FPGA implements the accelerator datapath and control RTL. A board's embedded Arm/RISC-V processor, if present, is a host/control resource; it does not automatically implement or replace the accelerator RTL. The current documented openTPU board architecture uses a host PC over PCIe and board-specific control/memory logic. Do not add an on-chip RISC-V CPU to the architecture unless a separate product requirement and evidence justify it.

## Work required before manufacturer handoff

1. Reconfirm the active feature-branch HEAD and verify that board source lists, target files, constraints and generated IP all correspond to the intended current source revision.
2. Obtain exact current-HEAD build evidence for the selected existing target, or have a manufacturer/lab run the pinned flow and return logs, resource reports and timing reports.
3. Reconcile the MM pre-dispatch guard contract with all target wrappers. The current sequencer instantiation is missing geometry/capability parameter propagation identified in the MM guard census.
4. Complete the raw-word malformed-MM tests and simulation-only accepted-handshake side-effect monitor before adding the synthesizable guard.
5. Establish target-specific synthesis and implementation reports: LUT/FF/DSP/BRAM/URAM, WNS/WHS, clock domains, CDC, DRC, memory interface calibration and thermal limits.
6. Separate existing historical board results from new current-revision verification. Do not re-run previously accepted RTL groups merely for reassurance.
7. Prepare manufacturer questions covering board access, exact FPGA/part, tool licence, memory devices, cooling, build-host resources, test access, IP ownership and any costs.

## No-spend and evidence rules

- No board, DIMM, licence, cloud runner, fabrication, packaging or shipping purchase is authorised by this report.
- No claim of current-HEAD synthesis, FPGA programming, current board test or ASIC readiness is made.
- Historical performance and timing claims must retain their original build/revision/configuration attribution.
- Protected `main` remains off-limits; work stays on the feature branch.
- The full SUNNYONE architecture remains the product goal. A smaller FPGA or ASIC demonstrator is only a validation vehicle and must not silently replace the full architecture.

## Current conclusion

**Continue.** The project has an established FPGA implementation foundation, so a new board is not the next priority. Reuse an existing supported target where access exists, close the MM safety and verification blockers, and establish current-revision build evidence. If neither supported card nor licensed build environment is available, request manufacturer/lab evaluation access rather than buying hardware prematurely.

Manufacturer handoff remains **NOT READY** until the open engineering and evidence gates are closed.
