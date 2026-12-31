"""'Vo, cade as minhas calcas?': who is taking the baggy jeans? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import jeans_art as J
from .datas import BASE, G, HOLD, LYING, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
EQUIL = dict(armL=80, elbL=10, armR=80, elbR=10, legL=16, legR=16)          # balancing on the board
SALA, PRACA, QUARTO = "jeans_sala", "jeans_praca", "calca_quarto"
CAM = (540, 960, 1.0)
TURMA = (("vo_j", "skate", 230), ("mae_j", "skate2", 540), ("viz_j", "skate3", 850))
LAMPADA = dict(armL=4, armR=4, elbL=0, elbR=0)


def build():
    cal = dict(cor=0.0, botas=0.0, some=0.0, ph=0.0, mao=0.0, ab=0.0)
    st = Stage("jeans", dict(
        BASE,
        calca=(J.calca, dict(cal, z=50)), calca2=(J.calca, dict(cal, z=40)), calca3=(J.calca, dict(cal, z=40)), calca4=(J.calca, dict(cal, z=40)),
        arm=(J.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        bengala=(J.bengala, dict(ph=0.0, z=20)),
        filma=(J.filma, dict(ph=0.0, mostra=0.0, z=20)),
        skate=(J.skate, dict(ph=0.0, z=-20)), skate2=(J.skate, dict(ph=0.0, z=-20)), skate3=(J.skate, dict(ph=0.0, z=-20)),
        corrimao=(J.corrimao, dict(z=-150)),
        cel=(J.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(J.gato, dict(flip=1, pata=0.0, eyes=0.0, happy=0.0, ph=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def lamp(t, x=185, s=0.8, **kw):
        """Grandpa pretending to be the lamp."""
        return put("avo_j", t, x, y=G - 30, s=s, over=J.cupula, **dict(dict(z=-120), **dict(LAMPADA, **kw)))

    def start(t):
        lamp(t)
        put("vo_j", t, 860, y=G - 40, s=0.76, expr="worried", z=-60, flip=-1)
        return put("nico", t, 500, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def anda(n, board, t0, t1, x0, x1, s=1.0, z=0):
        """Rides a skateboard from x0 to x1."""
        prop(board, t0, x0, G + 14, s, run=t1, z=z - 10).at(t0, t1 - t0, x=x1)
        p = put(n, t0, x0, y=G - 34 * s, s=s, expr="joy", z=z, **EQUIL).at(t0, t1 - t0, x=x1)
        k, i = t0, 0
        while k < t1 - 0.25:
            p.at(k, 0.25, lean=8 if i % 2 else -6, armL=100 if i % 2 else 66, armR=66 if i % 2 else 100)
            k, i = k + 0.45, i + 1
        return p

    def quatro(t, t1):
        """All four colours in a grid."""
        for k, (n, x, y) in enumerate((("calca", 290, 640), ("calca2", 790, 640), ("calca3", 290, 1190), ("calca4", 790, 1190))):
            prop(n, t, x, y, 0.74, run=t1, cor=float(k))

    # 0. gran! where are my trousers?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("calca", a, 540, 690, 1.0, run=B1[0], some=1.0, cor=2.0)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.12))
    st.rule(0.05, B1[0], "CADÊ AS MINHAS CALÇAS?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "calças"), "boom", 0.6))

    # 1. "it wasn't me, my boy!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    lamp(t)
    put("vo_j", t, 620, expr="worried", **OPEN)
    sh(t, a, SALA, two(520, G - 60, 1.05), two(560, G - 90, 1.25))
    st.bub("NÃO FUI EU,|MEU FILHO!", t, a, 600, 330, who="vo_j")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had four really baggy jeans: dark blue, black, light blue and grey
    t, a = at(2), at(2, "azul")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.25))
    st.tag(w(2, "jeans"), a, "4 JEANS LARGÕES")
    cs = [a, at(2, "preta"), at(2, 10), at(2, "e"), B1[2]]
    for i, (k, bg) in enumerate(((3, "r_amar"), (0, "r_lar"), (2, "r_rosa"), (1, "r_menta"))):
        st.scene(cs[i])
        prop("calca", cs[i], 540, 860, 1.15, run=cs[i + 1], cor=float(k), botas=1.0)
        st.f.props["calca"].at(cs[i] + 0.01, 0.2, "back", s=1.42)
        sh(cs[i], cs[i + 1], bg, CAM, (540, 960, 1.05))
        st.tag(cs[i], cs[i + 1], J.NOMES[k])
        sfx((cs[i], "pop", 0.8))
    sfx((t, "door_open", 0.6), (cs[3], "sparkle", 0.6))

    # 3. Monday the black one vanished, Tuesday the grey one, Wednesday the light blue one
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(3):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        x = 540 + (2 * k - 3) * 447 / 4 * 0.92
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=x, y=G - 730, s=0.5)
        sh(b, d[k + 1], QUARTO, (500, G - 640, 1.12), (460 + 40 * k, G - 700, 1.3))
        st.tag(m, d[k + 1], "CADÊ A " + J.NOMES[k] + "?")
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. I suspected the cat, again; he swore with his paw; innocent
    t, a, b = at(4), at(4, "ele"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 800, G, 0.85, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.pow(w(4, "novo"), a, "DE NOVO!")
    st.scene(a)
    prop("gato", a, 500, G - 60, 1.3, run=b, eyes=1.0, pata=1.0)
    sh(a, b, "r_verde", (520, G - 380, 1.0), (560, G - 420, 1.2))
    st.tag(w(4, "jurou"), b, "JURO DE PATINHA")
    st.scene(b)
    prop("gato", b, 540, G - 100, 1.4, run=B1[4], happy=1.0)
    sh(b, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "pop", 0.6), (b, "ding", 0.8))

    # 5. then on Thursday I set the phone to film, and pretended to sleep
    t, a, b = at(5), at(5, "botei"), at(5, 8)
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("filma", a, 540, 860, 0.98, run=b)
    sh(a, b, "r_roxo", CAM, (540, 960, 1.05))
    st.tag(w(5, "filmar"), b, "GRAVANDO!")
    st.scene(b)
    prop("cama", b, 540, G, 1.05, z=-150)
    put("nico", b, 740, y=G - 100, z=300, expr="smug", blink=1.0, **LYING).at(w(5, "dormi") + 0.2, 0.1, blink=0.0)
    sh(b, B1[5], "calca_noite", two(540, G - 20, 1.15), two(560, G - 10, 1.4))
    st.pow(w(5, "dormi"), B1[5], "ZZZ... NÃO!")
    sfx((t, "cloth", 0.7), (a, "beep", 0.6), (b, "crickets", 0.6))

    # 6. in the morning I watched the video. There was a cane! And in this house a cane has only one owner
    t, a, b, c, m = at(6), at(6, "tinha"), at(6, "bengala"), at(6, 9), at(6, "só")
    st.scene(t)
    put("nico", t, 540, expr="worried", over=K.gorro)
    sh(t, at(6, "fui"), QUARTO, cl(540, "nico", 1.2))
    f = at(6, "fui")
    st.scene(f)
    p = prop("filma", f, 540, 860, 0.98, run=b)
    p.at(a, max(0.3, b - a), mostra=1.0)
    sh(f, a, "r_azul", CAM, (540, 960, 1.05))
    sh(a, b, "r_azul", (540, 960, 1.05), (560, 930, 1.12))
    st.scene(b)
    prop("bengala", b, 540, 830, 1.4, run=c)
    st.f.shake(b, 0.4, 14)
    sh(b, c, "r_amar", CAM, (540, 960, 1.15))
    st.tag(b, c, "UMA BENGALA!")
    st.scene(c)
    put("nico", c, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(c, m, "r_roxo", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("vo_j", m, 540, expr="smug", armL=40, elbL=-110, armR=60, elbR=20, hold=J.bengala_mao)
    sh(m, B1[6], "r_verm", two(560, G - 60, 1.15), two(560, G - 60, 1.35))
    st.pow(w(6, "dona"), B1[6], "A VÓ!")
    sfx((t, "bird", 0.5), (a, "whoosh", 0.5), (b, "boom", 0.8), (c, "rise", 0.6), (w(6, "dona"), "boom", 0.8))

    # 7. I heard little wheels and ran to the square. I looked
    t, a, b = at(7), at(7, 4), at(7, "olhei")
    st.scene(t)
    put("nico", t, 540, expr="worried", over=K.gorro, armR=150, elbR=-100)
    sh(t, a, SALA, cl(540, "nico", 1.2), cl(540, "nico", 1.35))
    st.pow(w(7, "rodinha"), a, "RRRRR...")
    st.scene(a)
    put("nico", a, 160, expr="effort", over=K.gorro).walk(a, b, 760, "run")
    sh(a, b, PRACA, two(500, G - 60, 1.0), two(580, G - 60, 1.1))
    st.scene(b)
    put("nico", b, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(b, B1[7], PRACA, cl(540, "nico", 1.4), cl(540, "nico", 1.8))
    sfx((w(7, "rodinha"), "metal", 0.4), (a, "step_concrete", 0.6), (a + 0.3, "step_concrete", 0.6), (a + 0.6, "step_concrete", 0.6), (b, "rise", 0.6))

    # 8. it was my gran, my mum and the neighbour, skateboarding in MY trousers!
    t, a, b, c, e = at(8), at(8, 4), at(8, "e"), at(8, "andando"), at(8, "as")
    for p, q, (n, bd, _) in zip((t, a, b), (a, b, c), TURMA):
        st.scene(p)
        anda(n, bd, p, q, 380, 700)
        sh(p, q, PRACA, two(540, G - 40, 1.2))
        sfx((p, "whoosh", 0.7))
    st.scene(c)
    for n, bd, x in TURMA:
        anda(n, bd, c, e, x - 50, x + 30, s=0.86, z=20 if n == "mae_j" else 0)
    sh(c, e, PRACA, two(540, G - 60, 0.98))
    st.pow(w(8, "skate"), e, "DE SKATE!")
    st.scene(e)
    for n, x, y, s, k in (("calca2", 215, 1000, 0.78, 1.0), ("calca3", 865, 1000, 0.78, 2.0), ("calca", 540, 830, 1.12, 0.0)):
        prop(n, e, x, y, s, run=B1[8], cor=k)
    fx(e, "sparkle", B1[8] - e, x=540, y=760, s=2.4)
    sh(e, B1[8], "r_roxo", CAM, (540, 940, 1.06))
    st.tag(e, B1[8], "AS MINHAS CALÇAS!")
    sfx((c, "applause", 0.5), (e, "boom", 0.8), (w(8, "calças"), "sparkle", 0.6))

    # 9. and she even shouted: "respect your gran, boy!"
    t, a = at(9), at(9, "respeita")
    st.scene(t)
    anda("vo_j", "skate", t, a, 480, 760)
    put("nico", t, 230, y=G + 40, expr="shock", over=K.gorro, z=60)
    sh(t, a, PRACA, two(500, G - 40, 1.1))
    st.scene(a)
    prop("skate", a, 540, G + 14, 1.0, run=B1[9])
    put("vo_j", a, 540, y=G - 34, expr="smug", **HIPS)
    fx(a, "sparkle", B1[9] - a, x=540, y=G - 200, s=2.0)
    sh(a, B1[9], "r_lar", two(540, G - 40, 1.1), two(540, G - 40, 1.35))
    st.bub("RESPEITA A VÓ,|MENINO!", a, B1[9], 540, 330, who="vo_j")
    sfx((a, "boing", 0.7), (w(9, "vó"), "ding", 0.6))

    # 10. and she did look stylish: jeans, really baggy, button and zip, front pocket, and the hem falls over the boot
    t = at(10)
    je, la, bt, bo, ba, em = at(10, "é"), at(10, "bem"), at(10, "tem"), at(10, 12), at(10, 16), at(10, "cai")
    st.scene(t)
    put("nico_j3", t, 540, expr="joy", **UP)
    fx(t, "rays", je - t, x=540, y=G - 300)
    sh(t, je, SALA, two(540, G + 10, 1.2), two(540, G + 50, 1.45))
    st.pow(t + 0.1, je, "ESTILOSA!")
    st.scene(je)
    prop("calca", je, 540, 880, 1.45, run=bt, cor=3.0, botas=1.0)
    fx(je, "sparkle", bt - je, x=540, y=800, s=2.4)
    sh(je, la, "r_amar", CAM)
    sh(la, bt, "r_amar", (540, 960, 1.0), (540, 930, 1.12))
    st.tag(w(10, "jeans"), la, "JEANS")
    st.tag(la, bt, "BEM LARGONA")
    st.scene(bt)
    p = prop("calca", bt, 540, 1280, 2.3, run=bo, cor=1.0)
    p.at(w(10, "zíper"), 0.3, ab=1.0)
    sh(bt, bo, "r_azul", (540, 860, 1.0), (540, 820, 1.3))
    st.tag(w(10, "botão"), w(10, 10), "BOTÃO")
    st.tag(w(10, 10), bo, "+ ZÍPER")
    st.scene(bo)
    prop("calca", bo, 540, 1220, 2.2, run=ba, cor=2.0, mao=1.0)
    sh(bo, ba, "r_verde", (500, 860, 1.0), (400, 800, 1.3))
    st.tag(w(10, "bolso"), ba, "BOLSO NA FRENTE")
    st.scene(ba)
    prop("calca", ba, 540, 830, 1.4, run=B1[10], cor=0.0, botas=1.0)
    sh(ba, em, "r_rosa", CAM, (540, 940, 1.08))
    sh(em, B1[10], "r_rosa", (540, 1040, 1.6), (540, 1080, 1.85))
    st.tag(w(10, "barra"), em, "A BARRA")
    st.tag(em, B1[10], "EM CIMA DA BOTA")
    sfx((t, "ding", 0.6), (je, "pop", 0.7), (la, "cloth", 0.7), (bt, "pop", 0.7), (w(10, "zíper"), "ui_scratch", 0.8), (bo, "pop", 0.7), (ba, "pop", 0.7), (em, "step_concrete", 0.7))

    # 11. gran jumped the handrail and landed on her feet! The whole square clapped!
    t, v, a = at(11), at(11, "e"), at(11, 10)
    q, dur = w(11, "pulou") - 0.05, max(0.7, w(11, "caiu") - w(11, "pulou") + 0.1)
    st.scene(t)
    prop("corrimao", t, 540, G, 1.0)
    prop("skate", t, 60, G + 14, 1.0, run=a).at(t, q - t, x=200).at(q, dur / 2, "out", x=540, y=G - 330).at(q + dur / 2, dur / 2, x=880, y=G + 14)
    put("vo_j", t, 60, y=G - 34, expr="joy", **EQUIL).at(t, q - t, x=200).at(q, dur / 2, "out", x=540, y=G - 380, lean=-10).at(q + dur / 2, dur / 2, x=880, y=G - 34, lean=0).at(q + dur, 0.12, squash=0.8).at(q + dur + 0.12, 0.2, "back", squash=1.0)
    fx(q + dur, "dust", 0.5, x=880, y=G, s=1.4)
    sh(t, a, PRACA, (540, G - 420, 1.0), (560, G - 420, 1.06))
    st.pow(w(11, "pé"), a, "CAIU DE PÉ!")
    st.scene(a)
    for n, x in (("mae_j", 250), ("nico", 540), ("viz_j", 830)):
        put(n, a, x, expr="joy", **UP)
    fx(a, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(a, B1[11], PRACA, two(540, G - 40, 1.0), two(540, G - 40, 1.1))
    sfx((q, "whoosh", 0.8), (q + dur, "thud", 0.8), (a, "applause", 0.9))

    # 12. I gave up; I went to the orange cart and ordered one for each
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    p = prop("cel", a, 540, 790, 1.05)
    for k in range(4):
        q = a + (b - a) * k / 4
        p.at(q, 0, cor=float(k), n=float(1 + k))
        sfx((q, "ui_pop", 0.5))
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    for n, _, x in TURMA:
        put(n, b, x, s=0.92, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "uma"), B1[12], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: black, grey, light blue. Where's the dark blue one?
    t, a, b, c, e = at(13), at(13, "não"), at(13, "contei"), at(13, "preta"), at(13, "cadê")
    st.scene(t)
    put("nico", t, 540, expr="proud", over=K.gorro, **HIPS)
    sh(t, a, QUARTO, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.tag(w(13, "resolvido"), a, "RESOLVIDO?")
    st.scene(a)
    put("nico", a, 540, expr="shock", over=K.gorro, **UP)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_verm", cl(540, "nico", 1.5))
    st.scene(b)
    put("nico", b, 540, expr="worried", over=K.gorro, hold=K.lupa, **HOLD)
    sh(b, c, QUARTO, cl(540, "nico", 1.2))
    st.scene(c)
    p = prop("arm", c, 540, G, 0.92, fora=8.0)
    for k, n in enumerate(("preta", "cinza", "azul")):
        p.at(w(13, n), 0, conta=float(k + 1))
        sfx((w(13, n), "ui_pop", 0.7))
    sh(c, e, QUARTO, (540, G - 640, 1.05), (560, G - 710, 1.28))
    st.scene(e)
    prop("calca", e, 540, 860, 1.45, run=B1[13], cor=3.0, some=1.0)
    st.f.shake(w(13, "escura"), 0.4, 14)
    sh(e, B1[13], "r_azul", CAM, (540, 940, 1.12))
    st.tag(e, B1[13], "CADÊ A AZUL ESCURA?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "escura"), "boom", 0.7))

    # 14. then the lamp sneezed. I pulled the shade. It was my grandad. In the dark blue ones!
    t, a, b, c = at(14), at(14, "puxei"), at(14, "era"), at(14, "de")
    m = w(14, "espirrou")
    st.scene(t)
    lamp(t, 300, 1.0).at(m, 0.08, lean=14, squash=0.92).at(m + 0.12, 0.25, "back", lean=0, squash=1.0)
    put("nico", t, 780, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=430, y=G - 420, s=1.6)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(500, G - 60, 1.15))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    put("avo_j", a, 300, expr="shock", z=-120, **LAMPADA)
    put("nico", a, 780, expr="shock", flip=-1, over=K.gorro, hold=J.cupula, armR=150, elbR=10)
    sh(a, b, SALA, two(540, G - 60, 1.05))
    st.scene(b)
    put("avo_j", b, 540, expr="worried", armL=30, elbL=-60, armR=30, elbR=-60)
    sh(b, c, "r_amar", cl(540, "avo_j", 1.3), cl(540, "avo_j", 1.5))
    st.scene(c)
    p = put("avo_j", c, 540, expr="joy", **HIPS)
    k, i = c, 0
    while k < B1[14] - 0.4:
        p.at(k, 0.2, lean=8 if i % 2 else -8, jump=34).at(k + 0.2, 0.18, jump=0)
        k, i = k + 0.4, i + 1
    fx(c, "sparkle", B1[14] - c, x=540, y=G - 180, s=2.0)
    sh(c, B1[14], "r_menta", two(540, G - 20, 1.1), two(540, G + 50, 1.4))
    st.tag(c, B1[14], "DE CALÇA AZUL ESCURA!")
    sfx((m, "puf", 0.9), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(14, "escura"), "sparkle", 0.7))

    # 15. comment: black, grey, light blue or dark blue?
    t = at(15)
    st.scene(t)
    quatro(t, B1[15])
    qs = [w(15, "preta"), w(15, "cinza"), w(15, 4), w(15, 7)]
    for k, (n, q) in enumerate(zip(("calca", "calca2", "calca3", "calca4"), qs)):
        st.f.props[n].at(q, 0.15, "back", s=0.84).at(q + 0.3, 0.2, s=0.74)
        sfx((q, "ding", 0.7))
    m = at(15, "ou")
    sh(t, m, "r_roxo", CAM, (540, 960, 1.03))
    sh(m, B1[15], "r_roxo", (540, 960, 1.03), CAM)
    st.tag(t, B1[15], "QUAL É A SUA?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the lamp back at the start: he was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ele"), at(16, 13)
    st.scene(t)
    start(t)
    prop("luz", t, 185, G - 260, 0.5, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(360, G - 40, 1.28))
    st.tag(t + 0.1, a, "OLHA O ABAJUR!")
    st.scene(a)
    lamp(a, 540, 1.0)
    prop("luz", a, 540, G - 160, 0.8, a=0.7, z=-260, run=b)
    sh(a, b, SALA, (540, G - 330, 1.2), (540, G - 230, 1.6))
    st.tag(w(16, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((8,), "epic"), ((13,), "dark"), ((15,), "light")])
