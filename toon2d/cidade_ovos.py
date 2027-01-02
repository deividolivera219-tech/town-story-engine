"""'In this town, everybody wears egg-crushing pants': and everybody steals the one pair of baggy jeans after another.
The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import esmaga_art as C
from . import jeans_art as J
from . import ovos_art as O
from .casaco_art import mic_mao
from .datas import BASE, G, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
PULA = dict(armL=125, elbL=40, armR=125, elbR=40)
PINGUIM = dict(armL=38, elbL=12, armR=38, elbR=12)
HEROI = dict(armL=40, elbL=-110, armR=165, elbR=5)
PRACA, PADARIA, QUARTO = "jeans_praca", "bakery", "calca_quarto"
CAM = (540, 960, 1.0)


def build():
    cal = dict(cor=1.0, botas=0.0, some=0.0, ph=0.0, mao=0.0, ab=0.0)
    st = Stage("cidade_ovos", dict(
        BASE,
        calca=(J.calca, dict(cal, z=50)), calca2=(J.calca, dict(cal, z=40)), calca3=(J.calca, dict(cal, z=40)), calca4=(J.calca, dict(cal, z=40)),
        arm=(J.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        justa=(C.justa, dict(aperta=1.0, ph=0.0, z=40)), ovos=(C.ovos, dict(q=0.0, ph=0.0, z=60)),
        ped=(O.pedestal, dict(ph=0.0, z=-120)), esti=(O.estilingue, dict(puxa=0.0, ph=0.0, z=40)), ovo=(O.ovo, dict(ph=0.0, z=50)),
        cel=(J.celular, dict(cor=0.0, n=1.0, z=60)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def gente(n, *a, **kw):
        return put(n, *a, **dict(dict(over=O.cartola) if n.startswith("pref") else {}, **kw))

    def estatua(t, x, y=G, s=0.86, n="estatua", **kw):
        """Dad on his pedestal, painted grey, holding very still."""
        prop("ped", t, x, y, s)
        return put(n, t, x, y=y - 172 * s, s=s * 0.94, **dict(dict(HEROI, expr="smile", z=-110), **kw))

    def anda(n, t0, t1, x0, x1, passo=0.3, **kw):
        """Waddles like a penguin from x0 to x1."""
        p = gente(n, t0, x0, **dict(dict(PINGUIM, expr="effort"), **kw))
        p.at(t0, t1 - t0, "lin", x=x1)
        k, i = t0, 0
        while k < t1 - 0.15:
            p.at(k, passo * 0.5, lean=9 if i % 2 else -9, jump=14).at(k + passo * 0.5, passo * 0.4, jump=0)
            k, i = k + passo, i + 1
        return p

    def dance(n, t0, t1, x, passo=0.38, **kw):
        return anda(n, t0, t1, x, x, passo, **dict(dict(PULA, expr="joy"), **kw))

    def start(t, t1):
        estatua(t, 165)
        for n, x, d in (("pad_ap", 445, 20), ("viz_ap", 655, 20), ("pref_ap", 870, 20)):
            anda(n, t, t1, x, x + d, s=0.84, y=G + 40)

    # 0. in this town, everybody wears egg-crushing pants
    t, a, b = 0.0, at(0, "usa"), at(0, "esmaga")
    st.scene(t)
    start(t, a)
    sh(t, a, PRACA, two(540, G - 40, 1.0), two(540, G - 40, 1.06))
    st.scene(a)
    prop("justa", a, 540, 860, 1.5, run=b)
    sh(a, b, "r_amar", CAM, (540, 940, 1.1))
    st.scene(b)
    prop("justa", b, 540, 770, 1.0, run=B1[0])
    prop("ovos", b, 540, 1270, 0.95, run=B1[0]).at(w(0, "ovos"), 0, q=1.0)
    st.f.shake(w(0, "ovos"), 0.3, 16)
    sh(b, B1[0], "r_roxo", CAM, (540, 960, 1.06))
    st.rule(0.05, a, "TODO MUNDO USA CALÇA ESMAGA OVOS")
    st.tag(b, B1[0], "ESMAGA OVOS!")
    sfx((0.03, "boom", 0.8), (0.3, "step_concrete", 0.6), (0.6, "step_concrete", 0.6), (0.9, "step_concrete", 0.6), (1.2, "step_concrete", 0.6),
        (a, "boing", 0.7), (w(0, "ovos"), "puf", 0.9))

    # 1. the baker, the neighbour, and even the mayor. Everybody walking like a penguin
    c = [at(1), at(1, "a"), at(1, "e"), at(1, "todo"), B1[1]]
    for k, (n, bg, txt) in enumerate((("pad_ap", PADARIA, "O PADEIRO"), ("viz_ap", PRACA, "A VIZINHA"), ("pref_ap", "prefeitura", "O PREFEITO"))):
        st.scene(c[k])
        gente(n, c[k], 540, expr=("dizzy", "effort", "worried")[k], **PINGUIM)
        z = 1.05 if k == 2 else 1.2
        sh(c[k], c[k + 1], bg, two(540, G - 70, z), two(540, G - 70, z + 0.1))
        (st.pow if k == 2 else st.tag)(c[k], c[k + 1], txt)
        sfx((c[k], "pop", 0.8))
    st.scene(c[3])
    for n, x in (("moc_ap", 40), ("pad_ap", 260), ("viz_ap", 480), ("mor_ap", 690), ("pref_ap", 900)):
        anda(n, c[3], c[4], x, x + 110, s=0.84)
    sh(c[3], c[4], PRACA, two(540, G - 60, 1.0), two(560, G - 60, 1.08))
    st.pow(w(1, "pinguim"), c[4], "PINGUIM!")
    sfx(*((c[3] + 0.3 * k, "step_concrete", 0.6) for k in range(6)))

    # 2. not me. I wear baggy pants. Much better!
    t, a, b = at(2), at(2, 2), at(2, "muito")
    st.scene(t)
    put("nico_j0", t, 540, expr="smug", **HIPS)
    sh(t, a, "r_azul", cl(540, "nico_j0", 1.2), cl(540, "nico_j0", 1.4))
    st.pow(w(2, "eu"), a, "MENOS EU!")
    st.scene(a)
    prop("calca", a, 540, 880, 1.45, run=b, cor=0.0, botas=1.0)
    sh(a, b, "r_lar", CAM, (540, 940, 1.1))
    st.tag(w(2, "calça"), b, "CALÇA LARGA")
    st.scene(b)
    dance("nico_j0", b, B1[2], 540)
    sh(b, B1[2], PRACA, two(540, G - 50, 1.25), two(540, G - 50, 1.4))
    st.pow(w(2, "melhor"), B1[2], "MUITO MELHOR!")
    sfx((t, "pop", 0.7), (a, "whoosh", 0.6), (b, "ding", 0.7))

    # 3. but then, they started stealing my pants!
    t, a = at(3), at(3, "começaram")
    st.scene(t)
    put("nico", t, 540, expr="worried", **OPEN)
    sh(t, a, QUARTO, cl(540, "nico", 1.2))
    st.scene(a)
    prop("calca", a, 540, 740, 1.05, run=B1[3], cor=3.0, some=1.0)
    put("nico", a, 540, y=G + 70, expr="angry", s=0.8, z=200, **UP)
    st.f.shake(a, 0.4, 14)
    sh(a, B1[3], "r_verm", CAM, (540, 960, 1.12))
    st.tag(w(3, "roubar"), B1[3], "ROUBARAM!")
    sfx((t, "ui_question", 0.5), (a, "boom", 0.7), (w(3, "calças"), "ui_error", 0.6))

    # 4. I had four: black, grey, light blue and dark blue
    t, a = at(4), at(4, "preta")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.2))
    st.tag(w(4, "quatro"), a, "4 CALÇAS LARGAS")
    cs = [a, at(4, "cinza"), at(4, "azul"), at(4, "e"), B1[4]]
    for k, bg in enumerate(("r_rosa", "r_amar", "r_lar", "r_menta")):
        st.scene(cs[k])
        prop("calca", cs[k], 540, 860, 1.15, run=cs[k + 1], cor=float(k), botas=1.0).at(cs[k] + 0.01, 0.15, "back", s=1.42)
        sh(cs[k], cs[k + 1], bg, CAM, (540, 960, 1.05))
        st.tag(cs[k], cs[k + 1], J.NOMES[k])
        sfx((cs[k], "pop", 0.8))
    sfx((t, "door_open", 0.6))

    # 5. Monday the black one vanished, Tuesday the grey one, Wednesday the light blue one
    d = [at(5), at(5, "terça"), at(5, "quarta"), B1[5]]
    for k in range(3):
        a, b, m = d[k], w(5, 1 + 4 * k) - 0.08, w(5, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (2 * k - 3) * 447 / 4 * 0.92, y=G - 730, s=0.5)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.05), (470 + 45 * k, G - 700, 1.18))
        st.tag(m, d[k + 1], "CADÊ A " + J.NOMES[k] + "?")
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 6. on Thursday I walked into the bakery. The baker was wiggling, in my black ones!
    t, a, b = at(6), at(6, 5), at(6, "com")
    st.scene(t)
    put("nico", t, 200, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50).walk(t, a, 560)
    sh(t, a, PADARIA, two(540, G - 50, 1.05), two(560, G - 50, 1.15))
    st.tag(w(6, "padaria"), a, "A PADARIA")
    st.scene(a)
    dance("pad_la", a, b, 540)
    sh(a, b, PADARIA, two(540, G - 50, 1.2), two(540, G - 50, 1.35))
    st.scene(b)
    dance("pad_la", b, B1[6], 540)
    fx(b, "sparkle", B1[6] - b, x=540, y=G - 120, s=1.8)
    sh(b, B1[6], "r_roxo", (540, G - 230, 1.6), (540, G - 200, 1.95))
    st.tag(b, B1[6], "A MINHA PRETA!")
    sfx((t, "door_open", 0.7), (a, "boing", 0.7), (b, "boom", 0.7), (w(6, "preta"), "sparkle", 0.6))

    # 7. f off, baker! Those pants are mine!
    t, a = at(7), at(7, "essa")
    st.scene(t)
    put("nico", t, 540, expr="angry", over=K.gorro, **UP)
    st.f.shake(t, 0.5, 16)
    sh(t, a, "r_verm", cl(540, "nico", 1.2), cl(540, "nico", 1.6))
    st.scene(a)
    put("nico", a, 250, y=G + 40, expr="angry", over=K.gorro, armR=90, elbR=0, z=60)
    gente("pad_la", a, 790, expr="shock", flip=-1, **OPEN)
    sh(a, B1[7], PADARIA, two(540, G - 70, 1.0), two(540, G - 70, 1.12))
    st.pow(w(7, "minha"), B1[7], "É MINHA!")
    sfx((t, "boom", 0.9), (a, "whoosh", 0.6), (w(7, "minha"), "thud", 0.8))

    # 8. "sorry! It's just that now I can sit down!"
    t, a = at(8), at(8, 1)
    st.scene(t)
    gente("pad_la", t, 540, expr="worried", **OPEN)
    sh(t, a, PADARIA, two(540, G - 60, 1.2))
    st.scene(a)
    p = gente("pad_la", a, 540, expr="joy", **UP)
    k, i = a, 0
    while k < B1[8] - 0.3:                                                   # squats, just because he can
        p.at(k, 0.24, squash=0.72, legL=38, legR=38).at(k + 0.28, 0.2, "back", squash=1.0, legL=6, legR=6)
        sfx((k, "boing", 0.5))
        k, i = k + 0.55, i + 1
    sh(a, B1[8], "r_amar", two(540, G - 50, 1.2), two(540, G - 50, 1.35))
    st.bub("AGORA EU|CONSIGO SENTAR!", a, B1[8], 540, 330, who="pad_la")
    sfx((t, "ui_pop", 0.6))

    # 9. the neighbour was jumping in the street in my grey ones; the mayor even gave a speech in my light blue ones
    t, a, b, c = at(9), at(9, "com"), at(9, 10), at(9, 16)
    st.scene(t)
    p = gente("viz_la", t, 540, expr="joy", **UP)
    for k in range(int((a - t) / 0.45)):
        p.at(t + 0.45 * k, 0.2, "out", jump=170).at(t + 0.45 * k + 0.2, 0.2, "lin", jump=0)
        sfx((t + 0.45 * k, "boing", 0.6))
    sh(t, a, PRACA, two(540, G - 130, 1.05), two(540, G - 130, 1.15))
    st.scene(a)
    dance("viz_la", a, b, 540)
    sh(a, b, "r_lar", (540, G - 230, 1.6), (540, G - 200, 1.95))
    st.tag(a, b, "A MINHA CINZA!")
    st.scene(b)
    gente("pref_la", b, 500, expr="proud", hold=mic_mao, armR=62, elbR=88, armL=110, elbL=20)
    sh(b, c, "prefeitura", two(540, G - 90, 1.05), two(540, G - 90, 1.15))
    st.pow(w(9, "discurso"), c, "DISCURSO!")
    st.scene(c)
    dance("pref_la", c, B1[9], 540)
    sh(c, B1[9], "r_rosa", (540, G - 230, 1.6), (540, G - 200, 1.95))
    st.tag(c, B1[9], "A MINHA AZUL CLARA!")
    sfx((a, "boom", 0.6), (b, "ui_pop", 0.7), (c, "boom", 0.6))

    # 10. "no more crushing eggs!" And the whole town clapped
    t, a = at(10), at(10, 4)
    st.scene(t)
    gente("pref_la", t, 540, expr="angry", **UP)
    sh(t, a, "prefeitura", two(540, G - 90, 1.08), two(540, G - 90, 1.25))
    st.bub("CHEGA DE|ESMAGAR OVOS!", t, a, 540, 430, who="pref_la")
    st.scene(a)
    for k, (n, x) in enumerate((("moc_ap", 120), ("pad_la", 335), ("pref_la", 545), ("viz_la", 755), ("mor_ap", 960))):
        dance(n, a, B1[10], x, passo=0.34 + 0.02 * k, s=0.84, **UP)
    fx(a, "burst", 0.6, x=540, y=G - 800, s=2.0)
    sh(a, B1[10], PRACA, two(540, G - 60, 1.0), two(540, G - 60, 1.08))
    st.pow(w(10, "aplaudiu"), B1[10], "ÊÊÊÊ!")
    sfx((t, "boom", 0.8), (a, "applause", 0.9))

    # 11. well, look at these: jeans, really baggy, button and zip, front pocket, hem over the boot, squeeze nothing
    t = at(11)
    je, la, bt, bo, ba, em, na = (at(11, k) for k in ("é", "bem", "tem", 12, 16, "cai", "não"))
    st.scene(t)
    put("nico_j3", t, 540, expr="joy", **UP)
    fx(t, "rays", je - t, x=540, y=G - 300)
    sh(t, je, PRACA, two(540, G + 10, 1.2), two(540, G + 50, 1.45))
    st.pow(t + 0.1, je, "OLHA ISSO!")
    st.scene(je)
    prop("calca", je, 540, 880, 1.45, run=bt, cor=3.0, botas=1.0)
    fx(je, "sparkle", bt - je, x=540, y=800, s=2.4)
    sh(je, la, "r_amar", CAM)
    sh(la, bt, "r_amar", (540, 960, 1.0), (540, 930, 1.12))
    st.tag(w(11, "jeans"), la, "JEANS")
    st.tag(la, bt, "BEM LARGONA")
    st.scene(bt)
    prop("calca", bt, 540, 1280, 2.3, run=bo, cor=1.0).at(w(11, "zíper"), 0.3, ab=1.0)
    sh(bt, bo, "r_azul", (540, 860, 1.0), (540, 820, 1.3))
    st.tag(w(11, "botão"), bo, "BOTÃO + ZÍPER")
    st.scene(bo)
    prop("calca", bo, 540, 1220, 2.2, run=ba, cor=0.0, mao=1.0)
    sh(bo, ba, "r_verde", (500, 860, 1.0), (400, 800, 1.3))
    st.tag(w(11, "bolso"), ba, "BOLSO NA FRENTE")
    st.scene(ba)
    prop("calca", ba, 540, 830, 1.4, run=na, cor=2.0, botas=1.0)
    sh(ba, em, "r_rosa", CAM, (540, 940, 1.08))
    sh(em, na, "r_rosa", (540, 1040, 1.6), (540, 1080, 1.85))
    st.tag(w(11, "barra"), em, "A BARRA")
    st.tag(em, na, "EM CIMA DA BOTA")
    st.scene(na)
    prop("calca", na, 540, 740, 1.1, run=B1[11], cor=3.0)
    prop("ovos", na, 540, 1290, 0.8, run=B1[11])
    sh(na, B1[11], "r_menta", CAM, (540, 960, 1.06))
    st.tag(w(11, "aperta"), B1[11], "OVOS SALVOS!")
    sfx((t, "ding", 0.6), (je, "pop", 0.7), (la, "cloth", 0.7), (bt, "pop", 0.7), (w(11, "zíper"), "ui_scratch", 0.8), (bo, "pop", 0.7), (ba, "pop", 0.7),
        (em, "step_concrete", 0.7), (na, "ding", 0.8))

    # 12. and the egg-crushers? They became slingshots!
    t, a = at(12), at(12, "viraram")
    st.scene(t)
    prop("justa", t, 540, 880, 1.4, run=a)
    sh(t, a, "r_roxo", CAM, (540, 940, 1.08))
    st.tag(t, a, "E AS ESMAGA OVOS?")
    st.scene(a)
    m = w(12, "estilingue") + 0.45
    prop("esti", a, 540, 1000, 1.15).at(a + 0.05, m - a - 0.1, "out", puxa=1.0).at(m, 0.08, "back", puxa=0.0)
    prop("ovo", a, -2000, 960, 1.0, run=B1[12]).at(m, 0, x=540, y=920).at(m, 0.35, "lin", y=-500, s=1.6)
    sh(a, B1[12], "r_azul", CAM, (540, 980, 1.05))
    st.tag(w(12, "estilingue"), B1[12], "ESTILINGUE!")
    sfx((t, "ui_question", 0.6), (a, "rise", 0.5), (m, "boing", 0.9), (m + 0.05, "whoosh", 0.9))

    # 13. I gave up; I sent everybody to the orange cart, and each one ordered their own
    t, a, b = at(13), at(13, "mandei"), at(13, 7)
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
    for n, x in (("moc_la", 120), ("pad_la", 335), ("pref_la", 545), ("viz_la", 755), ("mor_la", 960)):
        gente(n, b, x, s=0.84, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 800, s=1.8)
    sh(b, B1[13], PRACA, two(540, G - 60, 1.0), two(540, G - 60, 1.08))
    st.pow(w(13, "pediu"), B1[13], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 14. mystery solved, right? No! Where's the dark blue one?
    t, a, b = at(14), at(14, "não"), at(14, "cadê")
    st.scene(t)
    put("nico", t, 540, expr="proud", over=K.gorro, **HIPS)
    sh(t, a, QUARTO, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.tag(w(14, "resolvido"), a, "RESOLVIDO?")
    st.scene(a)
    put("nico", a, 540, expr="shock", over=K.gorro, **UP)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_verm", cl(540, "nico", 1.5))
    st.scene(b)
    prop("calca", b, 540, 860, 1.45, run=B1[14], cor=3.0, some=1.0)
    st.f.shake(w(14, "escura"), 0.4, 14)
    sh(b, B1[14], "r_azul", CAM, (540, 940, 1.12))
    st.tag(b, B1[14], "CADÊ A AZUL ESCURA?")
    sfx((w(14, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (w(14, "escura"), "boom", 0.7))

    # 15. then the statue in the square sneezed. It was my dad! In the dark blue jeans!
    t, a, b = at(15), at(15, "era"), at(15, "de")
    m = w(15, "espirrou")
    st.scene(t)
    estatua(t, 300, s=1.0).at(m, 0.08, lean=14, expr="effort").at(m + 0.3, 0.15, lean=0, expr="shock")
    put("nico", t, 790, expr="worried", flip=-1, over=K.gorro).at(m, 0, expr="shock")
    fx(m, "dust", 0.6, x=400, y=G - 560, s=1.7)
    sh(t, a, PRACA, two(540, G - 110, 1.0), two(460, G - 150, 1.14))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    estatua(a, 540, y=G - 130, s=1.0, n="pai_o", expr="worried", armR=30, elbR=-60, armL=30, elbL=-60)
    fx(a, "puf", 0.5, x=540, y=G - 400, s=1.5)
    sh(a, b, "r_amar", two(540, G - 280, 1.05), two(540, G - 280, 1.2))
    st.pow(a + 0.15, b, "PAI?!")
    st.scene(b)
    dance("pai_o", b, B1[15], 540)
    fx(b, "sparkle", B1[15] - b, x=540, y=G - 150, s=2.0)
    sh(b, B1[15], "r_verde", two(540, G - 50, 1.2), (540, G - 220, 1.75))
    st.tag(b, B1[15], "DE CALÇA AZUL ESCURA!")
    sfx((m, "puf", 0.9), (a, "boom", 0.8), (b, "laugh_crowd", 0.7), (w(15, "escura"), "sparkle", 0.7))

    # 16. comment: black, grey, light blue or dark blue?
    t = at(16)
    m = at(16, "azul")
    st.scene(t)
    for n, x, y, k, q in (("calca", 285, 660, 0, w(16, "preta")), ("calca2", 795, 660, 1, w(16, "cinza")), ("calca3", 285, 1180, 2, w(16, 4)), ("calca4", 795, 1180, 3, w(16, 7))):
        prop(n, t, x, y, 0.7, run=B1[16], cor=float(k)).at(q, 0.12, "back", s=0.8).at(q + 0.28, 0.15, s=0.7)
        sfx((q, "ding", 0.7))
    sh(t, m, "r_roxo", CAM, (540, 960, 1.03))
    sh(m, B1[16], "r_roxo", (540, 960, 1.03), CAM)
    st.tag(t, B1[16], "QUAL É A SUA?")
    sfx((t, "ui_pop", 0.7))

    # 17. and look at the statue back at the start: he was there all along! Because, in this town...
    t, a, b = at(17), at(17, "ele"), at(17, "porque")
    st.scene(t)
    start(t, a)
    prop("luz", t, 165, G - 420, 0.7, a=0.9, z=-260, run=a)
    sh(t, a, PRACA, two(540, G - 40, 1.0), two(330, G - 90, 1.3))
    st.tag(t + 0.1, a, "OLHA A ESTÁTUA!")
    st.scene(a)
    estatua(a, 540, s=1.0).at(a + 0.7, 0.06, blink=1.0).at(a + 0.85, 0.06, blink=0.0)
    sh(a, b, PRACA, (540, G - 420, 1.05), (540, G - 520, 1.9))
    st.tag(w(17, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, PRACA, two(540, G - 40, 1.1), two(540, G - 40, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (b, "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((6,), "epic"), ((14,), "dark"), ((16,), "light")])
