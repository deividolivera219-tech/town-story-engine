"""'Pai, cade as minhas blusas?': who is taking the polo shirts? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import polo_art as P
from .datas import BASE, G, HOLD, LYING, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
MUQUE = dict(armL=100, elbL=90, armR=100, elbR=90)
SALA, GARAGEM, QUARTO, CORR = "polo_sala", "polo_garagem", "calca_quarto", "calca_corredor"
CAM = (540, 960, 1.0)
HOMENS = (("vo_p", 250), ("pai_p", 540), ("viz_p", 830))


def build():
    polo = dict(cor=0.0, ab=0.6, some=0.0, ph=0.0, mao=0.0)
    st = Stage("polo", dict(
        BASE,
        polo=(P.polo, dict(polo, z=50)), polo2=(P.polo, dict(polo, z=40)), polo3=(P.polo, dict(polo, z=40)),
        arm=(P.armario, dict(fora=0.0, conta=0.0, sino=0.0, ph=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        sino=(P.sino, dict(ph=0.0, z=20)),
        perfume=(P.perfume, dict(ph=0.0, z=20)),
        cheiro=(P.cheiro, dict(ph=0.0, z=-150)),
        espelho=(P.espelho, dict(ph=0.0, z=-200)),
        cel=(P.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(P.gato, dict(flip=1, eyes=0.0, happy=0.0, mouth=0.0, ph=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def sofa(t, t1, **kw):
        return prop("gato", t, 870, G - 178, 0.5, run=t1, flip=-1, **dict(dict(z=-150), **kw))

    def start(t, t1):
        """The opening picture: the cat is already on the sofa, in a polo."""
        sofa(t, t1)
        put("pai_p", t, 160, y=G - 40, s=0.74, expr="worried", z=-60)
        return put("nico", t, 500, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def pose(n, t0, t1, x, **kw):
        """Shows off the muscles, changing side now and then."""
        p = put(n, t0, x, expr="proud", **dict(MUQUE, **kw))
        k, i = t0, 0
        while k < t1 - 0.2:
            p.at(k, 0.2, "back", lean=7 if i % 2 else -7, armL=112 if i % 2 else 84, armR=84 if i % 2 else 112)
            k, i = k + 0.55, i + 1
        return p

    # 0. dad! where are my shirts?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t, a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("polo", a, 540, 680, 1.05, run=B1[0], some=1.0)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.12))
    st.rule(0.05, B1[0], "CADÊ AS MINHAS BLUSAS?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "blusas"), "boom", 0.6))

    # 1. "it wasn't me, son!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    sofa(t, a)
    put("pai_p", t, 480, expr="worried", **OPEN)
    sh(t, a, SALA, two(540, G - 60, 1.1), two(520, G - 90, 1.28))
    st.bub("NÃO FUI EU,|FILHO!", t, a, 540, 330, who="pai_p")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had six ribbed polos with a zip: three black and three white
    t, a, z, b, c = at(2), at(2, "caneladas"), at(2, "com"), at(2, 7), at(2, "e")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 700, 1.3))
    st.tag(w(2, "seis"), a, "6 POLOS")
    st.scene(a)
    prop("polo", a, 540, 1090, 1.9, run=z, cor=0.0)
    sh(a, z, "r_amar", (540, 960, 1.0), (540, 980, 1.2))
    st.tag(a, z, "CANELADA")
    st.scene(z)
    prop("polo", z, 540, 1200, 2.3, run=b, cor=1.0)
    sh(z, b, "r_azul", (540, 900, 1.0), (540, 860, 1.25))
    st.tag(z, b, "COM ZÍPER")
    for q0, q1, k, bg, name in ((b, c, 0.0, "r_lar", "3 PRETAS"), (c, B1[2], 1.0, "r_roxo", "3 BRANCAS")):
        st.scene(q0)
        for n, x, y, s in (("polo2", 245, 1090, 0.72), ("polo3", 835, 1090, 0.72), ("polo", 540, 800, 1.05)):
            prop(n, q0, x, y, s * 0.8, run=q1, cor=k)
            st.f.props[n].at(q0 + 0.01, 0.2, "back", s=s)
        sh(q0, q1, bg, CAM, (540, 960, 1.06))
        st.tag(q0, q1, name)
        sfx((q0, "pop", 0.8))
    sfx((t, "door_open", 0.6), (a, "cloth", 0.8), (z, "ui_scratch", 0.5), (w(2, "brancas"), "sparkle", 0.6))

    # 3. Monday a black one vanished, Tuesday a white one, Wednesday another black one
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(3):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (-372 + 149 * k) * 0.92, y=G - 770, s=0.45)
        sh(b, d[k + 1], QUARTO, (430, G - 640, 1.2), (400, G - 720, 1.45))
        st.tag(m, d[k + 1], ("SUMIU UMA PRETA!", "SUMIU UMA BRANCA!", "SUMIU OUTRA PRETA!")[k])
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. I suspected the cat; I smelled the cat; innocent (in a white polo)
    t, a, b = at(4), at(4, "cheirei"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 800, G, 0.85, run=a, flip=-1)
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

    # 5. then on Thursday I tied a little bell to the hanger, and pretended to sleep
    t, a, m, b = at(5), at(5, "amarrei"), at(5, "no"), at(5, 8)
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("sino", a, 540, 780, 1.3, run=m)
    sh(a, m, "r_rosa", CAM, (540, 960, 1.1))
    st.tag(w(5, "sininho"), m, "SININHO!")
    st.scene(m)
    prop("arm", m, 540, G, 0.92, run=b, fora=7.0, sino=1.0)
    sh(m, b, QUARTO, (440, G - 780, 1.3), (430, G - 850, 1.6))
    st.scene(b)
    prop("cama", b, 540, G, 1.05, z=-150)
    put("nico", b, 740, y=G - 100, z=300, expr="smug", blink=1.0, **LYING).at(w(5, "dormi") + 0.2, 0.1, blink=0.0)
    sh(b, B1[5], "calca_noite", two(540, G - 20, 1.15), two(560, G - 10, 1.4))
    st.pow(w(5, "dormi"), B1[5], "ZZZ... NÃO!")
    sfx((t, "cloth", 0.7), (w(5, "sininho"), "ding", 0.7), (m, "ding", 0.5), (b, "crickets", 0.6))

    # 6. in the small hours: ding, ding! And a smell of perfume! In this house only one person bathes in it
    t, a, b, c, m = at(6), at(6, "blim"), at(6, 4), at(6, 9), at(6, "só")
    st.scene(t)
    prop("cama", t, 540, G, 1.05, z=-150)
    put("nico", t, 740, y=G - 100, z=300, expr="worried", **LYING)
    sh(t, a, "calca_noite", two(540, G - 20, 1.2), two(560, G - 10, 1.35))
    st.scene(a)
    prop("sino", a, 540, 800, 1.35, run=b)
    st.f.shake(a, 0.6, 10)
    sh(a, b, "r_amar", CAM, (540, 960, 1.15))
    st.tag(a, b, "BLIM! BLIM!")
    st.scene(b)
    prop("perfume", b, 620, 900, 1.35, run=c)
    sh(b, c, "r_roxo", CAM, (540, 960, 1.12))
    st.tag(w(6, "perfume"), c, "PERFUME!")
    st.scene(c)
    put("nico", c, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(c, m, "r_azul", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("pai_p", m, 640, expr="smug", **HIPS)
    prop("perfume", m, 230, G - 190, 0.75, run=B1[6])
    sh(m, B1[6], "r_verm", two(520, G - 60, 1.05), two(560, G - 60, 1.25))
    st.pow(w(6, "banho"), B1[6], "O PAI!")
    sfx((t, "crickets", 0.5), (w(6, 2), "ding", 0.9), (w(6, 3), "ding", 0.9), (b, "whoosh", 0.6), (c, "rise", 0.6), (w(6, "banho"), "boom", 0.8))

    # 7. I followed the smell to the garage door. I opened it
    t, a, b = at(7), at(7, "até"), at(7, "abri")
    st.scene(t)
    prop("cheiro", t, 640, G + 60, 1.0, run=a)
    put("nico", t, 330, y=G + 120, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(t, a, 560)
    sh(t, a, CORR, two(540, G - 20, 1.05))
    st.scene(a)
    prop("porta", a, 740, G)
    put("nico", a, 330, expr="worried", over=K.gorro, armR=80, elbR=10)
    sh(a, b, SALA, two(560, G - 50, 1.15), two(620, G - 60, 1.35))
    st.tag(w(7, "garagem"), b, "PORTA DA GARAGEM")
    st.scene(b)
    prop("porta", b, 540, G, 1.25, open=1.0)
    sh(b, B1[7], GARAGEM, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((t, "step_wood", 0.6), (t + 0.4, "step_wood", 0.6), (t + 0.8, "step_wood", 0.6), (b, "door_open", 1.0))

    # 8. it was my dad, my grandpa and the neighbour, posing in the mirror in MY polos!
    t, a, b, c, e = at(8), at(8, 4), at(8, "e"), at(8, "fazendo"), at(8, "as")
    for p, q, n in ((t, a, "pai_p"), (a, b, "vo_p"), (b, c, "viz_p")):
        st.scene(p)
        pose(n, p, q, 540)
        sh(p, q, GARAGEM, two(540, G - 40, 1.25))
        sfx((p, "pop", 0.8))
    st.scene(c)
    prop("espelho", c, 540, G - 60, 1.1)
    for n, x in HOMENS:
        pose(n, c, e, x, s=0.85, z=20 if n == "pai_p" else 0, armL=100, armR=100)
    sh(c, e, GARAGEM, two(540, G - 60, 0.98))
    st.tag(w(8, "pose"), e, "POSE NO ESPELHO")
    st.scene(e)
    for n, x, s, k in (("polo2", 225, 0.72, 1.0), ("polo3", 855, 0.72, 0.0), ("polo", 540, 1.05, 0.0)):
        prop(n, e, x, 1090 if n != "polo" else 800, s, run=B1[8], cor=k)
    fx(e, "sparkle", B1[8] - e, x=540, y=760, s=2.4)
    sh(e, B1[8], "r_roxo", CAM, (540, 940, 1.08))
    st.tag(e, B1[8], "AS MINHAS POLOS!")
    sfx((c, "applause", 0.5), (e, "boom", 0.8), (w(8, "polos"), "sparkle", 0.6))

    # 9. and he didn't even hide it: "son, look at dad's shape!"
    t, a = at(9), at(9, "filho")
    st.scene(t)
    pose("pai_p", t, a, 680)
    put("nico", t, 270, y=G + 40, expr="shock", over=K.gorro, z=60)
    sh(t, a, GARAGEM, two(500, G - 40, 1.15))
    st.scene(a)
    pose("pai_p", a, B1[9], 540)
    fx(a, "sparkle", B1[9] - a, x=540, y=G - 300, s=2.0)
    sh(a, B1[9], "r_lar", two(540, G - 40, 1.15), two(540, G - 60, 1.4))
    st.bub("OLHA O SHAPE|DO PAI!", a, B1[9], 540, 330, who="pai_p")
    sfx((a, "boing", 0.7), (w(9, "shape"), "sparkle", 0.7))

    # 10. and it did look good: ribbed all over, polo collar, a zip to open or close, a neat sleeve on the arm
    t = at(10)
    ca, go, zi, ma, br = at(10, "é"), at(10, "tem"), at(10, 10), at(10, 16), at(10, "certinha")
    st.scene(t)
    put("nico_p", t, 540, expr="joy", **HIPS)
    fx(t, "rays", ca - t, x=540, y=G - 300)
    sh(t, ca, SALA, two(540, G - 20, 1.2), two(540, G - 60, 1.45))
    st.pow(t + 0.1, ca, "FICOU BONITO!")
    st.scene(ca)
    prop("polo", ca, 540, 920, 1.45, run=go, cor=0.0)
    sh(ca, go, "r_azul", (540, 960, 1.0), (540, 930, 1.15))
    st.tag(w(10, "canelada") - 0.1, go, "TODA CANELADA")
    st.scene(go)
    prop("polo", go, 540, 1330, 2.3, run=zi, cor=1.0)
    sh(go, zi, "r_roxo", (540, 900, 1.0), (540, 800, 1.25))
    st.tag(w(10, "golinha"), zi, "GOLINHA POLO")
    st.scene(zi)
    p = prop("polo", zi, 540, 1130, 1.75, run=ma, cor=0.0, mao=1.0, ab=0.0)
    p.at(w(10, "abre"), 0.25, ab=1.0).at(w(10, "fecha"), 0.25, ab=0.0)
    sh(zi, ma, "r_amar", (540, 860, 1.0), (540, 820, 1.15))
    st.tag(zi, w(10, "abre"), "ZÍPER")
    st.tag(w(10, "abre"), w(10, "fecha"), "ABRE")
    st.tag(w(10, "fecha"), ma, "FECHA")
    st.scene(ma)
    put("nico_q", ma, 540, expr="proud", **MUQUE).at(br, 0.2, "back", armR=115).at(br + 0.4, 0.2, armR=100)
    sh(ma, br, "r_menta", two(540, G - 40, 1.2), two(540, G - 40, 1.3))
    sh(br, B1[10], "r_menta", (600, G - 330, 1.9), (610, G - 330, 2.2))
    st.tag(w(10, "manga"), B1[10], "MANGA CERTINHA")
    sfx((t, "ding", 0.6), (ca, "cloth", 0.8), (go, "pop", 0.7), (w(10, "abre"), "ui_scratch", 0.8), (w(10, "fecha"), "ui_scratch", 0.8), (ma, "pop", 0.7), (br, "boing", 0.6))

    # 11. grandpa flexed, and grandma whistled! It suited all three
    t, v, a = at(11), at(11, "e"), at(11, "combinou")
    st.scene(t)
    put("vo_p", t, 540, expr="effort", armL=20, armR=20).at(w(11, "muque") - 0.1, 0.25, "back", **MUQUE)
    fx(w(11, "muque"), "burst", 0.5, x=540, y=G - 420, s=1.4)
    sh(t, v, GARAGEM, two(540, G - 40, 1.2), two(540, G - 40, 1.35))
    st.scene(v)
    put("vo_n", v, 540, expr="joy", armL=40, elbL=-110, armR=120, elbR=110)
    fx(w(11, "assobiou"), "hearts", a - w(11, "assobiou"), x=540, y=G - 560)
    sh(v, a, "r_rosa", two(540, G - 20, 1.15), two(540, G - 40, 1.3))
    st.pow(w(11, "assobiou"), a, "FIU FIU!")
    st.scene(a)
    for n, x in HOMENS:
        pose(n, a, B1[11], x, s=0.92, armL=100, armR=100)
    sh(a, B1[11], GARAGEM, two(540, G - 40, 0.98), two(540, G - 40, 1.08))
    st.tag(w(11, "três"), B1[11], "NOS TRÊS!")
    sfx((w(11, "muque"), "boing", 0.8), (w(11, "assobiou"), "fiiiu", 0.7), (a, "ding", 0.7), (w(11, "três"), "applause", 0.5))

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
    for n, x in HOMENS:
        put(n, b, x, s=0.92, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "uma"), B1[12], "UMA PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: three black, two white. Where's the other white one?
    t, a, b, c, d, e = at(13), at(13, "não"), at(13, "contei"), at(13, "três"), at(13, "duas"), at(13, "cadê")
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
    for q0, q1, k, bg, name in ((c, d, 0.0, "r_lar", "3 PRETAS"), (d, e, 1.0, "r_azul", "2 BRANCAS")):
        st.scene(q0)
        for n, x, y, s in (("polo2", 245, 1090, 0.72), ("polo3", 835, 1090, 0.72), ("polo", 540, 800, 1.05)):
            prop(n, q0, x, y, s, run=q1, cor=k, some=1.0 if k and n == "polo3" else 0.0)
        sh(q0, q1, bg, CAM, (540, 960, 1.06))
        st.tag(q0, q1, name)
        sfx((q0, "ui_pop", 0.8))
    st.scene(e)
    prop("polo", e, 540, 860, 1.4, run=B1[13], cor=1.0, some=1.0)
    st.f.shake(w(13, "outra"), 0.4, 14)
    sh(e, B1[13], "r_roxo", CAM, (540, 940, 1.15))
    st.tag(e, B1[13], "CADÊ A OUTRA?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "outra"), "boom", 0.7))

    # 14. then the sofa miaowed. I looked. It was the cat. In a white polo!
    t, a, b, c = at(14), at(14, "olhei"), at(14, "era"), at(14, "de")
    st.scene(t)
    put("nico", t, 400, expr="shock", over=K.gorro)
    sh(t, a, SALA, cl(400, "nico", 1.25), cl(400, "nico", 1.4))
    st.pow(w(14, "miou"), a, "MIAU!")
    st.scene(a)
    sofa(a, b)
    put("nico", a, 330, expr="shock", over=K.gorro, armR=95, elbR=10)
    sh(a, b, SALA, two(600, G - 60, 1.1), two(680, G - 60, 1.2))
    st.scene(b)
    prop("gato", b, 540, G - 60, 1.4, run=c, eyes=1.0)
    sh(b, c, "r_amar", (560, G - 380, 1.0), (570, G - 380, 1.12))
    st.scene(c)
    prop("gato", c, 540, G - 60, 1.4, run=B1[14], happy=1.0)
    fx(c, "sparkle", B1[14] - c, x=540, y=G - 350, s=2.0)
    sh(c, B1[14], "r_rosa", (560, G - 380, 1.0), (580, G - 340, 1.2))
    st.tag(c, B1[14], "DE POLO BRANCA!")
    sfx((w(14, "miou"), "ui_question", 0.8), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "laugh_crowd", 0.7), (w(14, "branca"), "sparkle", 0.7))

    # 15. comment: team black or team white?
    t, a, b = at(15), at(15, "preta"), at(15, "ou")
    st.scene(t)
    for n, x, l, q in (("polo2", 290, "nico_q", a), ("polo3", 790, "nico_p", w(15, "branca"))):
        p = prop(n, t, x, 640, 0.62, cor=0.0 if n == "polo2" else 1.0)
        p.at(q, 0.2, "back", s=0.8).at(q + 0.45, 0.2, s=0.62)
        put(l, t, x, s=0.9, expr="joy", **UP)
        sfx((q, "ding", 0.7))
    sh(t, b, QUARTO, CAM, (540, 960, 1.04))
    sh(b, B1[15], QUARTO, (540, 960, 1.04), (540, 960, 1.0))
    st.tag(t, B1[15], "PRETA OU BRANCA?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the sofa back at the start: he was already in a polo! And there was I, shouting...
    t, a, b = at(16), at(16, "ele"), at(16, 12)
    st.scene(t)
    start(t, a)
    prop("luz", t, 870, G - 260, 0.45, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(700, G - 60, 1.3))
    st.tag(t + 0.1, a, "OLHA O SOFÁ!")
    st.scene(a)
    sofa(a, b, happy=1.0)
    prop("luz", a, 870, G - 260, 0.6, a=0.7, z=-260, run=b)
    sh(a, b, SALA, (840, G - 260, 1.8), (850, G - 260, 2.4))
    st.tag(a, b, "JÁ TAVA DE POLO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((8,), "epic"), ((13,), "dark"), ((15,), "light")])
