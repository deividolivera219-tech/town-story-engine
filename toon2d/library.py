"""Shared 2D asset library: the recurring cast (Lucas + crowd extras) and extra effects (coins, glow, flash).
Every story imports its people from here, so a character looks the same in every video."""
import random

import skia

from . import character as ch
from . import scenes3 as s3
from . import engine as E
from .gfx import col


def looks():
    return dict(
        lucas=ch.Look(skin="brown", shirt=0xE9B949, pants=0x3A3F4B, shoes=0xF2F2F2, hair=0x15110F, hair_style="short",
                      eyes=0x3A2414),
        mae=ch.Look(skin="brown", shirt=0xC8607A, pants=0xC8607A, shoes=0x6B4A3A, hair=0x241712, hair_style="bun",
                    dress=0xC8607A, eyes=0x3A2414),
        voador=ch.Look(skin="light", shirt=0x4DABF7, pants=0x8C6A4A, shoes=0x333333, hair=0xB5482A,
                       hair_style="short", height=0.9),
        cantora=ch.Look(skin="dark", shirt=0x9775FA, pants=0x9775FA, shoes=0x222222, hair=0x1E1A1A,
                        hair_style="long", dress=0x9775FA),
        chef=ch.Look(skin="tan", shirt=0xFFFFFF, pants=0x4A4A5A, shoes=0x333333, hair=0x3A2A20, hair_style="chef",
                     extras=("chef_hat", "mustache", "apron")),
        astro=ch.Look(skin="tan", shirt=0xF2F2F6, pants=0xE0E0E8, shoes=0x9AA3AD, hair=0x2A1A12, hair_style="short",
                      height=0.78),
        homem=ch.Look(skin="light", shirt=0x5A6B8C, pants=0x3A3A44, shoes=0x222222, hair=0x7A7A7A,
                      hair_style="short", extras=("mustache",)),
        e1=ch.Look(skin="tan", shirt=0xE2453C, pants=0x2E3240, hair=0x2A1A12, hair_style="pony"),
        e2=ch.Look(skin="light", shirt=0x69DB7C, pants=0x4F7CC9, hair=0xE8C15A, hair_style="short"),
        e3=ch.Look(skin="dark", shirt=0xFFA94D, pants=0x34495E, hair=0x1E1A1A, hair_style="short"),
        e4=ch.Look(skin="light", shirt=0xF7A8C8, pants=0x6B4E3D, hair=0x7A3A1A, hair_style="long", dress=0xF7A8C8),
        e5=ch.Look(skin="brown", shirt=0x4FB3A9, pants=0x2E3240, hair=0x15110F, hair_style="bun",
                   extras=("glasses",)),
        e6=ch.Look(skin="tan", shirt=0x8E5AC8, pants=0x3A3F4B, hair=0x4A2A18, hair_style="spiky", height=0.85),
        e7=ch.Look(skin="light", shirt=0xF2F2F2, pants=0x4F7CC9, hair=0x2A2A2A, hair_style="short",
                   extras=("glasses",)),
        e8=ch.Look(skin="dark", shirt=0xF2C94C, pants=0x6B4E3D, hair=0x1E1A1A, hair_style="pony", height=0.9),
        beto=ch.Look(skin="light", shirt=0x3FA34D, pants=0x3A3F4B, shoes=0xF2F2F2, hair=0x5A3A22, hair_style="spiky",
                     eyes=0x4A2A14),
        beto_treino=ch.Look(skin="light", shirt=0xE2453C, sleeve=0xF6C9A4, pants=0x2E3240, shoes=0xF2F2F2,
                            hair=0x5A3A22, hair_style="spiky", eyes=0x4A2A14),          # tank top: bare arms
        beto_careca=ch.Look(skin="light", shirt=0xE2453C, sleeve=0xF6C9A4, pants=0x2E3240, shoes=0xF2F2F2,
                            hair=0x5A3A22, hair_style="bald", eyes=0x4A2A14),           # after the training
        pai=ch.Look(skin="light", shirt=0x24324F, sleeve=0x24324F, pants=0x24324F, shoes=0x1A1A1A, hair=0x6B6B6B,
                    hair_style="short", eyes=0x4A2A14, extras=("tie", "mustache"), height=1.08, width=1.18),
        fiscal=ch.Look(skin="tan", shirt=0x3E5B3A, pants=0x2B3A2A, shoes=0x1A1A1A, hair=0x2A1A10, hair_style="short",
                       eyes=0x2A1A10, extras=("collar", "glasses", "mustache"), height=1.05),
        leticia=ch.Look(skin="light", shirt=0xFF6FA8, pants=0xFF6FA8, shoes=0xFFFFFF, hair=0xE8C15A, hair_style="long",
                        dress=0xFF6FA8, eyes=0x2F7FB5, height=0.95),
    )


CROWD = ["e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8"]


# ------------------------------------------------------------------------- extra effects
def fx_coins(c, u, x, y, s=1.0, n=10, seed=3):
    r = random.Random(seed)
    for _ in range(n):
        x0, d, sp = x + r.uniform(-420, 420) * s, r.uniform(0, 0.4), r.uniform(0.8, 1.3)
        v = (u - d) / (1 - d) if u > d else -1
        if v < 0:
            continue
        s3.coin(c, x0, y - 500 * s + v * 900 * s * sp, 0.9 * s, rot=v * 12 + x0)


def fx_glow(c, u, x, y, s=1.0, color=0xBFE6FF):
    a = int(150 * min(1, u * 4) * min(1, (1 - u) * 4)) if u < 1 else 0
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), 420 * s, [col(color, a), col(color, 0)]))
    c.drawCircle(x, y, 420 * s, g)


def fx_flash(c, u, x=0, y=0, s=1.0, seed=6):
    r = random.Random(seed)
    for k in range(14):
        fx_, fy = r.uniform(-500, 1600), r.uniform(0, 1000)
        ph = (u * 6 + r.random()) % 1
        if ph < 0.2:
            from .engine import _star4
            _star4(c, fx_, fy, 30 * (1 - ph * 5) + 10, 0xFFFFFF, 230)


E.FX.update(coins=fx_coins, glow=fx_glow, flash=fx_flash)
E.FX_LAYER.update(glow="back")


