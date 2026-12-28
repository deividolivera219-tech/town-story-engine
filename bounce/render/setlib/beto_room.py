"""beto_room: a kid's bedroom with a tall mirror and an OPEN window (saved set; metadata in beto_room.json).
Built for "fortes": someone can stand outside and look in.

Back wall (y = -10): the mirror (centre x -3.5, frame 3.8 x 8), the open window (x 3.5..9.5, z 3.2..8.2) with
curtains; outside: a lawn, a hedge and a sunny sky, so a person standing at (6.5, -12.5) shows from the chest up.
Bed on x = -12 (screen-right), desk on x = +12 (screen-left). Every wall and the ceiling are cutaways.
"""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat, grass_mat


def build(rng, lk):
    X, Y, H = 12.0, 10.0, 10.0
    planks = _noise_mat("br_planks", "#c98f58", "#b77c48", scale=6.0, rough=0.5, bump=0.1, detail=2)
    plane("br_floor", -X, -Y, X + 20, Y + 20, 0.0, planks)
    plane("br_floor2", -X - 20, -Y, -X, Y + 20, 0.0, planks)
    plane("br_out", -60, -80, 60, -Y, -0.02, grass_mat("br_out"))
    wallm = mat("br_wall", "#ffe1a8", 0.8)
    stripe = mat("br_stripe", "#6cc0ff", 0.6)
    trim = mat("br_trim", "#ffffff", 0.5)
    WX0, WX1, WZ0, WZ1 = 3.5, 9.5, 3.2, 8.2

    def wall(name, c, size, p, n, extra=None, z0=0.0, z1=None):
        B = Batch(name)
        z1 = H if z1 is None else z1
        B.box((c[0], c[1], (z0 + z1) / 2), (size[0], size[1], z1 - z0), wallm)
        if z0 < 3.4 < z1:
            B.box((c[0], c[1], 3.4), (size[0] + 0.02, size[1] + 0.02, 0.5), stripe)
        if z0 < 0.25:
            B.box((c[0], c[1], 0.25), (size[0] + 0.04, size[1] + 0.04, 0.5), trim)
        if extra:
            extra(B)
        return B.build()

    def back_dressing(B):
        B.box((-3.5, -Y + 0.25, 4.8), (3.9, 0.3, 8.0), mat("br_frame", "#8a5a33", 0.5))       # mirror
        glass = mat("br_mirror", "#dbeafe", 0.05)
        glass.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.9
        B.box((-3.5, -Y + 0.42, 4.8), (3.3, 0.06, 7.4), glass)
        for (x0, x1, z0, z1) in ((WX0 - 0.3, WX0, WZ0, WZ1), (WX1, WX1 + 0.3, WZ0, WZ1)):   # window frame
            B.box(((x0 + x1) / 2, -Y + 0.05, (z0 + z1) / 2), (x1 - x0, 0.7, z1 - z0), trim)
        B.box(((WX0 + WX1) / 2, -Y + 0.3, WZ0 - 0.15), (WX1 - WX0 + 0.8, 1.0, 0.3), trim)    # sill
        B.box(((WX0 + WX1) / 2, -Y + 0.05, WZ1 + 0.15), (WX1 - WX0 + 0.6, 0.7, 0.3), trim)
        cur = mat("br_curtain", "#ff5d73", 0.8)
        B.box((WX0 - 0.9, -Y + 0.55, 5.6), (1.0, 0.4, 6.2), cur)
        B.box((WX1 + 0.9, -Y + 0.55, 5.6), (1.0, 0.4, 6.2), cur)
        pc = [mat("brp%d" % i, c, 0.6) for i, c in enumerate(("#ff6f59", "#4361ee", "#ffd23f", "#7b2cbf"))]
        B.box((-9.0, -Y + 0.1, 6.0), (2.6, 0.08, 3.2), pc[0])
        B.box((0.4, -Y + 0.1, 7.8), (2.0, 0.08, 2.4), pc[1])

    # back wall in four pieces around the open window
    W = -Y - 0.25
    objs = []
    objs += wall("br_back_l", ((-X + WX0) / 2 - 0.0, W), (WX0 + X, 0.5), None, None, back_dressing)
    objs += wall("br_back_r", ((WX1 + X) / 2, W), (X - WX1, 0.5), None, None)
    objs += wall("br_back_lo", ((WX0 + WX1) / 2, W), (WX1 - WX0, 0.5), None, None, z0=0.0, z1=WZ0)
    objs += wall("br_back_hi", ((WX0 + WX1) / 2, W), (WX1 - WX0, 0.5), None, None, z0=WZ1, z1=H)
    cutaway(objs, (0, -Y, 0), (0, 1, 0))
    cutaway(wall("br_front", (0, Y + 0.25), (2 * X, 0.5), None, None), (0, Y, 0), (0, -1, 0))

    def bed(B):
        B.box((-X + 3.4, -3.0, 0.9), (6.4, 10.5, 1.8), mat("bed_frame", "#8a5a33", 0.6))
        B.box((-X + 3.4, -3.0, 2.1), (6.0, 10.0, 0.8), mat("mattress", "#ffffff", 0.7))
        B.box((-X + 3.4, -1.6, 2.6), (6.2, 7.4, 0.3), mat("blanket", "#22c55e", 0.75))
        B.box((-X + 3.4, -7.0, 2.8), (4.0, 1.6, 0.8), mat("pillow", "#fff8e6", 0.8))
    cutaway(wall("br_left", (-X - 0.25, 0), (0.5, 2 * Y), None, None, bed), (-X, 0, 0), (1, 0, 0))

    def desk(B):
        wood = mat("desk_wood", "#e0a868", 0.5)
        B.box((X - 1.8, 2.5, 3.0), (3.2, 6.0, 0.3), wood)
        for dy in (-0.3, 5.3):
            B.box((X - 1.8, dy, 1.45), (3.0, 0.3, 2.9), wood)
        B.box((X - 1.6, 1.0, 3.9), (1.2, 1.6, 1.4), mat("monitor", "#202631", 0.4))
    cutaway(wall("br_right", (X + 0.25, 0), (0.5, 2 * Y), None, None, desk), (X, 0, 0), (-1, 0, 0))
    # outside the window: hedge, a tree, the sky
    O = Batch("br_outside")
    O.box((0, -Y - 9.0, 1.5), (60.0, 2.0, 3.0), mat("hedge", "#2f8a3a", 0.85))
    K._round_tree(O, 14.0, -Y - 16.0, 1.6, mat("tree_leaf", "#3fa548", 0.8), mat("tree_trunk", "#7a4a2c", 0.9), rng)
    O.build()
    sk = Batch("br_sky")
    sk.box((0, -Y - 30.0, 15.0), (120.0, 0.5, 40.0), emit_mat("br_skyc", "#9fd4ff", 1.4))
    sk.build(shadows=False)
    C = Batch("br_ceiling")
    C.box((0, 0, H + 0.2), (2 * X + 40, 2 * Y + 40, 0.4), mat("br_ceil", "#fff7e6", 0.8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, -1.0, H - 0.4), (8.0, 8.0), 600.0, "#fff4e0", shadow=True, square=True)
    S.point((6.5, -Y - 4.0, 7.0), "#fff8e8", 220.0, 1.0)
