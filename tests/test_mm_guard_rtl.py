"""Raw eight-word MM admission tests.

These tests deliberately construct I.Instr directly. They must not call I.mm(), because
I.mm() applies semantic validation and would prevent malformed encodings reaching the RTL.
"""
import numpy as np
import pytest

from opentpu import Config, isa as I
from opentpu import rtlsim


DATA = 0x10000
SCALES = 0x20000
OUT = 0


def raw_mm(*, n=1, kb=1, k0=0, rs=32, ors=1, m=1, ab=0, ssa=SCALES, srs=32,
           wf=I.W8, flags=0, grp=1):
    """Encode MM's complete eight-word instruction without semantic validation."""
    word0_flags = flags | (wf << 4)
    return I.Instr(
        I.MM,
        rd=grp.bit_length() - 1,
        flags=word0_flags,
        w=[
            DATA,                              # w1: weight DRAM address
            ssa,                               # w2: scale DRAM/TMEM scale address
            OUT,                               # w3: output TMEM address
            n | (kb << 16) | (k0 << 24),       # w4: N, KB, k0
            rs,                                # w5: row/group stride (KT clear)
            ors | (m << 16) | (ab << 24),      # w6: output stride, M, ACT block
            srs,                               # w7: scale stride (SPL clear)
        ],
    )


def assert_rejected_before_dispatch(cfg, ins):
    """A rejected raw MM must error before retirement or the following HALT."""
    words = ins.encode()
    assert len(words) == 8
    _, _, stats = rtlsim.run(
        cfg,
        [[ins, I.halt()]],
        [np.zeros(1 << 20, dtype=np.uint8)],
        max_cycles=100_000,
        error_ok=True,
        plusargs=["+mmguard"],
    )
    assert len(stats["mm_guard"]) == cfg.S, f"MMGUARD monitor missing: {stats}"
    assert len(stats["mm_guard_w"]) == cfg.S, f"MMGUARDW monitor missing: {stats}"
    guard = stats["mm_guard"][0]
    returned = stats["mm_guard_w"][0]
    effects = {key: guard[key] for key in (
        "start", "release", "a_accepts", "b_accepts", "w_accepts",
        "tmem_lanes", "act_lanes", "act_scale", "lda_lanes", "lda_scale")}
    effects["p_we_beats"] = returned["p_we_beats"]
    assert not any(effects.values()), f"malformed MM caused observable side effects: {effects}"
    assert stats["error"] is True, f"malformed MM was not rejected: {stats}"
    assert stats["instructions"] == [0]


def test_mm_raw_instruction_is_exactly_eight_words():
    ins = raw_mm(n=3, kb=2, k0=4, m=5, ab=1, flags=I.F_ACC)
    words = ins.encode()
    assert len(words) == 8
    assert words[0] & 0xFF == I.MM
    assert words[4] == 3 | (2 << 16) | (4 << 24)
    assert words[5] == 32
    assert words[6] == 1 | (5 << 16) | (1 << 24)
    assert words[7] == 32


@pytest.mark.parametrize(
    "case,kwargs",
    [
        ("zero_n", {"n": 0}),
        ("pair_int8", {"flags": I.F_PAIR}),
        ("rmax_columns_exceed_mcols_wg1",
         {"m": 5, "ors": 5, "flags": I.F_RMAX}),
        ("ascale_columns_exceed_mcols_wg1",
         {"m": 5, "ors": 5, "ssa": 1024,
          "flags": I.F_UNIT | I.F_ACC | I.F_ASCALE}),
        ("rsc_nvfp4", {"wf": I.WNV, "flags": I.F_RSC}),
    ],
    ids=lambda value: value if isinstance(value, str) else None,
)
def test_mm_guard_rejects_malformed_raw_words_before_dispatch(have_verilator, case, kwargs):
    cfg = Config(S=1, MCOLS=4, ACT_ROWS=8, ACT_BLOCKS=8)
    assert_rejected_before_dispatch(cfg, raw_mm(**kwargs))
