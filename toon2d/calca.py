"""'Cade a minha calca?': who is taking the wide-leg pants? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import gato_art as GA
from .datas import BASE, G, HOLD, LYING, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
PULA = dict(armL=125, elbL=40, armR=125, elbR=40)
SALA, DISCO, QUARTO, CORR = "calca_sala", "calca_disco", "calca_quarto", "calca_corredor"
CAM = (540, 960, 1.0)


def build():
    st = Stage("calca", dict(
        BASE,
        calca=(K.calca, dict(cor=1.0, st=0.0, tenis=0.0, some=0.0, ph=0.0, mao=0.0, z=50)),
        calca2=(K.calca, dict(cor=0.0, ph=0.0, z=40)),
        calca3=(K.calca, dict(cor=2.0, ph=0.0, z=40)),
        arm=(K.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        farinha=(K.farinha, dict(k=1.0, peg=0.0, z=-150)),
        pegada=(K.pegada, dict(ph=0.0, z=20)),
        chinelo=(K.chinelo, dict(ph=0.0, z=20)),
        cortina=(K.cortina, dict(pes=1.0, ab=0.0, ph=0.0, treme=0.0, z=-200)),
        globo=(K.globo, dict(ph=0.0, z=-60)),
        tam=(K.tamanhos, dict(n=0.0, z=60)),
        cel=(K.celular, dict(cor=0.0, n=1.0, z=60)),
        com=(K.comentario, dict(k=0.0, z=900)),
        gato=(GA.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def start(t, t1, mae="worried"):
        """The opening picture, with the pink hem under the curtain."""
        prop("cortina", t, 150, G + 6, run=t1)
        put("mae_n", t, 850, y=G - 40, s=0.72, expr=mae, z=-60, flip=-1)
        return put("nico", t, 480, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    # 0. mum! where are my pants?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t, a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("calca", a, 540, 680, 1.05, run=B1[0], some=1.0, cor=1.0)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", (540, 960, 1.0), (540, 960, 1.12))
    st.rule(0.05, B1[0], "CADÊ A MINHA CALÇA?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "calça"), "boom", 0.6))

    # 1. "it wasn't me, boy!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    prop("cortina", t, 60, G + 6, run=a)
    put("mae_n", t, 560, expr="worried", **OPEN)
    sh(t, a, SALA, two(540, G - 60, 1.1), two(560, G - 90, 1.3))
    st.bub("NÃO FUI EU,|MENINO!", t, a, 600, 330, who="mae_n")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had six wide-leg pants: black, grey, beige, white, brown and pink
    t, a = at(2), at(2, "preta")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 700, 1.3))
    st.tag(w(2, "wide"), a, "6 CALÇAS WIDE LEG")
    cs = [at(2, n) for n in ("preta", "cinza", "bege", "branca", "marrom", "rosa")] + [B1[2]]
    for k, bg in enumerate(("r_amar", "r_roxo", "r_menta", "r_azul", "r_lar", "r_verde")):
        st.scene(cs[k])
        prop("calca", cs[k], 540, 860, 1.5, run=cs[k + 1], cor=float(k), tenis=1.0).at(cs[k], 0, s=1.2)
        st.f.props["calca"].at(cs[k] + 0.01, 0.2, "back", s=1.5)
        sh(cs[k], cs[k + 1], bg, CAM)
        st.tag(cs[k], cs[k + 1], K.NOMES[k])
        sfx((cs[k], "pop", 0.8))
    sfx((t, "door_open", 0.6), (w(2, "rosa"), "sparkle", 0.6))

    # 3. Monday the black one vanished, Tuesday the grey one, Wednesday the beige one
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(3):
        a, b = d[k], w(3, 1 + 4 * k) - 0.08
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        m = w(3, 3 + 4 * k)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (-372 + 149 * k) * 0.92, y=G - 730, s=0.45)
        sh(b, d[k + 1], QUARTO, (430, G - 640, 1.2), (400, G - 690, 1.45))
        st.tag(m, d[k + 1], "CADÊ A " + K.NOMES[k] + "?")
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. I suspected the cat; I smelled the cat; innocent
    t, a, b = at(4), at(4, "cheirei"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 830, G, 0.75, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.scene(a)
    put("nico", a, 220, expr="effort", over=K.gorro, lean=14)
    prop("gato", a, 770, G, 0.95, run=b, flip=-1, eyes=1.0)
    sh(a, b, "r_verde", two(540, G - 20, 1.05), two(520, G - 20, 1.15))
    st.pow(a + 0.1, b, "SNIF SNIF")
    st.scene(b)
    prop("gato", b, 560, G - 100, 1.4, run=B1[4], happy=1.0)
    sh(b, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "whoosh", 0.4), (b, "ding", 0.8))

    # 5. then on Thursday I threw flour in the corridor, and pretended to sleep
    t, a, b = at(5), at(5, "joguei"), at(5, 7)
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("farinha", a, 540, G - 40, 1.05, k=0.0).at(a + 0.1, 0.9, "out", k=1.0)
    put("nico", a, 540, y=G + 40, expr="smug", over=K.gorro, hold=K.saco_farinha, armR=95, elbR=40, z=80)
    sh(a, b, CORR, two(560, G - 40, 1.0), two(560, G - 40, 1.12))
    st.pow(w(5, "farinha"), b, "FARINHA!")
    st.scene(b)
    prop("cama", b, 540, G, 1.05, z=-150)
    put("nico", b, 740, y=G - 100, z=300, expr="smug", blink=1.0, **LYING).at(w(5, "dormi") + 0.2, 0.1, blink=0.0)
    sh(b, B1[5], "calca_noite", two(540, G - 20, 1.15), two(560, G - 10, 1.4))
    st.pow(w(5, "dormi"), B1[5], "ZZZ... NÃO!")
    sfx((t, "cloth", 0.7), (w(5, "farinha"), "whoosh", 0.8), (b, "crickets", 0.6))

    # 6. in the morning there was a print. A slipper! and in this house slippers have only one owner
    t, a, b, c = at(6), at(6, "tinha"), at(6, 4), at(6, 6)
    m = at(6, "só")
    st.scene(t)
    prop("farinha", t, 540, G - 40, 1.05, peg=5.0)
    sh(t, a, CORR, (540, G - 260, 1.0), (540, G - 100, 1.25))
    st.scene(a)
    prop("pegada", a, 540, 860, 1.3, run=b)
    sh(a, b, "r_azul", CAM)
    st.tag(w(6, "pegada"), b, "PEGADA!")
    st.scene(b)
    prop("chinelo", b, 540, 850, 1.5, run=c)
    st.f.shake(b, 0.4, 14)
    sh(b, c, "r_amar", CAM, (540, 960, 1.15))
    st.tag(b + 0.05, c, "DE CHINELO!")
    st.scene(c)
    put("nico", c, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(c, m, "r_roxo", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("mae_n", m, 540, expr="angry", hold=lambda cv, x, y: K.chinelo(cv, x, y - 90, 0.42), armR=140, elbR=20, armL=40, elbL=-110)
    sh(m, B1[6], "r_verm", cl(540, "mae_n", 1.1), cl(540, "mae_n", 1.3))
    st.pow(w(6, "dona"), B1[6], "A MÃE!")
    sfx((t, "bird", 0.5), (a, "ding", 0.5), (b, "boom", 0.8), (c, "rise", 0.6), (w(6, "dona"), "boom", 0.8))

    # 7. I followed the flour to the living-room door. I opened it
    t, a, b = at(7), at(7, "até"), at(7, "abri")
    st.scene(t)
    prop("farinha", t, 540, G - 40, 1.05, peg=5.0)
    put("nico", t, 330, y=G + 120, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(t, a, 560)
    sh(t, a, CORR, two(540, G - 20, 1.05))
    st.scene(a)
    prop("porta", a, 740, G)
    put("nico", a, 330, expr="worried", over=K.gorro, armR=80, elbR=10)
    sh(a, b, SALA, two(560, G - 50, 1.15), two(620, G - 60, 1.35))
    st.pow(w(7, "porta"), b, "TUM TIS TUM")
    st.scene(b)
    prop("globo", b, 540, 450, 1.0, run=B1[7])
    prop("porta", b, 540, G, 1.25, open=1.0)
    sh(b, B1[7], DISCO, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((t, "step_wood", 0.6), (t + 0.4, "step_wood", 0.6), (t + 0.8, "step_wood", 0.6), (b, "door_open", 1.0))

    def dance(n, t0, t1, x, **kw):
        """Bounces side to side with the arms up, on the beat."""
        p = put(n, t0, x, expr="joy", **dict(PULA, **kw))
        k, i = t0, 0
        while k < t1 - 0.2:
            up = i % 2
            p.at(k, 0.2, lean=9 if up else -9, jump=34, armL=160 if up else 95, armR=95 if up else 160).at(k + 0.2, 0.18, jump=0)
            k, i = k + 0.4, i + 1
        return p

    # 8. it was my mum, my gran and the neighbour doing zumba in MY pants!
    t, a, b, c, e = at(8), at(8, 4), at(8, "e"), at(8, "fazendo"), at(8, "as")
    for p, q, n in ((t, a, "mae_n"), (a, b, "vo_n"), (b, c, "viz_n")):
        st.scene(p)
        prop("globo", p, 540, 450, 1.0, run=q)
        dance(n, p, q, 540)
        sh(p, q, DISCO, two(540, G - 40, 1.25))
        sfx((p, "pop", 0.8))
    st.scene(c)
    prop("globo", c, 540, 450, 1.0, run=e)
    prop("cortina", c, 60, G + 6, run=e)
    for n, x in (("vo_n", 260), ("mae_n", 540), ("viz_n", 820)):
        dance(n, c, e, x, s=0.88, z=20 if n == "mae_n" else 0)
    sh(c, e, DISCO, two(540, G - 60, 0.98))
    st.pow(w(8, "zumba"), e, "ZUMBA!")
    st.scene(e)
    for n, x, s in (("calca2", 200, 0.85), ("calca3", 880, 0.85), ("calca", 540, 1.2)):
        prop(n, e, x, 860, s, run=B1[8])
    fx(e, "sparkle", B1[8] - e, x=540, y=760, s=2.4)
    sh(e, B1[8], "r_roxo", CAM, (540, 940, 1.12))
    st.tag(e, B1[8], "AS MINHAS CALÇAS!")
    sfx((c, "applause", 0.5), (e, "boom", 0.8), (w(8, "calças"), "sparkle", 0.6))

    # 9. and she didn't even stop dancing: "boy, this doesn't squeeze at all!"
    t, a, b = at(9), at(9, "menino"), at(9, "não")
    st.scene(t)
    prop("globo", t, 540, 450, 1.0, run=a)
    dance("mae_n", t, a, 640)
    put("nico", t, 260, y=G + 40, expr="shock", over=K.gorro, z=60)
    sh(t, a, DISCO, two(500, G - 40, 1.15))
    st.scene(a)
    dance("mae_n", a, b, 540)
    sh(a, b, "r_rosa", cl(540, "mae_n", 1.2))
    st.bub("MENINO,|ISSO AQUI...", a, b, 540, 330, who="mae_n")
    st.scene(b)
    p = prop("calca", b, 540, 960, 1.75, run=B1[9], cor=1.0)
    p.at(w(9, "aperta"), 0.25, "back", st=1.0).at(w(9, "aperta") + 0.35, 0.2, st=0.2).at(w(9, "nada"), 0.25, "back", st=1.0)
    sh(b, B1[9], "r_rosa", (540, 860, 1.0), (540, 760, 1.15))
    st.tag(b, B1[9], "NÃO APERTA NADA!")
    sfx((w(9, "aperta"), "boing", 0.8), (w(9, "nada"), "boing", 0.8))

    # 10. and it really doesn't: soft sweatpants, elastic and drawstring, front pocket, wide leg down to the trainers
    t = at(10)
    mo, mm, ci, co, bo, pe, te = (at(10, k) for k in (4, "molinho", 7, "cordão", "tem", 17, "até"))
    bo = w(10, "bolso") - 0.25
    st.scene(t)
    put("nico_c", t, 540, expr="joy", **UP)
    fx(t, "rays", mo - t, x=540, y=G - 300)
    sh(t, mo, SALA, two(540, G + 10, 1.2), two(540, G + 60, 1.45))
    st.pow(t + 0.1, mo, "E NÃO APERTA!")
    st.scene(mo)
    p = prop("calca", mo, 540, 880, 1.5, run=ci, cor=1.0, tenis=1.0)
    fx(mo, "sparkle", ci - mo, x=540, y=800, s=2.4)
    sh(mo, mm, "r_azul", CAM)
    sh(mm, ci, "r_azul", (540, 900, 1.0), (540, 840, 1.08))
    st.tag(w(10, "moletom"), mm, "MOLETOM")
    st.tag(mm, ci, "MOLINHO!")
    st.scene(ci)
    p = prop("calca", ci, 540, 1040, 1.65, run=co, cor=2.0)
    p.at(ci + 0.2, 0.3, "back", st=1.0).at(w(10, "elástico"), 0.2, st=0.0).at(w(10, "elástico") + 0.25, 0.25, "back", st=0.9)
    sh(ci, co, "r_amar", (540, 860, 1.0), (540, 760, 1.12))
    st.tag(w(10, "elástico"), co, "ELÁSTICO")
    st.scene(co)
    prop("calca", co, 540, 1100, 2.4, run=bo, cor=1.0)
    sh(co, bo, "r_roxo", (540, 860, 1.0), (540, 700, 1.3))
    st.tag(w(10, "cordão"), bo, "+ CORDÃO")
    st.scene(bo)
    prop("calca", bo, 540, 1100, 2.4, run=pe, cor=5.0, mao=1.0)
    sh(bo, pe, "r_verde", (600, 840, 1.0), (690, 700, 1.3))
    st.tag(w(10, "bolso"), pe, "BOLSO NA FRENTE")
    st.scene(pe)
    prop("calca", pe, 540, 830, 1.5, run=B1[10], cor=2.0, tenis=1.0)
    sh(pe, te, "r_menta", CAM, (540, 900, 1.1))
    sh(te, B1[10], "r_menta", (540, 1050, 1.7), (540, 1080, 1.95))
    st.tag(w(10, "larguinha"), te, "PERNA LARGUINHA")
    st.tag(te, B1[10], "ATÉ O TÊNIS")
    sfx((t, "ding", 0.6), (mo, "pop", 0.7), (mm, "cloth", 0.7), (ci + 0.2, "boing", 0.7), (co, "pop", 0.7), (bo, "pop", 0.7), (pe, "pop", 0.7), (te, "step_wood", 0.6))

    # 11. gran went down to the floor and came back up! From S to XL, it fitted all three
    t, a, b = at(11), at(11, 9), at(11, "serviu")
    v = at(11, 7)
    st.scene(t)
    prop("globo", t, 540, 450, 1.0, run=a)
    put("vo_n", t, 540, expr="joy", **UP).at(w(11, "desceu"), 0.7, squash=0.55, legL=38, legR=38).at(v, 0.25, "back", squash=1.08, legL=3, legR=3).at(v + 0.3, 0.15, squash=1.0)
    fx(v, "burst", 0.5, x=540, y=G - 500, s=1.4)
    sh(t, v, DISCO, two(540, G - 20, 1.2))
    sh(v, a, DISCO, two(540, G - 40, 1.35))
    st.pow(v, a, "VOLTOU!")
    st.scene(a)
    p = prop("tam", a, 540, 620, 1.1)
    for k, q in enumerate((w(11, "p"), w(11, "p") + 0.16, w(11, "gg") - 0.1, w(11, "gg"))):
        p.at(q, 0, n=float(k + 1))
        sfx((q, "ui_pop", 0.7))
    prop("calca", a, 540, 1080, 1.0, run=b, cor=4.0, tenis=1.0)
    sh(a, b, "r_lar", CAM)
    st.scene(b)
    prop("globo", b, 540, 450, 1.0, run=B1[11])
    for n, x in (("vo_n", 260), ("mae_n", 540), ("viz_n", 820)):
        put(n, b, x, expr="joy", **HIPS)
    sh(b, B1[11], DISCO, two(540, G - 40, 0.98), two(540, G + 40, 1.12))
    st.pow(w(11, "três"), B1[11], "NAS TRÊS!")
    sfx((w(11, "desceu"), "fiiiu_down", 0.6), (v, "boing", 0.8), (v + 0.1, "applause", 0.5), (b, "ding", 0.7))

    # 12. I gave up; I went to the orange cart and ordered one for each
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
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
    for n, x in (("vo_n", 260), ("mae_n", 540), ("viz_n", 820)):
        put(n, b, x, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "uma"), B1[12], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: black, grey, beige, white, brown. Where's the pink one?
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
    p = prop("arm", c, 540, G, 0.92, fora=32.0)
    for k, n in enumerate(("preta", "cinza", "bege", "branca", "marrom")):
        p.at(w(13, n), 0, conta=float(k + 1))
        sfx((w(13, n), "ui_pop", 0.7))
    sh(c, e, QUARTO, (540, G - 620, 1.05), (560, G - 690, 1.3))
    st.scene(e)
    prop("calca", e, 540, 860, 1.6, run=B1[13], cor=5.0, some=1.0)
    st.f.shake(w(13, "rosa"), 0.4, 14)
    sh(e, B1[13], "r_rosa", CAM, (540, 940, 1.15))
    st.tag(e, B1[13], "CADÊ A ROSA?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "rosa"), "boom", 0.7))

    # 14. then the curtain sneezed. I pulled it. It was my dad. In the pink pants!
    t, a, b, c = at(14), at(14, "puxei"), at(14, "era"), at(14, "de")
    st.scene(t)
    prop("cortina", t, 260, G + 6, run=a).at(w(14, "espirrou"), 0.05, treme=1.0).at(w(14, "espirrou") + 0.4, 0.05, treme=0.0)
    put("nico", t, 760, expr="shock", flip=-1, over=K.gorro)
    fx(w(14, "espirrou"), "dust", 0.6, x=400, y=G - 560, s=1.6)
    sh(t, a, SALA, two(520, G - 90, 1.05), two(480, G - 90, 1.15))
    st.pow(w(14, "espirrou"), a, "ATCHIM!")
    st.scene(a)
    put("pai_n", a, 330, expr="shock", z=-250, armL=15, armR=15)
    prop("cortina", a, 260, G + 6, pes=0.0, z=-100).at(a + 0.05, 0.35, "out", ab=1.0)
    put("nico", a, 760, expr="shock", flip=-1, over=K.gorro, armR=95, elbR=10)
    sh(a, b, SALA, two(540, G - 60, 1.05))
    st.scene(b)
    put("pai_n", b, 540, expr="worried", armL=30, elbL=-60, armR=30, elbR=-60)
    sh(b, c, "r_amar", cl(540, "pai_n", 1.3), cl(540, "pai_n", 1.5))
    st.scene(c)
    dance("pai_n", c, B1[14], 540)
    fx(c, "sparkle", B1[14] - c, x=540, y=G - 250, s=2.0)
    sh(c, B1[14], "r_rosa", two(540, G - 20, 1.1), two(540, G + 60, 1.4))
    st.tag(c, B1[14], "DE CALÇA ROSA!")
    sfx((w(14, "espirrou"), "puf", 0.9), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(14, "rosa"), "sparkle", 0.7))

    # 15. comment just the colour you'd hide from your family
    t = at(15)
    st.scene(t)
    put("nico_c", t, 540, expr="joy", **UP)
    p = prop("com", t, 540, 640, 1.05)
    k, i = t, 0
    while k < B1[15] - 0.1:
        p.at(k, 0, k=float(i % 6))
        k, i = k + 0.28, i + 1
    sh(t, B1[15], QUARTO, two(540, G - 60, 1.0), two(540, G - 60, 1.06))
    st.tag(t, B1[15], "COMENTA A COR!")
    sfx((t, "ui_pop", 0.7), (w(15, "cor"), "ding", 0.6))

    # 16. and look at the curtain back at the start: he was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ele"), at(16, 13)
    st.scene(t)
    start(t, a)
    prop("luz", t, 150, G - 60, 0.4, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(330, G + 100, 1.35))
    st.tag(t + 0.1, a, "OLHA A CORTINA!")
    st.scene(a)
    prop("cortina", a, 540, G + 6, 1.1, run=b)
    prop("luz", a, 540, G - 70, 0.8, a=0.7, z=-260, run=b)
    sh(a, b, SALA, (540, G - 260, 1.5), (540, G - 130, 2.1))
    st.tag(w(16, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((8,), "epic"), ((13,), "dark"), ((15,), "light")])
