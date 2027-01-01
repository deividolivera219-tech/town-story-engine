"""'Stop stealing my pants, dad!': dad's own are egg-crushingly tight. The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import esmaga_art as C
from . import gato_art as GA
from .datas import BASE, G, HOLD, LYING, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
PULA = dict(armL=125, elbL=40, armR=125, elbR=40)
PINGUIM = dict(armL=38, elbL=12, armR=38, elbR=12)
SALA, QUARTO, CORR = "calca_sala", "calca_quarto", "calca_corredor"
CAM = (540, 960, 1.0)


def build():
    gato = dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, roupa=None)
    st = Stage("esmaga", dict(
        BASE,
        calca=(K.calca, dict(cor=1.0, st=0.0, tenis=0.0, some=0.0, ph=0.0, mao=0.0, z=50)),
        calca2=(K.calca, dict(cor=0.0, ph=0.0, z=40)),
        calca3=(K.calca, dict(cor=2.0, ph=0.0, z=40)),
        arm=(K.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        farinha=(K.farinha, dict(k=1.0, peg=0.0, z=-150)), patas=(C.patas, dict(n=5.0, z=-140)),
        pegada=(C.pegada, dict(ph=0.0, z=20)),
        justa=(C.justa, dict(aperta=1.0, ph=0.0, z=40)), ovos=(C.ovos, dict(q=0.0, ph=0.0, z=60)),
        espelho=(C.espelho, dict(ph=0.0, z=-120)), rodo=(C.rodo, dict(ph=0.0, z=40)),
        cortina=(K.cortina, dict(pes=0.0, ab=0.0, ph=0.0, treme=0.0, z=-200)),
        cel=(K.celular, dict(cor=0.0, n=1.0, z=60)),
        com=(K.comentario, dict(k=0.0, z=900)),
        gato=(GA.gato, dict(gato, z=0)), gato2=(GA.gato, dict(gato, flip=-1, roupa=C.gato_rosa, z=-250)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def cortina(t, x, t1, s=1.0, **kw):
        """The curtain, with the cat's tail, paws and pink hems giving it away."""
        prop("gato2", t, x + 60 * s, G + 6, 0.62 * s, run=t1)
        return prop("cortina", t, x, G + 6, s, run=t1, **kw)

    def start(t, t1):
        cortina(t, 150, t1)
        put("pai_j", t, 850, y=G - 40, s=0.74, expr="worried", z=-60, flip=-1)
        return put("nico", t, 490, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def dance(n, t0, t1, x, passo=0.38, **kw):
        """Sways from side to side on the beat."""
        p = put(n, t0, x, **dict(dict(PULA, expr="joy"), **kw))
        k, i = t0, 0
        while k < t1 - 0.2:
            p.at(k, 0.18, lean=9 if i % 2 else -9, jump=16).at(k + 0.18, 0.16, jump=0)
            k, i = k + passo, i + 1
        return p

    # 0. f off, dad! stop stealing my pants just because yours crush eggs!
    t, a, b, c = 0.0, at(0, "para"), at(0, "só"), at(0, "esmaga")
    st.scene(t)
    start(t, a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("calca", a, 540, 700, 1.05, run=b, cor=5.0)
    put("nico", a, 540, y=G + 70, expr="angry", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, b, "r_verm", CAM, (540, 960, 1.12))
    st.scene(b)
    dance("pai_j", b, c, 540, expr="worried", **PINGUIM)
    sh(b, c, "r_amar", two(540, G - 50, 1.25), two(540, G + 40, 1.6))
    st.scene(c)
    prop("justa", c, 540, 770, 1.0, run=B1[0])
    prop("ovos", c, 540, 1270, 0.95, run=B1[0]).at(w(0, "ovos"), 0, q=1.0)
    st.f.shake(w(0, "ovos"), 0.3, 16)
    sh(c, B1[0], "r_roxo", CAM, (540, 960, 1.06))
    st.rule(0.05, b, "PARA DE ROUBAR MINHAS CALÇAS!")
    st.tag(c, B1[0], "CALÇA ESMAGA OVOS")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (b, "boing", 0.5), (c, "pop", 0.7), (w(0, "ovos"), "puf", 0.9))

    # 1. "it wasn't me, son!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    cortina(t, 60, a)
    put("pai_j", t, 580, expr="worried", **OPEN)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(560, G - 90, 1.2))
    st.bub("NÃO FUI EU,|FILHO!", t, a, 600, 330, who="pai_j")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. his are so tight that he walks like a penguin, and talks in a squeak
    t, a, b = at(2), at(2, "que"), at(2, "fala")
    st.scene(t)
    prop("justa", t, 540, 880, 1.45, run=a)
    sh(t, a, "r_azul", CAM, (540, 940, 1.1))
    st.tag(w(2, "tão"), a, "APERTADA!")
    st.scene(a)
    dance("pai_j", a, b, 260, passo=0.3, expr="effort", **PINGUIM).at(a, b - a, "lin", x=800)
    sh(a, b, CORR, two(540, G - 60, 1.0), two(560, G - 60, 1.08))
    st.pow(w(2, "pinguim"), b, "PINGUIM!")
    st.scene(b)
    put("pai_j", b, 540, expr="dizzy", **PINGUIM)
    sh(b, B1[2], "r_rosa", cl(540, "pai_j", 1.15), cl(540, "pai_j", 1.3))
    st.bub("oi, filhinho!", b, B1[2], 560, 330, who="pai_j")
    sfx((t, "cloth", 0.7), (w(2, "apertada"), "boing", 0.7), *((a + 0.3 * k, "step_wood", 0.5) for k in range(int((b - a) / 0.3))), (b, "fiiiu_down", 0.4))

    # 3. I had six wide-leg pants: black, grey, beige, white, brown and pink
    t, a = at(3), at(3, "preta")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 700, 1.3))
    st.tag(w(3, "wide"), a, "6 CALÇAS WIDE LEG")
    cs = [at(3, n) for n in ("preta", "cinza", "bege", "branca", "marrom", "rosa")] + [B1[3]]
    for k, bg in enumerate(("r_amar", "r_roxo", "r_menta", "r_azul", "r_lar", "r_verde")):
        st.scene(cs[k])
        prop("calca", cs[k], 540, 860, 1.5, run=cs[k + 1], cor=float(k), tenis=1.0).at(cs[k], 0, s=1.2)
        st.f.props["calca"].at(cs[k] + 0.01, 0.2, "back", s=1.5)
        sh(cs[k], cs[k + 1], bg, CAM)
        st.tag(cs[k], cs[k + 1], K.NOMES[k])
        sfx((cs[k], "pop", 0.8))
    sfx((t, "door_open", 0.6), (w(3, "rosa"), "sparkle", 0.6))

    # 4. Monday the black one vanished, Tuesday the grey one, Wednesday the beige one
    d = [at(4), at(4, "terça"), at(4, "quarta"), B1[4]]
    for k in range(3):
        a, b = d[k], w(4, 1 + 4 * k) - 0.08
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        m = w(4, 3 + 4 * k)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (-372 + 149 * k) * 0.92, y=G - 730, s=0.45)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.05), (480, G - 690, 1.25))
        st.tag(m, d[k + 1], "CADÊ A " + K.NOMES[k] + "?")
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 5. I suspected the cat; I smelled the cat; innocent
    t, a, b = at(5), at(5, "cheirei"), at(5, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 830, G, 0.75, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.scene(a)
    put("nico", a, 220, expr="effort", over=K.gorro, lean=14)
    prop("gato", a, 770, G, 0.95, run=b, flip=-1, eyes=1.0)
    sh(a, b, "r_azul", two(540, G - 20, 1.05), two(520, G - 20, 1.15))
    st.pow(a + 0.1, b, "SNIF SNIF")
    st.scene(b)
    prop("gato", b, 560, G - 100, 1.4, run=B1[5], happy=1.0)
    sh(b, B1[5], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[5], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "whoosh", 0.4), (b, "ding", 0.8))

    # 6. then on Thursday I threw flour in the corridor, and pretended to sleep
    t, a, b = at(6), at(6, "joguei"), at(6, 7)
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("farinha", a, 540, G - 40, 1.05, k=0.0).at(a + 0.1, 0.9, "out", k=1.0)
    put("nico", a, 540, y=G + 40, expr="smug", over=K.gorro, hold=K.saco_farinha, armR=95, elbR=40, z=80)
    sh(a, b, CORR, two(560, G - 40, 1.0), two(560, G - 40, 1.12))
    st.pow(w(6, "farinha"), b, "FARINHA!")
    st.scene(b)
    prop("cama", b, 540, G, 1.05, z=-150)
    put("nico", b, 740, y=G - 100, z=300, expr="smug", blink=1.0, **LYING).at(w(6, "dormi") + 0.2, 0.1, blink=0.0)
    sh(b, B1[6], "calca_noite", two(540, G - 20, 1.15), two(560, G - 10, 1.4))
    st.pow(w(6, "dormi"), B1[6], "ZZZ... NÃO!")
    sfx((t, "cloth", 0.7), (w(6, "farinha"), "whoosh", 0.8), (b, "crickets", 0.6))

    # 7. in the morning there was a print. A penguin's!
    t, a, b = at(7), at(7, "tinha"), at(7, 4)
    st.scene(t)
    prop("farinha", t, 540, G - 40, 1.05)
    prop("patas", t, 540, G - 40, 1.05, run=a)
    sh(t, a, CORR, (540, G - 260, 1.0), (540, G - 100, 1.25))
    st.scene(a)
    prop("pegada", a, 540, 860, 1.3, run=b)
    sh(a, b, "r_azul", CAM)
    st.tag(w(7, "pegada"), b, "PEGADA!")
    st.scene(b)
    dance("pai_j", b, B1[7], 540, passo=0.3, expr="worried", **PINGUIM)
    st.f.shake(b, 0.4, 14)
    sh(b, B1[7], "r_verm", two(540, G - 50, 1.2), two(540, G - 50, 1.35))
    st.pow(w(7, "pinguim"), B1[7], "DE PINGUIM!")
    sfx((t, "bird", 0.5), (a, "ding", 0.5), (b, "boom", 0.8))

    # 8. I followed the flour to the bedroom door. I opened it
    t, a, b = at(8), at(8, "até"), at(8, "abri")
    st.scene(t)
    prop("farinha", t, 540, G - 40, 1.05)
    prop("patas", t, 540, G - 40, 1.05, run=a)
    put("nico", t, 330, y=G + 120, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(t, a, 560)
    sh(t, a, CORR, two(540, G - 20, 1.05))
    st.scene(a)
    prop("porta", a, 740, G)
    put("nico", a, 330, expr="worried", over=K.gorro, armR=80, elbR=10)
    sh(a, b, QUARTO, two(560, G - 50, 1.15), two(620, G - 60, 1.35))
    st.scene(b)
    prop("porta", b, 540, G, 1.25).at(b + 0.05, 0.35, open=1.0)
    sh(b, B1[8], QUARTO, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((t, "step_wood", 0.6), (t + 0.4, "step_wood", 0.6), (t + 0.8, "step_wood", 0.6), (b, "door_open", 1.0))

    # 9. it was my dad, wiggling in the mirror, in MY pants!
    t, a, b = at(9), at(9, "rebolando"), at(9, "com")
    st.scene(t)
    dance("pai_p", t, a, 540)
    sh(t, a, "r_lar", two(540, G - 50, 1.25))
    st.pow(t + 0.1, a, "PAI?!")
    st.scene(a)
    prop("espelho", a, 730, G - 10, 1.0, run=b)
    dance("pai_p", a, b, 330, flip=1, z=30)
    sh(a, b, QUARTO, two(540, G - 80, 1.0), two(560, G - 80, 1.1))
    st.scene(b)
    for n, x, s in (("calca2", 200, 0.85), ("calca3", 880, 0.85), ("calca", 540, 1.2)):
        prop(n, b, x, 860, s, run=B1[9])
    fx(b, "sparkle", B1[9] - b, x=540, y=760, s=2.4)
    sh(b, B1[9], "r_roxo", CAM, (540, 940, 1.12))
    st.tag(b, B1[9], "AS MINHAS CALÇAS!")
    sfx((t, "boom", 0.8), (w(9, "rebolando"), "boing", 0.7), (b, "whoosh", 0.6), (w(9, "calça"), "sparkle", 0.6))

    # 10. "son, now I can breathe!"
    t = at(10)
    st.scene(t)
    prop("espelho", t, 800, G - 10, 0.9, run=B1[10])
    put("pai_p", t, 400, expr="joy", z=30, **OPEN)
    put("nico", t, 120, y=G + 40, s=0.9, expr="shock", over=K.gorro, z=60)
    sh(t, B1[10], QUARTO, two(480, G - 60, 1.05), two(440, G - 60, 1.2))
    st.bub("AGORA EU|RESPIRO!", t, B1[10], 540, 330, who="pai_p")
    sfx((t, "ui_pop", 0.6), (w(10, "respiro"), "whoosh", 0.5))

    # 11. and it really doesn't: soft sweatpants, elastic and drawstring, front pocket, wide leg down to the trainers
    t = at(11)
    mo, mm, ci, co, bo, pe, te = (at(11, k) for k in (4, "molinho", 7, "cordão", "tem", 17, "até"))
    bo = w(11, "bolso") - 0.25
    st.scene(t)
    put("pai_p", t, 540, expr="joy", **UP)
    fx(t, "rays", mo - t, x=540, y=G - 300)
    sh(t, mo, SALA, two(540, G + 10, 1.2), two(540, G + 60, 1.45))
    st.pow(t + 0.1, mo, "NÃO ESMAGA NADA!")
    st.scene(mo)
    p = prop("calca", mo, 540, 880, 1.5, run=ci, cor=1.0, tenis=1.0)
    fx(mo, "sparkle", ci - mo, x=540, y=800, s=2.4)
    sh(mo, mm, "r_lar", CAM)
    sh(mm, ci, "r_lar", (540, 900, 1.0), (540, 840, 1.08))
    st.tag(w(11, "moletom"), mm, "MOLETOM")
    st.tag(mm, ci, "MOLINHO!")
    st.scene(ci)
    p = prop("calca", ci, 540, 1040, 1.65, run=co, cor=2.0)
    p.at(ci + 0.2, 0.3, "back", st=1.0).at(w(11, "elástico"), 0.2, st=0.0).at(w(11, "elástico") + 0.25, 0.25, "back", st=0.9)
    sh(ci, co, "r_azul", (540, 860, 1.0), (540, 760, 1.12))
    st.tag(w(11, "elástico"), co, "ELÁSTICO")
    st.scene(co)
    prop("calca", co, 540, 1100, 2.4, run=bo, cor=1.0)
    sh(co, bo, "r_roxo", (540, 860, 1.0), (540, 700, 1.3))
    st.tag(w(11, "cordão"), bo, "+ CORDÃO")
    st.scene(bo)
    prop("calca", bo, 540, 1100, 2.4, run=pe, cor=5.0, mao=1.0)
    sh(bo, pe, "r_verde", (600, 840, 1.0), (690, 700, 1.3))
    st.tag(w(11, "bolso"), pe, "BOLSO NA FRENTE")
    st.scene(pe)
    prop("calca", pe, 540, 830, 1.5, run=B1[11], cor=2.0, tenis=1.0)
    sh(pe, te, "r_amar", CAM, (540, 900, 1.1))
    sh(te, B1[11], "r_amar", (540, 1050, 1.7), (540, 1080, 1.95))
    st.tag(w(11, "larguinha"), te, "PERNA LARGUINHA")
    st.tag(te, B1[11], "ATÉ O TÊNIS")
    sfx((t, "ding", 0.6), (mo, "pop", 0.7), (mm, "cloth", 0.7), (ci + 0.2, "boing", 0.7), (co, "pop", 0.7), (bo, "pop", 0.7), (pe, "pop", 0.7), (te, "step_wood", 0.6))

    # 12. and the egg-crusher? It became a floor cloth!
    t, a = at(12), at(12, "virou")
    st.scene(t)
    prop("justa", t, 540, 880, 1.4, run=a)
    sh(t, a, "r_roxo", CAM, (540, 940, 1.08))
    st.tag(t, a, "E A ESMAGA OVOS?")
    st.scene(a)
    prop("rodo", a, 540, G + 20, 1.1, run=B1[12])
    sh(a, B1[12], SALA, (540, G - 330, 1.05), (540, G - 290, 1.2))
    st.pow(w(12, "pano"), B1[12], "PANO DE CHÃO!")
    sfx((t, "ui_question", 0.6), (a, "cloth", 0.8), (w(12, "pano"), "boing", 0.7))

    # 13. I gave up; I went to the orange cart and ordered one for each
    t, a, b = at(13), at(13, "entrei"), at(13, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    p = prop("cel", a, 540, 790, 1.05)
    for k, q in enumerate((a + (b - a) * j / 5 for j in range(5))):
        p.at(q, 0, cor=float((0, 1, 2, 3, 4)[k]), n=float(1 + k // 2))
        sfx((q, "ui_pop", 0.5))
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    for n, x in (("vo_n", 260), ("pai_p", 540), ("mae_n", 820)):
        put(n, b, x, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[13], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(13, "uma"), B1[13], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 14. mystery solved, right? No! I counted again: black, grey, beige, white, brown. Where's the pink one?
    t, a, b, c, e = at(14), at(14, "não"), at(14, "contei"), at(14, "preta"), at(14, "cadê")
    st.scene(t)
    put("nico", t, 540, expr="proud", over=K.gorro, **HIPS)
    sh(t, a, QUARTO, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.tag(w(14, "resolvido"), a, "RESOLVIDO?")
    st.scene(a)
    put("nico", a, 540, expr="shock", over=K.gorro, **UP)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_verm", cl(540, "nico", 1.5))
    st.scene(b)
    put("nico", b, 540, expr="worried", over=K.gorro, hold=K.lupa, **HOLD)
    sh(b, c, QUARTO, cl(540, "nico", 1.2))
    st.scene(c)
    p = prop("arm", c, 540, G, 0.92, fora=32.0)
    for k, n in enumerate(("preta", "cinza", "bege", "branca", "marrom")):
        p.at(w(14, n), 0, conta=float(k + 1))
        sfx((w(14, n), "ui_pop", 0.7))
    m = at(14, "branca")
    sh(c, m, QUARTO, (540, G - 620, 1.0), (520, G - 660, 1.1))
    sh(m, e, QUARTO, (620, G - 680, 1.25), (640, G - 690, 1.4))
    st.scene(e)
    prop("calca", e, 540, 860, 1.6, run=B1[14], cor=5.0, some=1.0)
    st.f.shake(w(14, "rosa"), 0.4, 14)
    sh(e, B1[14], "r_rosa", CAM, (540, 940, 1.15))
    st.tag(e, B1[14], "CADÊ A ROSA?")
    sfx((w(14, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(14, "rosa"), "boom", 0.7))

    # 15. then the curtain sneezed. I pulled it. It was the cat! In the pink pants!
    t, a, b, c = at(15), at(15, "puxei"), at(15, "era"), at(15, "de")
    m = w(15, "espirrou")
    st.scene(t)
    cortina(t, 260, a).at(m, 0.05, treme=1.0).at(m + 0.4, 0.05, treme=0.0)
    put("nico", t, 780, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=430, y=G - 560, s=1.6)
    sh(t, a, SALA, two(520, G - 90, 1.05), two(480, G - 90, 1.15))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    prop("gato2", a, 380, G, 0.85, run=b, flip=1, eyes=1.0)
    prop("cortina", a, 260, G + 6, run=b, z=-100).at(a + 0.05, 0.3, "out", ab=1.0)
    put("nico", a, 830, expr="shock", flip=-1, over=K.gorro, armR=95, elbR=10)
    sh(a, b, SALA, two(540, G - 60, 1.05))
    st.scene(b)
    prop("gato", b, 520, G - 150, 1.5, run=c, eyes=1.0, roupa=C.gato_rosa)
    sh(b, c, "r_amar", (560, G - 520, 1.15), (580, G - 520, 1.3))
    st.pow(b + 0.05, c, "O GATO?!")
    st.scene(c)
    prop("gato", c, 530, G - 150, 1.5, run=B1[15], happy=1.0, roupa=C.gato_rosa)
    fx(c, "sparkle", B1[15] - c, x=540, y=G - 400, s=2.0)
    sh(c, B1[15], "r_verde", (540, G - 440, 1.0), (540, G - 420, 1.12))
    st.tag(c, B1[15], "DE CALÇA ROSA!")
    sfx((m, "puf", 0.9), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(15, "rosa"), "sparkle", 0.7))

    # 16. comment just the colour you'd hide from your family
    t = at(16)
    st.scene(t)
    put("nico_c", t, 540, expr="joy", **UP)
    p = prop("com", t, 540, 640, 1.05)
    k, i = t, 0
    while k < B1[16] - 0.1:
        p.at(k, 0, k=float(i % 6))
        k, i = k + 0.28, i + 1
    sh(t, B1[16], QUARTO, two(540, G - 60, 1.0), two(540, G - 60, 1.06))
    st.tag(t, B1[16], "COMENTA A COR!")
    sfx((t, "ui_pop", 0.7), (w(16, "cor"), "ding", 0.6))

    # 17. and look at the curtain back at the start: the cat was there all along! And there was I, shouting...
    t, a, b = at(17), at(17, "ele"), at(17, 13)
    st.scene(t)
    start(t, a)
    prop("luz", t, 150, G - 60, 0.4, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(330, G + 100, 1.35))
    st.tag(t + 0.1, a, "OLHA A CORTINA!")
    st.scene(a)
    cortina(a, 540, b, 1.1)
    prop("luz", a, 540, G - 70, 0.8, a=0.7, z=-260, run=b)
    sh(a, b, SALA, (560, G - 260, 1.4), (600, G - 150, 2.0))
    st.tag(w(17, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(17, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((6,), "dark"), ((9,), "epic"), ((14,), "dark"), ((16,), "light")])
