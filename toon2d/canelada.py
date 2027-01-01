"""'F off, dad! Where are my shirts?!': dad steals the ribbed T-shirts to work out. The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import canelada_art as C
from .datas import BASE, G, HOLD, HUG, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
MUQUE = dict(armL=100, elbL=90, armR=100, elbR=90)
SALA, GARAGEM, QUARTO, CORR = "can_sala", "polo_garagem", "calca_quarto", "calca_corredor"
CAM = (540, 960, 1.0)
PRETA, BRANCA = 0.0, 1.0
TURMA = (("vo_c", 240), ("pai_c", 540), ("irmao_c", 850))


def build():
    pc = dict(cor=0.0, some=0.0, ph=0.0, puxa=0.0, bola=0.0)
    st = Stage("canelada", dict(
        BASE,
        peca=(C.peca, dict(pc, z=50)), peca1=(C.peca, dict(pc, z=40)), peca2=(C.peca, dict(pc, z=40)),
        arm=(C.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        fedor=(C.fedor, dict(ph=0.0, z=-150)),
        pastel=(C.pastel, dict(ph=0.0, z=60)),
        saco=(C.saco, dict(ab=0.0, olho=1.0, treme=0.0, ph=0.0, z=-130)),
        cel=(C.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(C.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, peso=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def start(t, t1):
        prop("saco", t, 165, G - 20, 0.86, run=t1)
        put("pai_e", t, 870, y=G - 40, s=0.74, expr="worried", z=-60, flip=-1)
        return put("nico", t, 510, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def malha(n, t0, t1, x, **kw):
        """Curls the dumbbell up and down."""
        p = put(n, t0, x, **dict(dict(expr="effort", hold=C.halter_mao, armL=40, elbL=-110, armR=50, elbR=40), **kw))
        k, i = t0, 0
        while k < t1 - 0.2:
            p.at(k, 0.26, elbR=40 if i % 2 else 120, squash=1.0 if i % 2 else 0.96)
            k, i = k + 0.3, i + 1
        return p

    # 0. f off, dad! where are my shirts?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t, a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("peca", a, 540, 720, 1.0, run=B1[0], some=1.0, cor=BRANCA)
    put("nico", a, 540, y=G + 70, expr="angry", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.14))
    st.rule(0.05, B1[0], "CADÊ MINHAS BLUSAS?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.7))

    # 1. where are my ribbed ones? I have to go out!
    t, a = at(1), at(1, "eu")
    st.scene(t)
    prop("peca1", t, 300, 860, 0.9, run=a, cor=PRETA)
    prop("peca2", t, 780, 960, 0.9, run=a, cor=BRANCA)
    sh(t, a, "r_roxo", CAM, (540, 940, 1.1))
    st.tag(w(1, "caneladas"), a, "AS CANELADAS!")
    st.scene(a)
    put("nico", a, 540, expr="worried", **OPEN)
    sh(a, B1[1], QUARTO, two(540, G - 60, 1.15), two(540, G - 80, 1.4))
    st.pow(w(1, "sair"), B1[1], "TÔ ATRASADO!")
    sfx((t, "pop", 0.7), (a, "ui_question", 0.5), (w(1, "sair"), "ding", 0.6))

    # 2. "it wasn't me, son!" Liar. He was even sweaty!
    t, a, b = at(2), at(2, "mentira"), at(2, "ele")
    st.scene(t)
    prop("saco", t, 165, G - 20, 0.86, run=a)
    put("pai_e", t, 640, expr="worried", **OPEN)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(570, G - 90, 1.2))
    st.bub("NÃO FUI EU,|FILHO!", t, a, 620, 330, who="pai_e")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, b, "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, b, "MENTIRA!")
    st.scene(b)
    put("pai_e", b, 540, expr="dizzy", armL=12, armR=12)
    fx(b, "sweat", B1[2] - b, x=640, y=G - 560, s=1.2)
    fx(b, "sweat", B1[2] - b, x=440, y=G - 520, s=1.0)
    sh(b, B1[2], "r_azul", cl(540, "pai_e", 1.2), cl(540, "pai_e", 1.45))
    st.pow(w(2, "suado"), B1[2], "PINGANDO!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8), (w(2, "suado"), "deflate", 0.6))

    # 3. I had four ribbed shirts: two black and two white
    t, a = at(3), at(3, 5)
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.15))
    st.tag(w(3, "quatro"), a, "4 BLUSAS CANELADAS")
    cs = [a, at(3, "e"), B1[3]]
    for k, bg in enumerate(("r_amar", "r_azul")):
        st.scene(cs[k])
        prop("peca1", cs[k], 320, 760, 0.84, run=cs[k + 1], cor=float(k))
        prop("peca2", cs[k], 740, 1040, 0.84, run=cs[k + 1], cor=float(k)).at(cs[k] + 0.12, 0.18, "back", s=0.96)
        sh(cs[k], cs[k + 1], bg, CAM, (540, 960, 1.05))
        st.tag(cs[k], cs[k + 1], "2 %sS" % C.NOMES[k])
        sfx((cs[k], "pop", 0.8), (cs[k] + 0.12, "pop", 0.6))
    sfx((t, "door_open", 0.6))

    # 4. Monday a black one vanished, Tuesday a white one, Wednesday another black one
    d = [at(4), at(4, "terça"), at(4, "quarta"), B1[4]]
    for k, (h, antes, nome) in enumerate(((0, 0, "UMA PRETA"), (2, 1, "UMA BRANCA"), (1, 5, "OUTRA PRETA"))):
        a, b, m = d[k], w(4, 1 + 4 * k) - 0.08, w(4, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(antes)).at(m, 0, fora=float(antes | 1 << h))
        fx(m, "puf", 0.45, x=540 + (2 * h - 3) * 447 / 4 * 0.92, y=G - 760, s=0.5)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.05), (480 + 45 * h, G - 700, 1.18))
        st.tag(m, d[k + 1], "SUMIU " + nome + "!")
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 5. I suspected the cat, again; he was lifting weights; innocent
    t, a, b = at(5), at(5, "ele"), at(5, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 810, G, 0.8, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.pow(w(5, "novo"), a, "DE NOVO!")
    st.scene(a)
    p = prop("gato", a, 440, G - 90, 1.25, run=b, peso=1.0)
    k, i = a, 0
    while k < b - 0.2:
        p.at(k, 0.18, y=G - (130 if i % 2 == 0 else 90))
        k, i = k + 0.24, i + 1
    sh(a, b, GARAGEM, (560, G - 400, 1.0), (580, G - 400, 1.12))
    st.pow(w(5, "peso"), b, "1, 2, 3!")
    st.scene(b)
    prop("gato", b, 560, G - 100, 1.4, run=B1[5], happy=1.0)
    sh(b, B1[5], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[5], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "metal", 0.6), (a + 0.48, "metal", 0.6), (b, "ding", 0.8))

    # 6. then on Thursday I followed the smell of sweat to the garage. I opened it
    t, a, b, c = at(6), at(6, "segui"), at(6, "até"), at(6, "abri")
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("fedor", a, 640, G + 60, 1.0, run=b)
    put("nico", a, 330, y=G + 120, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(a, b, 560)
    sh(a, b, CORR, two(540, G - 20, 1.0), two(560, G - 20, 1.1))
    st.pow(w(6, "suor"), b, "ECA!")
    st.scene(b)
    prop("porta", b, 740, G)
    put("nico", b, 330, expr="worried", over=K.gorro, armR=80, elbR=10)
    sh(b, c, SALA, two(560, G - 50, 1.1), two(620, G - 60, 1.3))
    st.tag(w(6, "garagem"), c, "PORTA DA GARAGEM")
    st.scene(c)
    prop("porta", c, 540, G, 1.25).at(c + 0.03, 0.25, open=1.0)
    sh(c, B1[6], GARAGEM, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((t, "cloth", 0.7), *((a + 0.35 * k, "step_wood", 0.6) for k in range(int((b - a) / 0.35))), (c, "door_open", 1.0))

    # 7. it was my dad, my brother and my gran, working out in MY ribbed shirts!
    t, a, b, c, e = at(7), at(7, 4), at(7, "e"), at(7, "treinando"), at(7, "com")
    for p, q, n in ((t, a, "pai_c"), (a, b, "irmao_c"), (b, c, "vo_c")):
        st.scene(p)
        malha(n, p, q, 540)
        sh(p, q, GARAGEM, two(540, G - 50, 1.25))
        sfx((p, "pop", 0.8))
    st.scene(c)
    for n, x in TURMA:
        malha(n, c, e, x, s=0.86)
    sh(c, e, GARAGEM, two(540, G - 60, 0.98))
    st.pow(w(7, "treinando"), e, "TREINANDO!")
    st.scene(e)
    for n, x, y, s, k in (("peca1", 250, 1080, 0.66, BRANCA), ("peca2", 830, 1080, 0.66, PRETA), ("peca", 540, 780, 1.0, PRETA)):
        prop(n, e, x, y, s, run=B1[7], cor=k)
    fx(e, "sparkle", B1[7] - e, x=540, y=760, s=2.4)
    sh(e, B1[7], "r_verde", CAM, (540, 940, 1.06))
    st.tag(e, B1[7], "AS MINHAS CANELADAS!")
    sfx((c, "metal", 0.7), (e, "boom", 0.8), (w(7, "caneladas"), "sparkle", 0.6))

    # 8. and he even shouted: "in a ribbed shirt the muscle shows!"
    t, a = at(8), at(8, "de")
    st.scene(t)
    malha("pai_c", t, a, 680)
    put("nico", t, 250, y=G + 40, expr="shock", over=K.gorro, z=60)
    sh(t, a, GARAGEM, two(500, G - 40, 1.15))
    st.scene(a)
    p = put("pai_c", a, 540, expr="proud", **MUQUE)
    k, i = a, 0
    while k < B1[8] - 0.2:
        p.at(k, 0.2, "back", lean=7 if i % 2 else -7, armL=112 if i % 2 else 84, armR=84 if i % 2 else 112)
        k, i = k + 0.45, i + 1
    sh(a, B1[8], "r_lar", two(540, G - 40, 1.15), two(540, G - 60, 1.35))
    st.bub("O MÚSCULO|APARECE!", a, B1[8], 540, 330, who="pai_c")
    sfx((a, "boing", 0.7), (w(8, "aparece"), "sparkle", 0.7))

    # 9. what muscle, dad? That's a pastel!
    t, a = at(9), at(9, "isso")
    st.scene(t)
    put("nico", t, 540, expr="smug", over=K.gorro, **HIPS)
    sh(t, a, GARAGEM, cl(540, "nico", 1.2), cl(540, "nico", 1.5))
    st.scene(a)
    prop("pastel", a, 540, 880, 1.1, run=B1[9]).at(w(9, "pastel"), 0.2, "back", s=1.5)
    st.f.shake(w(9, "pastel"), 0.3, 14)
    sh(a, B1[9], "r_verm", CAM, (540, 940, 1.1))
    st.pow(w(9, "pastel"), B1[9], "PASTEL!")
    sfx((t, "ui_question", 0.6), (w(9, "pastel"), "boom", 0.8), (w(9, "pastel") + 0.1, "laugh_crowd", 0.5))

    # 10. but the shirt is great: ribbed, soft, stretchy, no creases, good to work out, good to go out, sold in a kit
    t, ca, ma, es, na, tr, sa, ki = (at(10, k) for k in (0, 6, 8, 9, 11, 13, 17, 21))
    st.scene(t)
    put("nico_t1", t, 540, expr="joy", **UP)
    fx(t, "rays", ca - t, x=540, y=G - 300)
    sh(t, ca, SALA, two(540, G - 20, 1.2), two(540, G - 20, 1.45))
    st.pow(t + 0.1, ca, "É BRABA!")
    st.scene(ca)
    prop("peca", ca, 540, 980, 1.9, run=ma, cor=PRETA)
    sh(ca, ma, "r_azul", CAM, (540, 900, 1.15))
    st.tag(w(10, "canelada"), ma, "CANELADA")
    st.scene(ma)
    put("nico_t1", ma, 540, expr="joy", blink=1.0, **dict(HUG, elbL=-130, elbR=-130, armL=60, armR=60))
    fx(ma, "sparkle", es - ma, x=540, y=G - 250, s=1.8)
    sh(ma, es, "r_rosa", two(540, G - 50, 1.35), two(540, G - 50, 1.5))
    st.tag(ma, es, "MACIA")
    st.scene(es)
    m = w(10, "estica")
    prop("peca", es, 540, 880, 1.15, run=na, cor=BRANCA).at(m, 0.2, "back", puxa=1.0).at(m + 0.35, 0.12, puxa=0.1).at(m + 0.48, 0.15, "back", puxa=0.8)
    sh(es, na, "r_lar", CAM, (540, 940, 1.06))
    st.tag(m, na, "ESTICA!")
    st.scene(na)
    m = w(10, "amassa")
    prop("peca", na, 540, 880, 1.3, run=tr, cor=PRETA, bola=1.0).at(m + 0.12, 0, bola=0.0, s=0.8).at(m + 0.13, 0.25, "back", s=1.35)
    fx(m + 0.12, "sparkle", tr - m - 0.12, x=540, y=800, s=2.2)
    sh(na, tr, "r_menta", CAM, (540, 940, 1.06))
    st.tag(m, tr, "NÃO AMASSA!")
    st.scene(tr)
    malha("nico_t0", tr, sa, 540)
    sh(tr, sa, GARAGEM, two(540, G - 50, 1.25), two(540, G - 50, 1.45))
    st.tag(w(10, "treinar"), sa, "BOA PRA TREINAR")
    st.scene(sa)
    put("nico_t1", sa, 300, expr="proud", **HIPS).walk(sa, ki, 620)
    sh(sa, ki, "jeans_praca", two(540, G - 50, 1.2), two(560, G - 50, 1.35))
    st.tag(w(10, "sair"), ki, "BOA PRA SAIR")
    st.scene(ki)
    prop("peca1", ki, 310, 800, 0.86, run=B1[10], cor=PRETA)
    prop("peca2", ki, 750, 1000, 0.86, run=B1[10], cor=BRANCA).at(w(10, "duas"), 0.2, "back", s=0.98)
    sh(ki, B1[10], "r_amar", CAM, (540, 950, 1.05))
    st.tag(ki, B1[10], "KIT COM 2 OU 3")
    sfx((t, "ding", 0.6), (ca, "pop", 0.7), (ma, "cloth", 0.7), (w(10, "estica"), "boing", 0.8), (m + 0.12, "pop", 0.9), (tr, "metal", 0.7), (sa, "ding", 0.6),
        (ki, "pop", 0.7), (w(10, "duas"), "ding", 0.8))

    # 11. my gran lifted a hundred kilos! With one hand!
    t, a = at(11), at(11, "com")
    st.scene(t)
    put("vo_c", t, 540, expr="effort", hold=C.barra_mao, armR=120, elbR=45, squash=0.9, **dict(armL=40, elbL=-110)).at(w(11, "levantou"), 0.35, "back", armR=172, elbR=4, squash=1.0)
    for n, x in (("pai_c", 110), ("irmao_c", 970)):
        put(n, t, x, s=0.8, expr="shock", z=-80, **UP)
    sh(t, a, GARAGEM, two(540, G - 150, 1.0), two(540, G - 170, 1.1))
    st.tag(w(11, "cem"), a, "100 KG!")
    st.scene(a)
    put("vo_c", a, 500, expr="smug", hold=C.barra_mao, armR=172, elbR=4, armL=40, elbL=-110)
    sh(a, B1[11], "r_roxo", two(560, G - 160, 1.1), two(560, G - 190, 1.25))
    st.pow(w(11, "mão"), B1[11], "COM UMA MÃO!")
    sfx((w(11, "levantou"), "metal_heavy", 0.8), (w(11, "quilos"), "applause", 0.6), (a, "boom", 0.7))

    # 12. I gave up; I went to the orange cart and ordered a kit for each
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    p = prop("cel", a, 540, 790, 1.05)
    for k in range(3):
        q = a + (b - a) * k / 3
        p.at(q, 0, cor=float(k % 2), n=float(k + 1))
        sfx((q, "ui_pop", 0.5))
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    for n, x in TURMA:
        put(n, b, x, s=0.92, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "kit"), B1[12], "1 KIT PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: two black, one white. Where's the other white one?
    t, a, b, c, e = at(13), at(13, "não"), at(13, "contei"), at(13, 7), at(13, "cadê")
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
    for k, i in ((1, 7), (2, 8), (3, 9)):
        p.at(w(13, i), 0, conta=float(k))
        sfx((w(13, i), "ui_pop", 0.7))
    sh(c, e, QUARTO, (540, G - 640, 1.05), (540, G - 710, 1.15))
    st.scene(e)
    prop("peca", e, 540, 880, 1.25, run=B1[13], cor=BRANCA, some=1.0)
    st.f.shake(w(13, "outra"), 0.4, 14)
    sh(e, B1[13], "r_azul", CAM, (540, 940, 1.1))
    st.tag(e, B1[13], "CADÊ A OUTRA BRANCA?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "outra"), "boom", 0.7))

    # 14. then the punching bag sneezed. I unzipped it. It was my mum! In the white ribbed shirt!
    t, a, b, c = at(14), at(14, "abri"), at(14, "era"), at(14, 13)
    m = w(14, "espirrou")
    st.scene(t)
    prop("saco", t, 300, G, 1.0, run=a).at(m, 0, treme=1.0).at(m + 0.4, 0.1, treme=0.0)
    put("nico", t, 810, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=430, y=G - 480, s=1.5)
    sh(t, a, SALA, two(540, G - 80, 1.0), two(480, G - 80, 1.12))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    prop("saco", a, 320, G, 1.0, run=b, ab=1.0)
    put("mae_c", a, 320, y=G + 10, s=0.94, expr="shock", z=-60, armL=8, armR=8)
    put("nico", a, 850, expr="shock", flip=-1, over=K.gorro, **UP)
    sh(a, b, SALA, two(540, G - 80, 1.0), two(520, G - 80, 1.06))
    st.scene(b)
    put("mae_c", b, 540, expr="worried", armL=30, elbL=-60, armR=30, elbR=-60)
    sh(b, c, "r_amar", cl(540, "mae_c", 1.3), cl(540, "mae_c", 1.5))
    st.pow(w(14, "mãe"), c, "MÃE?!")
    st.scene(c)
    put("mae_c", c, 540, expr="joy", **MUQUE)
    fx(c, "sparkle", B1[14] - c, x=540, y=G - 260, s=2.0)
    sh(c, B1[14], "r_menta", two(540, G - 50, 1.2), two(540, G - 50, 1.45))
    st.tag(c, B1[14], "DE CANELADA BRANCA!")
    sfx((m, "puf", 0.9), (a, "ui_scratch", 0.9), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(14, "branca"), "sparkle", 0.7))

    # 15. comment: black or white?
    t = at(15)
    st.scene(t)
    for n, x, k, q in (("peca1", 285, PRETA, "preta"), ("peca2", 795, BRANCA, "branca")):
        prop(n, t, x, 900, 0.72, run=B1[15], cor=k).at(w(15, q), 0.15, "back", s=0.84).at(w(15, q) + 0.35, 0.2, s=0.72)
        sfx((w(15, q), "ding", 0.7))
    sh(t, B1[15], "r_roxo", CAM, (540, 960, 1.02))
    st.tag(t, B1[15], "QUAL É A SUA?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the punching bag back at the start: she was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ela"), at(16, 15)
    st.scene(t)
    start(t, a)
    prop("luz", t, 165, G - 340, 0.6, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(350, G - 30, 1.28))
    st.tag(t + 0.1, a, "OLHA O SACO!")
    st.scene(a)
    prop("saco", a, 540, G, 1.0, run=b)
    sh(a, b, SALA, (540, G - 400, 1.05), (540, G - 420, 1.9))
    st.tag(w(16, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((6,), "dark"), ((7,), "epic"), ((13,), "dark"), ((15,), "light")])
