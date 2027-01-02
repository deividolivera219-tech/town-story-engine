"""'Dad, where is my Timberland?!': it is a yellow work boot, and dad is out parading in it with the baggy jeans. The end runs
back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import bota_art as B
from . import calca_art as K
from . import cidade_art as CA
from . import gato_art as GA
from . import jeans_art as J
from .datas import BASE, G, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
SALA, QUARTO, CORR, RUA = "jeans_sala", "calca_quarto", "calca_corredor", "jeans_praca"
CAM = (540, 960, 1.0)
PRETA, CINZA, AZUL = 0.0, 1.0, 3.0


def build():
    pc = dict(some=0.0, flip=1.0, ph=0.0)
    cb = dict(cor=0.0, ph=0.0)
    st = Stage("bota", dict(
        BASE,
        peca=(B.peca, dict(pc, z=50)), peca2=(B.peca, dict(pc, z=40)), tras=(B.peca, dict(pc, z=-150)),
        combina=(B.combina, dict(cb, z=50)), combina1=(B.combina, dict(cb, z=40)), combina2=(B.combina, dict(cb, z=45)),
        calca=(J.calca, dict(cor=0.0, botas=0.0, some=0.0, ph=0.0, mao=0.0, ab=0.0, z=50)),
        sola=(B.sola, dict(ph=0.0, z=50)), palmilha=(B.palmilha, dict(ph=0.0, z=50)), foto=(B.foto, dict(ph=0.0, z=50)),
        caixa=(B.caixa, dict(ab=0.0, treme=0.0, rabo=1.0, ph=0.0, z=-120)),
        dorme=(B.gato_bota, dict(ph=0.0, acorda=0.0, z=-150)),
        rastro=(B.rastro, dict(n=6.0, z=-140)), cel=(B.celular, dict(cor=0.0, n=1.0, z=60)),
        bus=(CA.onibus, dict(open=0.0, ph=0.0, eyes=0.0, z=-180)),
        gato=(GA.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    pes = lambda x=540, z=2.3: (x, G - 110, z)                              # camera on the boots

    def start(t, t1):
        prop("caixa", t, 190, G + 20, 0.56, run=t1)
        put("pai_n", t, 870, y=G - 40, s=0.74, expr="worried", z=-60, flip=-1)
        return put("nico", t, 520, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def desfila(n, t0, t1, x0, x1, **kw):
        """Struts across, a stomp per step."""
        k = t0
        while k < t1 - 0.25:
            sfx((k, "step_concrete", 0.6))
            k += 0.32
        return put(n, t0, x0, **dict(dict(expr="proud"), **HIPS, **kw)).walk(t0, t1, x1)

    # 0. dad! where is my Timberland?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t, a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("peca", a, 540, 820, 1.1, run=B1[0], some=1.0)
    put("nico", a, 540, y=G + 90, expr="angry", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.14))
    st.rule(0.05, B1[0], "PAI, CADÊ MINHA BOTA?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.7))

    # 1. "what Timberland, son?" All right, it's the yellow work boot! You knew what I meant!
    t, a, b = at(1), at(1, "tá"), at(1, "você")
    st.scene(t)
    put("pai_n", t, 560, expr="worried", **OPEN)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(560, G - 90, 1.2))
    st.bub("QUE TIMBERLAND,|FILHO?", t, a, 590, 330, who="pai_n")
    st.scene(a)
    prop("peca", a, 540, 880, 1.25, run=b)
    fx(a, "sparkle", b - a, x=540, y=800, s=2.4)
    sh(a, b, "r_azul", CAM, (540, 940, 1.1))
    st.tag(w(1, "coturno"), b, "COTURNO AMARELO")
    st.scene(b)
    put("nico", b, 540, expr="angry", **HIPS)
    sh(b, B1[1], "r_lar", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.pow(w(1, "entendeu"), B1[1], "ENTENDEU!")
    sfx((t, "ui_question", 0.6), (a, "pop", 0.8), (b, "thud", 0.7))

    # 2. "I saw nothing!" Liar. You could hear it: clomp, clomp, clomp!
    t, a, b = at(2), at(2, "mentira"), at(2, "dava")
    st.scene(t)
    put("pai_n", t, 540, expr="worried", **OPEN)
    sh(t, a, SALA, cl(540, "pai_n", 1.1), cl(540, "pai_n", 1.25))
    st.bub("NÃO VI|NADA!", t, a, 560, 330, who="pai_n")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, b, "r_verm", cl(540, "nico", 1.4), cl(540, "nico", 1.7))
    st.pow(a + 0.05, b, "MENTIRA!")
    st.scene(b)
    p = prop("peca", b, 540, 900, 1.15)
    for k in (7, 8, 9):
        q = w(2, k)
        p.at(q - 0.12, 0.1, y=800).at(q, 0.06, y=960)
        st.f.shake(q + 0.05, 0.18, 16)
        fx(q + 0.05, "dust", 0.45, x=540, y=1340, s=1.3)
        st.pow(q, w(2, k + 1) if k < 9 else B1[2], "TOC!")
        sfx((q + 0.04, "step_wood", 1.0), (q + 0.04, "thud", 0.7))
    sh(b, B1[2], "r_amar", CAM, (540, 960, 1.06))
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 3. my boot vanished from its box. And so did my baggy jeans!
    t, a = at(3), at(3, 5)
    m = w(3, "sumiu")
    st.scene(t)
    prop("caixa", t, 560, G, 1.0, run=a, ab=1.0, rabo=0.0)
    prop("tras", t, 590, G - 420, 0.72).at(m, 0, x=-3000)
    fx(m, "puf", 0.5, x=590, y=G - 460, s=1.0)
    sh(t, a, QUARTO, (540, G - 360, 1.1), (560, G - 380, 1.3))
    st.tag(m, a, "A BOTA SUMIU!")
    st.scene(a)
    prop("calca", a, 540, 860, 1.35, run=B1[3], some=1.0)
    sh(a, B1[3], "r_roxo", CAM, (540, 940, 1.1))
    st.tag(w(3, "calça"), B1[3], "E A CALÇA TAMBÉM!")
    sfx((t, "cloth", 0.6), (m, "puf", 0.9), (a, "ui_error", 0.6))

    # 4. I suspected the cat; but he has four paws and there are only two boots; innocent
    t, a, b, c = at(4), at(4, "mas"), at(4, 8), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 810, G, 0.8, run=a, flip=-1, eyes=1.0)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.scene(a)
    prop("gato", a, 560, G - 60, 1.3, run=b, eyes=1.0)
    sh(a, b, "r_menta", (560, G - 300, 1.1), (560, G - 160, 1.4))
    st.tag(w(4, "quatro"), b, "4 PATAS")
    st.scene(b)
    prop("peca", b, 300, 800, 0.7, run=c)
    prop("peca2", b, 780, 1060, 0.7, run=c)
    sh(b, c, "r_azul", CAM, (540, 950, 1.06))
    st.tag(w(4, "duas"), c, "2 BOTAS")
    st.scene(c)
    prop("gato", c, 560, G - 100, 1.4, run=B1[4], happy=1.0)
    sh(c, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(c + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "pop", 0.6), (b, "pop", 0.7), (c, "ding", 0.8))

    # 5. then I followed the boot prints to the door. I opened it
    t, a, b = at(5), at(5, "até"), at(5, "abri")
    st.scene(t)
    prop("rastro", t, 620, G - 60, 1.1)
    put("nico", t, 260, y=G + 130, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(t, a, 400)
    sh(t, a, CORR, two(540, G - 20, 1.0), two(560, G + 20, 1.15))
    st.tag(w(5, "pegada"), a, "PEGADA DE BOTA!")
    st.scene(a)
    prop("porta", a, 740, G)
    put("nico", a, 330, expr="worried", over=K.gorro, armR=80, elbR=10)
    sh(a, b, SALA, two(560, G - 50, 1.1), two(620, G - 60, 1.3))
    st.scene(b)
    prop("porta", b, 540, G, 1.25).at(b + 0.03, 0.25, open=1.0)
    sh(b, B1[5], RUA, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((t, "step_wood", 0.6), (t + 0.45, "step_wood", 0.6), (t + 0.9, "step_wood", 0.6), (b, "door_open", 1.0))

    # 6. it was my dad, parading down the street, in baggy jeans, and MY boots!
    t, a, b, c = at(6), at(6, "desfilando"), at(6, "de"), at(6, "e")
    st.scene(t)
    put("pai_b0", t, 540, expr="proud", **HIPS)
    fx(t, "rays", a - t, x=540, y=G - 300)
    sh(t, a, "r_lar", two(540, G + 40, 1.2), two(540, G + 50, 1.35))
    st.pow(t + 0.1, a, "PAI?!")
    st.scene(a)
    desfila("pai_b0", a, b, 240, 640)
    sh(a, b, RUA, two(480, G + 50, 1.15), two(580, G + 50, 1.25))
    st.scene(b)
    prop("combina", b, 540, 800, 1.3, run=c, cor=PRETA)
    sh(b, c, "r_amar", (540, 860, 1.05), (540, 1020, 1.15))
    st.tag(w(6, "calça"), c, "CALÇA LARGA")
    st.scene(c)
    desfila("pai_b0", c, B1[6], 380, 620)
    st.f.shake(w(6, "minha"), 0.3, 14)
    sh(c, B1[6], RUA, pes(430, 2.0), pes(590, 2.5))
    st.pow(w(6, "minha"), B1[6], "MINHA BOTA!")
    sfx((t, "boom", 0.8), (b, "cloth", 0.7), (w(6, "minha"), "boom", 0.8))

    # 7. the whole street stopped! Even the bus stopped!
    t, a = at(7), at(7, "até")
    st.scene(t)
    desfila("pai_b0", t, a, 420, 640, z=50)
    for n, x in (("viz_j", 120), ("avo_j", 960)):
        put(n, t, x, s=0.84, expr="shock", z=-80, flip=1 if x < 540 else -1, **UP)
    sh(t, a, RUA, two(540, G + 60, 1.0), two(540, G + 60, 1.1))
    st.pow(w(7, "parou"), a, "PAROU!")
    st.scene(a)
    m = w(7, 7)
    prop("bus", a, 1500, G - 30, 0.9, run=m).at(a, m - a, "out", x=760)
    put("pai_b0", a, 250, y=G + 60, expr="smug", z=60, **HIPS)
    fx(m, "dust", 0.5, x=420, y=G, s=1.4)
    sh(a, B1[7], RUA, two(540, G + 110, 1.0), two(520, G + 110, 1.1))
    st.pow(m, B1[7], "ATÉ O ÔNIBUS!")
    sfx((t, "laugh_crowd", 0.4), (a, "bus_pass", 0.6), (m, "ui_scratch", 0.8))

    # 8. "son, the jeans get the looks, but the boot is the boss!"
    t, a = at(8), at(8, "mas")
    st.scene(t)
    put("pai_b0", t, 560, expr="joy", **OPEN)
    sh(t, a, RUA, two(540, G + 50, 1.15), two(560, G + 50, 1.25))
    st.bub("A CALÇA CHAMA|ATENÇÃO...", t, a, 570, 330, who="pai_b0")
    st.scene(a)
    put("pai_b0", a, 540, expr="proud", **HIPS).at(w(8, "bota"), 0.12, jump=34).at(w(8, "bota") + 0.12, 0.1, jump=0)
    st.f.shake(w(8, "bota") + 0.2, 0.25, 16)
    sh(a, B1[8], "r_roxo", two(540, G - 50, 1.3), pes(540, 2.5))
    st.tag(a, B1[8], "QUEM MANDA É A BOTA!")
    sfx((t, "ui_pop", 0.6), (a, "whoosh", 0.6), (w(8, "bota") + 0.2, "thud", 0.9))

    # 9. he is right: leather, padded collar, black and yellow laces, thick lugged sole, orange insole
    t, ol, am, cd, so, pa = (at(9, k) for k in (0, 4, 9, 14, 20, 27))
    st.scene(t)
    put("nico", t, 540, expr="smug", **OPEN)
    sh(t, ol, RUA, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.scene(ol)
    prop("foto", ol, 540, 900, 1.05, run=am)
    sh(ol, am, "r_amar", CAM, (540, 940, 1.1))
    st.tag(w(9, "couro"), am, "É DE COURO!")
    st.scene(am)
    p = prop("peca", am, 540, 900, 1.35, run=cd)
    p.at(w(9, "cano") - 0.1, 0.3, x=900, y=1260, s=2.3)
    sh(am, cd, "r_azul", CAM, (540, 960, 1.05))
    st.tag(am, w(9, "cano"), "AMARELA")
    st.tag(w(9, "cano"), cd, "CANO ACOLCHOADO")
    st.scene(cd)
    prop("peca", cd, 590, 1060, 2.2, run=so)
    sh(cd, so, "r_menta", CAM, (540, 960, 1.1))
    st.tag(w(9, "cadarço"), so, "CADARÇO 2 CORES")
    st.scene(so)
    p = prop("sola", so, 540, 900, 1.35, run=pa)
    p.at(w(9, "cheia"), 0.2, "back", s=1.55)
    sh(so, pa, "r_verde", CAM, (540, 930, 1.06))
    st.tag(w(9, "grossa"), pa, "SOLA GROSSA")
    st.scene(pa)
    prop("palmilha", pa, 540, 900, 1.3, run=B1[9]).at(w(9, "palmilha"), 0.2, "back", s=1.5)
    fx(pa, "sparkle", B1[9] - pa, x=540, y=800, s=2.4)
    sh(pa, B1[9], "r_roxo", CAM, (540, 930, 1.06))
    st.tag(w(9, "palmilha"), B1[9], "PALMILHA LARANJA!")
    sfx((t, "ding", 0.6), (ol, "pop", 0.8), (am, "pop", 0.7), (w(9, "cano") - 0.1, "whoosh", 0.6), (cd, "cloth", 0.7), (so, "step_concrete", 0.9), (pa, "sparkle", 0.7))

    # 10. with black jeans: great. With the grey: also. With the dark blue: wow!
    cs = [at(10), at(10, 5), at(10, 9), B1[10]]
    for k, (cor, bg, nome, m) in enumerate(((PRETA, "r_lar", "COM A PRETA", 0), (CINZA, "r_rosa", "COM A CINZA", 0), (AZUL, "r_amar", "COM A AZUL ESCURA", w(10, "nossa")))):
        a, b = cs[k], cs[k + 1]
        v = m - 0.1 if m else a + (b - a) * 0.55                            # first the jeans, then down on the boots
        st.scene(a)
        prop("combina", a, 540, 820, 1.2, run=v, cor=cor)
        sh(a, v, bg, CAM, (540, 980, 1.1))
        st.scene(v)
        desfila("nico_b%d" % cor, v, b, 460, 600)
        sh(v, b, RUA, two(530, G - 20, 1.35), pes(560, 2.3))
        st.tag(a, b, nome)
        sfx((a, "pop", 0.8), (v, "whoosh", 0.5))
    fx(w(10, "nossa"), "sparkle", B1[10] - w(10, "nossa"), x=540, y=G - 160, s=1.6)
    sfx((w(10, "nossa"), "applause", 0.5))

    # 11. I gave up; I went to the orange cart and ordered a pair for him
    t, a, b = at(11), at(11, "entrei"), at(11, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    prop("cel", a, 540, 790, 1.05)
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    put("pai_b0", b, 330, expr="joy", **UP)
    put("nico_b3", b, 760, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[11], "r_lar", two(540, G + 50, 1.05), two(540, G + 60, 1.15))
    st.pow(w(11, "uma"), B1[11], "UMA PRA ELE!")
    sfx((t, "powerdown", 0.5), (a, "ui_pop", 0.6), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 12. solved, right? No! Right foot, here. Where's the left one?
    t, a, b, c = at(12), at(12, "não"), at(12, "pé"), at(12, "cadê")
    st.scene(t)
    put("nico", t, 540, expr="proud", over=K.gorro, **HIPS)
    sh(t, a, QUARTO, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.tag(t + 0.1, a, "RESOLVIDO?")
    st.scene(a)
    put("nico", a, 540, expr="shock", over=K.gorro, **UP)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_verm", cl(540, "nico", 1.5))
    st.scene(b)
    prop("peca", b, 540, 880, 1.25, run=c)
    sh(b, c, "r_menta", CAM, (540, 940, 1.08))
    st.tag(w(12, "direito"), c, "PÉ DIREITO: OK")
    st.scene(c)
    prop("peca", c, 540, 880, 1.25, run=B1[12], some=1.0, flip=-1.0)
    st.f.shake(w(12, "esquerdo"), 0.4, 14)
    sh(c, B1[12], "r_azul", CAM, (540, 940, 1.1))
    st.tag(c, B1[12], "CADÊ O ESQUERDO?")
    sfx((t, "ding", 0.6), (a, "boom", 0.8), (w(12, "aqui"), "ding", 0.7), (c, "rise", 0.6), (w(12, "esquerdo"), "boom", 0.7))

    # 13. then the box sneezed. I took the lid off. It was the cat! Asleep in the boot!
    t, a, b, c = at(13), at(13, "abri"), at(13, "era"), at(13, "dormindo")
    m = w(13, "espirrou")
    st.scene(t)
    prop("caixa", t, 330, G, 0.9, run=a).at(m, 0.05, treme=1.0).at(m + 0.4, 0.05, treme=0.0)
    put("nico", t, 830, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=360, y=G - 380, s=1.6)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(480, G - 60, 1.15))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    prop("caixa", a, 400, G, 0.9, run=b, rabo=0.0).at(a + 0.05, 0.3, "out", ab=1.0)
    prop("dorme", a, 430, G - 130, 0.74, run=b).at(a + 0.1, 0.35, "back", y=G - 420)
    put("nico", a, 880, expr="shock", flip=-1, over=K.gorro, **UP)
    sh(a, b, SALA, two(540, G - 60, 1.05), two(520, G - 90, 1.12))
    st.scene(b)
    prop("dorme", b, 560, 1000, 1.2, run=c, acorda=1.0)
    sh(b, c, "r_amar", CAM, (480, 900, 1.2))
    st.tag(w(13, "gato"), c, "O GATO?!")
    st.scene(c)
    prop("dorme", c, 560, 1000, 1.2, run=B1[13])
    sh(c, B1[13], "r_menta", CAM, (540, 940, 1.1))
    st.tag(c, B1[13], "DORMINDO NA BOTA!")
    sfx((m, "puf", 0.9), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7))

    # 14. comment: boots with black, grey or blue jeans?
    t, m = at(14), at(14, "calça")
    st.scene(t)
    for n, x, y, k, q in (("combina1", 285, 640, PRETA, "preta"), ("combina2", 795, 640, CINZA, "cinza"), ("combina", 540, 1090, AZUL, "azul")):
        prop(n, t, x, y, 0.62, run=B1[14], cor=k).at(w(14, q), 0.15, "back", s=0.72).at(w(14, q) + 0.3, 0.2, s=0.62)
        sfx((w(14, q), "ding", 0.7))
    sh(t, m, "r_roxo", CAM, (540, 960, 1.03))
    sh(m, B1[14], "r_roxo", (540, 960, 1.03), CAM)
    st.tag(t, B1[14], "QUAL COMBINA MAIS?")
    sfx((t, "ui_pop", 0.7))

    # 15. and look at the box back at the start: he was there all along! And there was I, shouting...
    t, a, b = at(15), at(15, "ele"), at(15, 13)
    st.scene(t)
    start(t, a)
    prop("luz", t, 190, G - 70, 0.5, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(350, G + 80, 1.35))
    st.tag(t + 0.1, a, "OLHA A CAIXA!")
    st.scene(a)
    prop("caixa", a, 540, G, 1.0, run=b)
    sh(a, b, SALA, (540, G - 300, 1.1), (620, G - 380, 1.8))
    st.tag(w(15, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(15, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((6,), "epic"), ((12,), "dark"), ((14,), "light")])
