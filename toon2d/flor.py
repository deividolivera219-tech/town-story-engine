"""'Tia, cade as minhas calcas?': who is taking the flower sweatpants? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import flor_art as F
from . import gato_art as GA
from . import invisivel_art as IN
from .datas import BASE, G, HOLD, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
SALA, CAMPO, QUARTO = "flor_sala", "flor_campo", "calca_quarto"
CAM = (540, 960, 1.0)
TIME = (("tia_f", 230), ("mae_f", 540), ("viz_f", 850))
DURO = dict(armL=4, armR=4, elbL=0, elbR=0)                    # stiff, pretending to be a thing


def build():
    cal = dict(cor=0.0, tenis=0.0, some=0.0, ph=0.0, mao=0.0)
    st = Stage("flor", dict(
        BASE,
        calca=(F.calca, dict(cal, z=50)), calca2=(F.calca, dict(cal, z=40)), calca3=(F.calca, dict(cal, z=40)),
        arm=(F.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        cartao=(F.cartao, dict(ph=0.0, z=60)),
        vaso=(F.vaso, dict(z=-110)),
        trave=(F.trave, dict(rede=0.0, z=-150)),
        bola=(IN.bola, dict(rot=0.0, z=70)),
        cel=(F.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(GA.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def planta(t, x=185, s=0.8):
        """Uncle pretending to be the pot plant."""
        prop("vaso", t, x, G + 6, s)
        return put("tio_f", t, x, y=G - 40, s=s, over=F.planta, z=-120, **DURO)

    def start(t):
        planta(t)
        put("tia_f", t, 880, y=G - 40, s=0.76, expr="worried", z=-60, flip=-1)
        return put("nico", t, 520, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def dribla(n, t0, t1, x0, x1):
        """Runs with the ball at the feet."""
        put(n, t0, x0, expr="joy").walk(t0, t1, x1, "run")
        prop("bola", t0, x0 + 130, G - 36, 0.6).at(t0, t1 - t0, "out", x=x1 + 150, rot=540)

    def trio(t, t1, k, falta=False):
        """Pairs of colour k; falta = the second one is only a ghost."""
        for n, x in (("calca2", 280), ("calca3", 800)):
            prop(n, t, x, 880, 0.75, run=t1, cor=float(k), some=1.0 if falta and n == "calca3" else 0.0)
            st.f.props[n].at(t + 0.01, 0.2, "back", s=0.94)

    # 0. aunt! where are my trousers?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("calca", a, 540, 690, 1.0, run=B1[0], some=1.0)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.12))
    st.rule(0.05, B1[0], "CADÊ AS MINHAS CALÇAS?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "calças"), "boom", 0.6))

    # 1. "it wasn't me, nephew!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    planta(t)
    put("tia_f", t, 640, expr="worried", **OPEN)
    sh(t, a, SALA, two(520, G - 60, 1.05), two(560, G - 90, 1.2))
    st.bub("NÃO FUI EU,|SOBRINHO!", t, a, 600, 330, who="tia_f")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had four sweatpants with flowers: two grey and two black
    t, a, b, c = at(2), at(2, "com"), at(2, "duas"), at(2, "e")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.25))
    st.tag(w(2, "quatro"), a, "4 CALÇAS DE MOLETOM")
    st.scene(a)
    prop("calca", a, 760, 660, 2.3, run=b, cor=1.0)
    sh(a, b, "r_amar", CAM, (540, 1000, 1.2))
    st.tag(a, b, "COM FLOR!")
    for q0, q1, k, bg, name in ((b, c, 0, "r_roxo", "2 CINZAS"), (c, B1[2], 1, "r_lar", "2 PRETAS")):
        st.scene(q0)
        trio(q0, q1, k)
        sh(q0, q1, bg, CAM, (540, 960, 1.04))
        st.tag(q0, q1, name)
        sfx((q0, "pop", 0.8))
    sfx((t, "door_open", 0.6), (a, "cloth", 0.8), (w(2, "flor"), "sparkle", 0.6))

    # 3. Monday a grey one vanished, Tuesday a black one, Wednesday another grey one
    d, fora = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]], (0, 1, 5, 7)
    for k in range(3):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        x = 540 + (2 * (0, 2, 1)[k] - 3) * 447 / 4 * 0.92
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(fora[k])).at(m, 0, fora=float(fora[k + 1]))
        fx(m, "puf", 0.45, x=x, y=G - 730, s=0.5)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.08), (520, G - 700, 1.2))
        st.tag(m, d[k + 1], ("SUMIU UMA CINZA!", "SUMIU UMA PRETA!", "SUMIU OUTRA CINZA!")[k])
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. I suspected the cat, again; he didn't even blink; innocent
    t, a, b = at(4), at(4, "ele"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 800, G, 0.85, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.pow(w(4, "novo"), a, "DE NOVO!")
    st.scene(a)
    prop("gato", a, 440, G - 60, 1.5, run=b, eyes=1.0)
    sh(a, b, "r_verde", (560, G - 440, 1.05), (650, G - 480, 1.6))
    st.tag(w(4, "nem"), b, "NEM PISCOU")
    st.scene(b)
    prop("gato", b, 540, G - 100, 1.4, run=B1[4], happy=1.0)
    sh(b, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "rise", 0.4), (b, "ding", 0.8))

    def armado(t, expr, **kw):
        """Him on a hanger in the wardrobe, among the clothes."""
        prop("arm", t, 540, G, 0.92, fora=7.0)
        return put("nico", t, 420, y=G - 500, s=0.82, expr=expr, over=F.cabide, z=600, **dict(DURO, **kw))

    # 5. then on Thursday I got into the wardrobe, and pretended to be clothes
    t, a, b = at(5), at(5, "entrei"), at(5, "e")
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    armado(a, "smug").at(a, 0, y=G - 440, s=0.6).at(a + 0.02, 0.3, "back", y=G - 500, s=0.82)
    sh(a, b, QUARTO, (540, G - 560, 1.0), (500, G - 640, 1.15))
    st.scene(b)
    p = armado(b, "neutral")
    for k in range(3):
        p.at(b + 0.35 * k, 0.3, lean=(5, -5, 0)[k])
    sh(b, B1[5], QUARTO, (460, G - 700, 1.4), (430, G - 740, 1.75))
    st.tag(w(5, "roupa") - 0.1, B1[5], "SOU UMA ROUPA")
    sfx((t, "cloth", 0.7), (a, "door_open", 0.6), (b, "metal", 0.4))

    # 6. in the small hours the door opened, and I got a red card! And in this house a red card has only one owner
    t, q, a, b, m = at(6), at(6, 2), at(6, 5), at(6, 11), at(6, "só")
    st.scene(t)
    armado(t, "worried")
    sh(t, q, "calca_noite", (460, G - 660, 1.2), (460, G - 680, 1.3))
    st.scene(q)
    prop("porta", q, 540, G - 30, 1.25).at(q + 0.15, 0.45, open=1.0)
    sh(q, a, "calca_noite", (540, G - 480, 1.0), (540, G - 480, 1.12))
    st.scene(a)
    prop("cartao", a, 540, 820, 0.4, run=b).at(a + 0.01, 0.3, "back", s=1.6)
    st.f.shake(w(6, "cartão"), 0.4, 14)
    sh(a, b, "r_amar", CAM, (540, 940, 1.1))
    st.tag(w(6, "cartão"), b, "CARTÃO VERMELHO!")
    st.scene(b)
    put("nico", b, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(b, m, "r_roxo", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("tia_f", m, 500, expr="smug", armL=40, elbL=-110, armR=150, elbR=10, hold=F.cartao_mao)
    sh(m, B1[6], "r_verm", two(540, G - 80, 1.1), two(540, G - 80, 1.25))
    st.pow(w(6, "dona"), B1[6], "A TIA!")
    sfx((t, "crickets", 0.5), (q, "door_open", 0.8), (w(6, "cartão"), "boom", 0.8), (b, "rise", 0.6), (w(6, "dona"), "boom", 0.8))

    # 7. I heard a whistle and ran to the little pitch. I looked
    t, a, b = at(7), at(7, "e"), at(7, "olhei")
    st.scene(t)
    put("nico", t, 540, expr="worried", over=K.gorro, armR=150, elbR=-100)
    sh(t, a, SALA, cl(540, "nico", 1.2), cl(540, "nico", 1.35))
    st.pow(w(7, "apito"), a, "PRIIII!")
    st.scene(a)
    put("nico", a, 160, expr="effort", over=K.gorro).walk(a, b, 760, "run")
    sh(a, b, CAMPO, two(500, G - 60, 1.0), two(580, G - 60, 1.1))
    st.scene(b)
    put("nico", b, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(b, B1[7], CAMPO, cl(540, "nico", 1.4), cl(540, "nico", 1.8))
    sfx((w(7, "apito"), "fiiiu", 0.8), (a, "step_grass", 0.6), (a + 0.3, "step_grass", 0.6), (a + 0.6, "step_grass", 0.6), (b, "rise", 0.6))

    # 8. it was my aunt, my mum and the neighbour, playing football in MY trousers!
    t, a, b, c, e = at(8), at(8, 4), at(8, "e"), at(8, "jogando"), at(8, "com")
    for p, q, (n, _) in zip((t, a, b), (a, b, c), TIME):
        st.scene(p)
        dribla(n, p, q, 330, 620)
        sh(p, q, CAMPO, two(540, G - 40, 1.2))
        sfx((p, "whoosh", 0.7))
    st.scene(c)
    for i, (n, x) in enumerate(TIME):
        put(n, c, x, s=0.88, expr="joy", **UP).at(c + 0.1 * i, 0.2, jump=60).at(c + 0.1 * i + 0.2, 0.2, jump=0)
    prop("bola", c, 300, G - 60, 0.6).at(c, (e - c) / 2, "out", x=540, y=G - 640, rot=300).at((c + e) / 2, (e - c) / 2, x=790, y=G - 60, rot=600)
    sh(c, e, CAMPO, two(540, G - 60, 0.98))
    st.pow(w(8, "bola"), e, "JOGANDO BOLA!")
    st.scene(e)
    for n, x, y, s, k in (("calca2", 215, 1000, 0.78, 1.0), ("calca3", 865, 1000, 0.78, 0.0), ("calca", 540, 830, 1.12, 0.0)):
        prop(n, e, x, y, s, run=B1[8], cor=k)
    fx(e, "sparkle", B1[8] - e, x=540, y=760, s=2.4)
    sh(e, B1[8], "r_roxo", CAM, (540, 940, 1.06))
    st.tag(e, B1[8], "AS MINHAS CALÇAS!")
    sfx((c, "applause", 0.5), (e, "boom", 0.8), (w(8, "calças"), "sparkle", 0.6))

    # 9. and she even shouted: "get out of the box, nephew!"
    t, a = at(9), at(9, "sai")
    st.scene(t)
    dribla("tia_f", t, a, 460, 740)
    put("nico", t, 220, y=G + 40, expr="shock", over=K.gorro, z=60)
    sh(t, a, CAMPO, two(500, G - 40, 1.1))
    st.scene(a)
    put("tia_f", a, 540, expr="angry", armL=40, elbL=-110, armR=95, elbR=0)
    prop("bola", a, 330, G - 36, 0.6)
    sh(a, B1[9], CAMPO, two(540, G - 40, 1.1), two(540, G - 40, 1.3))
    st.bub("SAI DA ÁREA,|SOBRINHO!", a, B1[9], 540, 330, who="tia_f")
    sfx((a, "fiiiu", 0.7), (w(9, "área"), "boing", 0.6))

    # 10. and they did look nice: sweatpants, really baggy, a flower on the leg and one on the thigh, side pockets, a drawstring
    t = at(10)
    je, la, fl, co, bo, ci, cd = at(10, "é"), at(10, "bem"), at(10, "tem"), at(10, 12), at(10, 16), at(10, 20), at(10, "cordão")
    st.scene(t)
    put("nico_f1", t, 540, expr="joy", **UP)
    fx(t, "rays", je - t, x=540, y=G - 300)
    sh(t, je, SALA, two(540, G + 10, 1.2), two(540, G + 50, 1.45))
    st.pow(t + 0.1, je, "BONITA!")
    st.scene(je)
    prop("calca", je, 540, 880, 1.45, run=fl, cor=0.0, tenis=1.0)
    sh(je, la, "r_azul", CAM)
    sh(la, fl, "r_azul", (540, 960, 1.0), (540, 930, 1.12))
    st.tag(w(10, "moletom"), la, "MOLETOM")
    st.tag(la, fl, "BEM LARGONA")
    st.scene(fl)
    prop("calca", fl, 540, 860, 1.45, run=bo, cor=1.0)
    sh(fl, co, "r_rosa", (420, 1080, 1.5), (380, 1120, 1.9))
    sh(co, bo, "r_rosa", (700, 800, 1.7), (720, 770, 2.1))
    st.tag(w(10, "flor"), co, "FLOR NA PERNA")
    st.tag(co, bo, "FLOR NA COXA")
    st.scene(bo)
    prop("calca", bo, 540, 1220, 2.2, run=ci, cor=0.0, mao=1.0)
    sh(bo, ci, "r_verde", (500, 860, 1.0), (380, 800, 1.3))
    st.tag(w(10, "bolso"), ci, "BOLSO DOS LADOS")
    st.scene(ci)
    prop("calca", ci, 540, 1330, 2.5, run=B1[10], cor=1.0)
    sh(ci, cd, "r_lar", (540, 900, 1.0), (540, 860, 1.2))
    sh(cd, B1[10], "r_lar", (540, 800, 1.5), (540, 800, 1.7))
    st.tag(cd, B1[10], "COM CORDÃO")
    sfx((t, "ding", 0.6), (je, "pop", 0.7), (la, "cloth", 0.7), (fl, "pop", 0.7), (co, "pop", 0.7), (fl + 0.3, "sparkle", 0.5), (bo, "pop", 0.7), (ci, "pop", 0.7), (cd, "ding", 0.6))

    # 11. my aunt shot from midfield, and it was a goal! The whole pitch cheered!
    t, v, a = at(11), at(11, "lá"), at(11, "o")
    q, g = w(11, "chutou") + 0.1, w(11, "gol") - 0.05
    st.scene(t)
    put("tia_f", t, 180, expr="effort").walk(t, q - 0.12, 400, "run").at(q - 0.1, 0.08, legR=-30).at(q, 0.1, legR=78, lean=-14)
    prop("bola", t, 545, G - 36, 0.6).at(q + 0.05, v + 0.12 - q, "lin", x=1500, y=G - 420, rot=700)
    fx(q + 0.05, "dust", 0.4, x=520, y=G, s=1.0)
    sh(t, v + 0.1, CAMPO, two(500, G - 60, 1.1))
    v += 0.1
    st.scene(v)
    prop("trave", v, 540, G - 10, 1.15).at(g, 0.12, rede=1.0).at(g + 0.3, 0.3, rede=0.3)
    prop("bola", v, -260, G - 60, 0.9).at(v, (g - v) * 0.6, "out", x=300, y=G - 760, rot=400).at(v + (g - v) * 0.6, (g - v) * 0.4, x=690, y=G - 380, s=0.6, rot=700).at(g + 0.1, 0.35, x=660, y=G - 46)
    st.f.shake(g, 0.4, 14)
    sh(v, a, CAMPO, (540, G - 360, 1.0), (560, G - 340, 1.12))
    st.pow(g, a, "GOOOL!")
    st.scene(a)
    for n, x in (("mae_f", 250), ("nico", 540), ("viz_f", 830)):
        put(n, a, x, expr="joy", **UP)
    fx(a, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(a, B1[11], CAMPO, two(540, G - 40, 1.0), two(540, G - 40, 1.1))
    sfx((q, "punch", 0.8), (q + 0.1, "whoosh", 0.8), (g, "boom", 0.8), (a, "applause", 0.9))

    # 12. I gave up; I went to the orange cart and ordered one for each
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    p = prop("cel", a, 540, 790, 1.05)
    for k in range(3):
        q = a + (b - a) * k / 3
        p.at(q, 0, cor=float(k % 2), n=float(1 + k))
        sfx((q, "ui_pop", 0.5))
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    for n, x in TIME:
        put(n, b, x, s=0.92, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "uma"), B1[12], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: two grey, one black. Where's the other black one?
    t, a, b, c, d, e = at(13), at(13, "não"), at(13, "contei"), at(13, "duas"), at(13, "uma"), at(13, "cadê")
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
    for q0, q1, k, bg, name in ((c, d, 0, "r_roxo", "2 CINZAS"), (d, e, 1, "r_lar", "1 PRETA")):
        st.scene(q0)
        trio(q0, q1, k, falta=k == 1)
        sh(q0, q1, bg, CAM, (540, 960, 1.04))
        st.tag(q0, q1, name)
        sfx((q0, "ui_pop", 0.8))
    st.scene(e)
    prop("calca", e, 540, 860, 1.45, run=B1[13], cor=1.0, some=1.0)
    st.f.shake(w(13, "outra"), 0.4, 14)
    sh(e, B1[13], "r_azul", CAM, (540, 940, 1.12))
    st.tag(e, B1[13], "CADÊ A OUTRA?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "outra"), "boom", 0.7))

    # 14. then the plant sneezed. I pulled the bush. It was my uncle. In the black flower ones!
    t, a, b, c = at(14), at(14, "puxei"), at(14, "era"), at(14, "de")
    m = w(14, "espirrou")
    st.scene(t)
    planta(t, 300, 1.0).at(m, 0.08, lean=14, squash=0.92).at(m + 0.12, 0.25, "back", lean=0, squash=1.0)
    put("nico", t, 780, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=430, y=G - 420, s=1.6)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(500, G - 60, 1.15))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    prop("vaso", a, 300, G + 6, 1.0)
    put("tio_f", a, 300, y=G - 40, expr="shock", z=-120, **DURO)
    put("nico", a, 760, expr="shock", flip=-1, over=K.gorro, hold=F.planta, armR=150, elbR=10)
    sh(a, b, SALA, two(540, G - 60, 1.05))
    st.scene(b)
    put("tio_f", b, 540, expr="worried", armL=30, elbL=-60, armR=30, elbR=-60)
    sh(b, c, "r_amar", cl(540, "tio_f", 1.3), cl(540, "tio_f", 1.5))
    st.scene(c)
    p = put("tio_f", c, 540, expr="joy", **HIPS)
    k, i = c, 0
    while k < B1[14] - 0.4:
        p.at(k, 0.2, lean=8 if i % 2 else -8, jump=34).at(k + 0.2, 0.18, jump=0)
        k, i = k + 0.4, i + 1
    sh(c, B1[14], "r_menta", two(540, G - 20, 1.1), two(540, G + 50, 1.4))
    st.tag(c, B1[14], "DE CALÇA PRETA DE FLOR!")
    sfx((m, "puf", 0.9), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(14, "flor"), "sparkle", 0.7))

    # 15. comment: team grey or team black?
    t, a, b = at(15), w(15, "cinza"), at(15, "ou")
    st.scene(t)
    for n, x, l, q in (("calca2", 285, "nico_f0", a), ("calca3", 795, "nico_f1", w(15, "preta"))):
        p = prop(n, t, x, 640, 0.66, run=B1[15], cor=0.0 if n == "calca2" else 1.0)
        p.at(q, 0.2, "back", s=0.8).at(q + 0.35, 0.2, s=0.66)
        put(l, t, x, y=G - 30, s=0.84, expr="joy", **UP)
        sfx((q, "ding", 0.7))
    sh(t, b, QUARTO, CAM, (540, 960, 1.04))
    sh(b, B1[15], QUARTO, (540, 960, 1.04), CAM)
    st.tag(t, B1[15], "CINZA OU PRETA?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the plant back at the start: he was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ele"), at(16, 12)
    st.scene(t)
    start(t)
    prop("luz", t, 185, G - 260, 0.5, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(360, G - 40, 1.28))
    st.tag(t + 0.1, a, "OLHA A PLANTA!")
    st.scene(a)
    planta(a, 540, 1.0)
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
