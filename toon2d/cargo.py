"""'F off, brother! Where are my pants?!': the brother smuggles snacks in the cargo pockets. The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import cargo_art as C
from . import gato_art as GA
from .datas import BASE, G, HOLD, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
SALA, QUARTO, CORR = "cargo_sala", "calca_quarto", "calca_corredor"
CAM = (540, 960, 1.0)


def build():
    cal = dict(cor=0.0, botas=0.0, some=0.0, ph=0.0, mao=0.0, st=0.0, ab=0.0, cheio=0.0)
    st = Stage("cargo", dict(
        BASE,
        calca=(C.calca, dict(cal, z=50)), calca2=(C.calca, dict(cal, z=40)), calca3=(C.calca, dict(cal, z=40)), calca4=(C.calca, dict(cal, z=40)),
        arm=(C.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        item=(C.item, dict(k=0.0, some=0.0, ph=0.0, z=300)),
        migalhas=(C.migalhas, dict(n=6.0, ph=0.0, z=-140)),
        polt=(C.poltrona, dict(dorme=1.0, ph=0.0, treme=0.0, z=-200)),
        cel=(C.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(GA.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, roupa=None, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def start(t, t1):
        prop("polt", t, 170, G - 10, 0.84, run=t1)
        put("irm_a", t, 860, y=G - 40, s=0.78, expr="smug", z=-60, flip=-1).talk(t, t1)
        return put("nico", t, 510, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def dance(n, t0, t1, x, passo=0.38, **kw):
        p = put(n, t0, x, **dict(dict(HIPS, expr="joy"), **kw))
        k, i = t0, 0
        while k < t1 - 0.2:
            p.at(k, 0.18, lean=8 if i % 2 else -8, jump=18).at(k + 0.18, 0.16, jump=0)
            k, i = k + passo, i + 1
        return p

    # 0. f off, brother! where the hell are my pants?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t, a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("calca", a, 540, 700, 1.05, run=B1[0], cor=3.0, some=1.0)
    put("nico", a, 540, y=G + 70, expr="angry", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.14))
    st.rule(0.05, B1[0], "CADÊ A MINHA CALÇA?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.7))

    # 1. "what pants?" Liar. He was even chewing!
    t, a, b = at(1), at(1, "mentira"), at(1, "ele")
    st.scene(t)
    put("irm_a", t, 580, expr="smug", **OPEN)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(560, G - 90, 1.2))
    st.bub("QUE CALÇA?", t, a, 600, 330, who="irm_a")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, b, "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, b, "MENTIRA!")
    st.scene(b)
    put("irm_a", b, 540, expr="worried", hold=_na_mao, **HOLD).talk(b, B1[1])
    sh(b, B1[1], "r_amar", cl(560, "irm_a", 1.15), cl(560, "irm_a", 1.4))
    st.pow(w(1, "mastigando"), B1[1], "NHAC NHAC!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8), (b, "pop", 0.6), (w(1, "mastigando"), "boing", 0.5))

    # 2. I had four really baggy cargo pants: black, grey, beige and green
    t, a = at(2), at(2, "preta")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.25))
    st.tag(w(2, "cargo"), a, "4 CARGOS LARGONAS")
    cs = [a, at(2, "cinza"), at(2, "bege"), at(2, "e"), B1[2]]
    for k, bg in enumerate(("r_amar", "r_lar", "r_roxo", "r_rosa")):
        st.scene(cs[k])
        prop("calca", cs[k], 540, 860, 1.15, run=cs[k + 1], cor=float(k), botas=1.0)
        st.f.props["calca"].at(cs[k] + 0.01, 0.2, "back", s=1.42)
        sh(cs[k], cs[k + 1], bg, CAM, (540, 960, 1.05))
        st.tag(cs[k], cs[k + 1], C.NOMES[k])
        sfx((cs[k], "pop", 0.8))
    sfx((t, "door_open", 0.6), (cs[3], "sparkle", 0.6))

    # 3. Monday the black one vanished, Tuesday the grey one, Wednesday the beige one
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(3):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (2 * k - 3) * 447 / 4 * 0.92, y=G - 730, s=0.5)
        sh(b, d[k + 1], QUARTO, (500, G - 640, 1.12), (460 + 40 * k, G - 700, 1.3))
        st.tag(m, d[k + 1], "CADÊ A " + C.NOMES[k] + "?")
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. and worse: the coxinha, the brigadeiro and the TV remote vanished too!
    t = at(4)
    cs = [at(4, "coxinha"), at(4, "brigadeiro"), at(4, "controle"), B1[4]]
    st.scene(t)
    put("nico", t, 540, expr="shock", over=K.gorro, **OPEN)
    sh(t, cs[0], QUARTO, cl(540, "nico", 1.2), cl(540, "nico", 1.45))
    st.pow(w(4, "pior"), cs[0], "E O PIOR!")
    for k, (bg, nome) in enumerate((("r_azul", "A COXINHA"), ("r_menta", "O BRIGADEIRO"), ("r_verm", "O CONTROLE DA TV!"))):
        q, r = cs[k], cs[k + 1]
        m = q + (r - q) * 0.62
        st.scene(q)
        prop("item", q, 540, 860, 2.2, run=r, k=float(k)).at(m, 0, some=1.0)
        fx(m, "puf", 0.45, x=540, y=860, s=1.2)
        sh(q, r, bg, CAM, (540, 940, 1.08))
        st.tag(q, r, nome)
        sfx((q, "pop", 0.7), (m, "puf", 0.8))

    # 5. I suspected the cat. Again. He did not even look at me
    t, a, b = at(5), at(5, "de"), at(5, "ele")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 830, G, 0.75, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.scene(a)
    prop("gato", a, 540, G - 100, 1.3, run=b, flip=-1, eyes=1.0)
    sh(a, b, "r_azul", (540, G - 380, 1.0), (520, G - 400, 1.15))
    st.pow(a + 0.05, b, "DE NOVO?!")
    st.scene(b)
    put("nico", b, 240, expr="sad", over=K.gorro, armL=5, armR=5)
    prop("gato", b, 760, G, 0.95, run=B1[5], flip=1)
    sh(b, B1[5], QUARTO, two(520, G - 50, 1.05), two(560, G - 50, 1.15))
    st.tag(w(5, "nem"), B1[5], "NEM OLHOU!")
    sfx((t, "ui_question", 0.5), (a, "boing", 0.6), (b, "crickets", 0.6))

    # 6. then on Thursday I followed the crumbs to my brother's door
    t, a, b = at(6), at(6, "segui"), at(6, "até")
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("migalhas", a, 540, G - 40, 1.05, run=b)
    put("nico", a, 330, y=G + 120, expr="smug", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(a, b, 600)
    sh(a, b, CORR, two(540, G - 20, 1.0), two(560, G - 20, 1.1))
    st.pow(w(6, "migalhas"), b, "MIGALHAS!")
    st.scene(b)
    prop("porta", b, 740, G)
    put("nico", b, 330, expr="worried", over=K.gorro, armR=80, elbR=10)
    sh(b, B1[6], QUARTO, two(560, G - 50, 1.1), two(620, G - 60, 1.3))
    sfx((t, "cloth", 0.7), *((a + 0.35 * k, "step_wood", 0.6) for k in range(int((b - a) / 0.35))), (b, "ui_question", 0.5))

    # 7. I opened it. He was in MY pants, and the pockets all full!
    t, a, b = at(7), at(7, "ele"), at(7, "e")
    st.scene(t)
    prop("porta", t, 540, G, 1.25).at(t + 0.05, 0.35, open=1.0)
    sh(t, a, QUARTO, (540, G - 420, 1.0), (540, G - 420, 1.4))
    st.scene(a)
    dance("irm_b", a, b, 540, expr="shock", **OPEN)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_lar", two(540, G - 50, 1.15), two(540, G - 10, 1.45))
    st.tag(w(7, "minha"), b, "A MINHA CALÇA!")
    st.scene(b)
    prop("calca", b, 540, 880, 1.45, run=B1[7], cor=0.0, botas=1.0, cheio=7.0)
    sh(b, B1[7], "r_roxo", CAM, (540, 900, 1.14))
    st.tag(w(7, "bolsos"), B1[7], "OS BOLSOS CHEIOS!")
    sfx((t, "door_open", 1.0), (a, "boom", 0.8), (b, "pop", 0.8))

    # 8. "bro, the whole fridge fits in here!"
    t = at(8)
    st.scene(t)
    put("irm_b", t, 620, expr="joy", **HIPS)
    put("nico", t, 220, y=G + 20, s=0.95, expr="shock", over=K.gorro, z=-10)
    sh(t, B1[8], QUARTO, two(520, G - 60, 1.05), two(560, G - 40, 1.25))
    st.bub("CABE A|GELADEIRA!", t, B1[8], 600, 330, who="irm_b")
    sfx((t, "ui_pop", 0.6), (w(8, "geladeira"), "laugh_crowd", 0.5))

    # 9. out of one pocket came a coxinha, the other a brigadeiro, and the last one the TV remote!
    cs = [at(9), at(9, 5), at(9, 8), B1[9]]
    for k, (ms, x, y, cam, cor, bg, nome) in enumerate(((w(9, "coxinha"), 290, 930, (400, 880, 1.1), 0, "r_azul", "COXINHA!"),
                                                       (w(9, "brigadeiro"), 790, 930, (680, 880, 1.1), 0, "r_menta", "BRIGADEIRO!"),
                                                       (w(9, "controle"), 700, 560, (600, 800, 1.1), 0, "r_rosa", "O CONTROLE!"))):
        q, r = cs[k], cs[k + 1]
        st.scene(q)
        prop("calca", q, 540, 960, 1.6, run=r, cor=float(cor), botas=1.0, cheio=float((7, 6, 4)[k])).at(ms, 0, cheio=float((6, 4, 0)[k]))
        prop("item", ms, x, y, 0.95, run=r, k=float(k)).at(ms + 0.01, 0.3, "back", y=y - 220, s=1.9)
        sh(q, r, bg, (540, 940, 1.0), cam)
        st.pow(ms, r, nome)
        sfx((q, "cloth", 0.6), (ms, "pop", 0.9))

    # 10. but the pants are great: cargo, really baggy, elastic and drawstring, front pocket, big side pocket, hem over the boot
    t = at(10)
    je, la, bt, co, bo, bl, ba, em = (at(10, k) for k in (6, 8, 10, 12, 14, 18, 22, 25))
    st.scene(t)
    put("nico_g", t, 540, expr="joy", **UP)
    fx(t, "rays", je - t, x=540, y=G - 300)
    sh(t, je, SALA, two(540, G + 10, 1.2), two(540, G + 50, 1.45))
    st.pow(t + 0.1, je, "É BRABA!")
    st.scene(je)
    prop("calca", je, 540, 880, 1.45, run=bt, cor=2.0, botas=1.0)
    fx(je, "sparkle", bt - je, x=540, y=800, s=2.4)
    sh(je, la, "r_azul", CAM)
    sh(la, bt, "r_azul", (540, 960, 1.0), (540, 930, 1.12))
    st.tag(w(10, "cargo"), la, "CARGO")
    st.tag(la, bt, "BEM LARGONA")
    st.scene(bt)
    m = w(10, "elástico")
    prop("calca", bt, 540, 1080, 1.65, run=co, cor=3.0).at(bt + 0.1, 0.25, "back", st=1.0).at(m + 0.15, 0.15, st=0.1).at(m + 0.32, 0.2, "back", st=0.8)
    sh(bt, co, "r_lar", (540, 860, 1.0), (540, 780, 1.12))
    st.tag(m, co, "ELÁSTICO")
    st.scene(co)
    prop("calca", co, 540, 1240, 2.3, run=bo, cor=1.0)
    sh(co, bo, "r_amar", (540, 860, 1.0), (540, 800, 1.25))
    st.tag(w(10, "cordão"), bo, "+ CORDÃO")
    st.scene(bo)
    prop("calca", bo, 540, 1220, 2.2, run=bl, cor=2.0, mao=1.0)
    sh(bo, bl, "r_verde", (500, 860, 1.0), (400, 800, 1.3))
    st.tag(w(10, "bolso"), bl, "BOLSO NA FRENTE")
    st.scene(bl)
    prop("calca", bl, 340, 800, 2.2, run=ba, cor=3.0).at(w(10, "bolsão"), 0.25, "back", ab=1.0).at(w(10, "lado"), 0.2, ab=0.0)
    sh(bl, ba, "r_roxo", (600, 900, 1.0), (680, 880, 1.25))
    st.tag(w(10, "bolsão"), ba, "BOLSÃO DO LADO")
    st.scene(ba)
    prop("calca", ba, 540, 830, 1.4, run=B1[10], cor=0.0, botas=1.0)
    sh(ba, em, "r_rosa", CAM, (540, 940, 1.08))
    sh(em, B1[10], "r_rosa", (540, 1040, 1.6), (540, 1080, 1.85))
    st.tag(w(10, "barra"), em, "A BARRA")
    st.tag(em, B1[10], "EM CIMA DA BOTA")
    sfx((t, "ding", 0.6), (je, "pop", 0.7), (la, "cloth", 0.7), (bt, "boing", 0.7), (co, "pop", 0.7), (bo, "pop", 0.7), (w(10, "bolsão"), "cloth", 0.8), (ba, "pop", 0.7),
        (em, "step_concrete", 0.7))

    # 11. I gave up; I went to the orange cart and ordered one for each
    t, a, b = at(11), at(11, "entrei"), at(11, 5)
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
    for n, x in (("irm_c", 240), ("nico_g", 540), ("mae_g", 840)):
        put(n, b, x, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[11], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(11, "uma"), B1[11], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 12. mystery solved, right? No! I counted again: black, grey, beige. Where's the green one?
    t, a, b, c, e = at(12), at(12, "não"), at(12, "contei"), at(12, "preta"), at(12, "cadê")
    st.scene(t)
    put("nico", t, 540, expr="proud", over=K.gorro, **HIPS)
    sh(t, a, QUARTO, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.tag(w(12, "resolvido"), a, "RESOLVIDO?")
    st.scene(a)
    put("nico", a, 540, expr="shock", over=K.gorro, **UP)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_verm", cl(540, "nico", 1.5))
    st.scene(b)
    put("nico", b, 540, expr="worried", over=K.gorro, hold=K.lupa, **HOLD)
    sh(b, c, QUARTO, cl(540, "nico", 1.2))
    st.scene(c)
    p = prop("arm", c, 540, G, 0.92, fora=8.0)
    for k, n in enumerate(("preta", "cinza", "bege")):
        p.at(w(12, n), 0, conta=float(k + 1))
        sfx((w(12, n), "ui_pop", 0.7))
    sh(c, e, QUARTO, (540, G - 640, 1.05), (560, G - 710, 1.28))
    st.scene(e)
    prop("calca", e, 540, 860, 1.45, run=B1[12], cor=3.0, some=1.0)
    st.f.shake(w(12, "verde"), 0.4, 14)
    sh(e, B1[12], "r_verde", CAM, (540, 940, 1.12))
    st.tag(e, B1[12], "CADÊ A VERDE?")
    sfx((w(12, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(12, "verde"), "boom", 0.7))

    # 13. then the armchair snored. I pulled the blanket. It was my gran! In the green pants!
    t, a, b, c = at(13), at(13, "puxei"), at(13, "era"), at(13, "de")
    m = w(13, "roncou")
    st.scene(t)
    prop("polt", t, 290, G, 1.0, run=a).at(m, 0.05, treme=1.0).at(m + 0.4, 0.05, treme=0.0)
    put("nico", t, 790, expr="shock", flip=-1, over=K.gorro)
    sh(t, a, SALA, two(520, G - 60, 1.05), two(470, G - 40, 1.2))
    st.pow(m, a, "RRRONC!")
    st.scene(a)
    prop("polt", a, 290, G, 1.0, run=b, dorme=0.0)
    put("vo_g", a, 300, y=G + 20, expr="smug", blink=1.0, z=-20, armL=10, armR=10)
    put("nico", a, 800, expr="shock", flip=-1, over=K.gorro, hold=C.manta_mao, armR=120, elbR=10)
    sh(a, b, SALA, two(540, G - 60, 1.05))
    st.scene(b)
    put("vo_g", b, 540, expr="shock", **UP)
    sh(b, c, "r_amar", cl(540, "vo_g", 1.3), cl(540, "vo_g", 1.5))
    st.pow(b + 0.05, c, "VÓ?!")
    st.scene(c)
    dance("vo_g", c, B1[13], 540)
    fx(c, "sparkle", B1[13] - c, x=540, y=G - 180, s=2.0)
    sh(c, B1[13], "r_rosa", two(540, G - 20, 1.1), two(540, G + 50, 1.4))
    st.tag(c, B1[13], "DE CALÇA VERDE!")
    sfx((m, "monster_growl", 0.5), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(13, "verde"), "sparkle", 0.7))

    # 14. comment: black, grey, beige or green?
    t, m = at(14), at(14, "bege")
    st.scene(t)
    for k, (n, x, y, q) in enumerate((("calca", 290, 640, "preta"), ("calca2", 790, 640, "cinza"), ("calca3", 290, 1150, "bege"), ("calca4", 790, 1150, "verde"))):
        prop(n, t, x, y, 0.72, run=B1[14], cor=float(k)).at(w(14, q), 0.15, "back", s=0.82).at(w(14, q) + 0.3, 0.2, s=0.72)
        sfx((w(14, q), "ding", 0.7))
    sh(t, m, "r_roxo", CAM, (540, 960, 1.03))
    sh(m, B1[14], "r_roxo", (540, 960, 1.03), CAM)
    st.tag(t, B1[14], "QUAL É A SUA?")
    sfx((t, "ui_pop", 0.7))

    # 15. and look at the armchair back at the start: she was there all along! And there was I, shouting...
    t, a, b = at(15), at(15, "ela"), at(15, 13)
    st.scene(t)
    start(t, a)
    prop("luz", t, 170, G - 200, 0.5, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(330, G + 60, 1.35))
    st.tag(t + 0.1, a, "OLHA A POLTRONA!")
    st.scene(a)
    prop("polt", a, 540, G, 1.15, run=b)
    sh(a, b, SALA, (540, G - 300, 1.3), (540, G - 230, 1.7))
    st.tag(w(15, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(15, "gritando"), "rise", 0.5))
    return st


def _na_mao(c, x, y):
    """A bitten snack in the hand."""
    c.save()
    c.translate(x, y - 46)
    c.scale(0.4, 0.4)
    C.coxinha(c)
    c.restore()


if __name__ == "__main__":
    run(build, [((0,), "light"), ((6,), "dark"), ((7,), "epic"), ((12,), "dark"), ((14,), "light")])
