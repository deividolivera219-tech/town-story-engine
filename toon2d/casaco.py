"""'Primo, cade os meus casacos?': who is taking the zip hoodies? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import casaco_art as C
from . import gato_art as GA
from .datas import BASE, G, HOLD, LYING, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
MIC = dict(armR=50, elbR=105, hold=C.mic_mao)
SALA, GARAGEM, QUARTO = "casaco_sala", "casaco_clipe", "calca_quarto"
CAM = (540, 960, 1.0)
BANDA = (("primo_m", 230), ("pai_m", 540), ("vo_m", 850))
DURO = dict(armL=4, armR=4, elbL=0, elbR=0)                    # stiff, pretending to be a thing
AZUL, ROSA, VINHO, PRETO, CINZA = range(5)


def build():
    bl = dict(cor=0.0, ab=1.0, some=0.0, ph=0.0, mao=0.0)
    st = Stage("casaco", dict(
        BASE,
        blusao=(C.blusao, dict(bl, z=50)), **{"blusao%d" % k: (C.blusao, dict(bl, z=40)) for k in range(5)},
        arm=(C.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        mic=(C.mic, dict(ph=0.0, rot=0.0, z=60)),
        corda=(C.corda, dict(dx=200.0, dy=0.0, z=450)),
        base=(C.base, dict(z=-110)),
        cel=(C.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(GA.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, roupa=None, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def rack(t, x=185, s=0.78):
        """The neighbour pretending to be the coat rack."""
        prop("base", t, x, G - 24, s)
        return put("viz_m", t, x, y=G - 40, s=s, over=C.cabideiro, z=-120, **DURO)

    def start(t):
        rack(t)
        put("primo_m", t, 880, y=G - 40, s=0.78, expr="worried", z=-60, flip=-1)
        return put("nico", t, 530, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def rima(n, t0, t1, x, expr="joy", s=1.0):
        """Raps into the microphone, bouncing on the beat."""
        p = put(n, t0, x, expr=expr, s=s, armL=100, elbL=20, **MIC)
        k, i = t0, 0
        while k < t1 - 0.3:
            p.at(k, 0.18, lean=8 if i % 2 else -8, squash=0.94, armL=130 if i % 2 else 80).at(k + 0.18, 0.16, squash=1.0)
            k, i = k + 0.4, i + 1
        return p

    def brilho(t, t1, **kw):
        fx(t, "sparkle", t1 - t, **dict(dict(x=540, y=760, s=2.4), **kw))

    # 0. cousin! where are my hoodies?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(520, G - 10, 1.08))
    st.scene(a)
    prop("blusao", a, 540, 720, 1.0, run=B1[0], some=1.0)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.12))
    st.rule(0.05, B1[0], "CADÊ OS MEUS CASACOS?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "casacos"), "boom", 0.6))

    # 1. "it wasn't me, cousin!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    rack(t)
    put("primo_m", t, 640, expr="worried", **OPEN)
    sh(t, a, SALA, two(520, G - 60, 1.05), two(560, G - 90, 1.2))
    st.bub("NÃO FUI EU,|PRIMO!", t, a, 600, 330, who="primo_m")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had five zip hoodies: blue, pink, burgundy, black and grey
    t, a = at(2), at(2, "azul")
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.15))
    st.tag(w(2, "cinco"), a, "5 CASACOS DE ZÍPER")
    cs = [a, at(2, "rosa"), at(2, "vinho"), at(2, "preto"), at(2, "e"), B1[2]]
    for k, bg in enumerate(("r_amar", "r_menta", "r_azul", "r_lar", "r_roxo")):
        st.scene(cs[k])
        prop("blusao", cs[k], 540, 880, 1.1, run=cs[k + 1], cor=float(k))
        st.f.props["blusao"].at(cs[k] + 0.01, 0.18, "back", s=1.32)
        sh(cs[k], cs[k + 1], bg, CAM, (540, 960, 1.05))
        st.tag(cs[k], cs[k + 1], C.NOMES[k])
        sfx((cs[k], "pop", 0.8))
    sfx((t, "door_open", 0.6), (cs[4], "sparkle", 0.6))

    # 3. Monday the black one vanished, Tuesday the grey one, Wednesday the pink one
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(3):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (2 * k - 4) * 447 / 5 * 0.92, y=G - 730, s=0.5)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.05), (470 + 30 * k, G - 700, 1.2))
        st.tag(m, d[k + 1], "CADÊ O %s?" % C.NOMES[C.HANG[k]])
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. I suspected the cat, again; he turned up in a tie; innocent
    t, a, b = at(4), at(4, "ele"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 800, G, 0.85, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.pow(w(4, "novo"), a, "DE NOVO!")
    st.scene(a)
    prop("gato", a, 200, G - 60, 1.4, run=b, roupa=C.gravata).at(a, 0.5, "out", x=460)
    sh(a, b, "r_verde", (540, G - 420, 1.0), (600, G - 420, 1.25))
    st.tag(w(4, "gravata"), b, "DE GRAVATA?!")
    st.scene(b)
    prop("gato", b, 540, G - 100, 1.4, run=B1[4], happy=1.0, roupa=C.gravata)
    sh(b, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "whoosh", 0.4), (b, "ding", 0.8))

    def deitado(t, x, y, **kw):
        """Him lying down, foot tied to the blue hoodie."""
        prop("corda", t, x - 20, y - 20, 1.0, dx=180.0, dy=-70.0)
        prop("blusao", t, x + 240, y - 110, 0.4, cor=float(AZUL), z=440)
        return put("nico", t, x, y=y, z=420, **dict(LYING, **kw))

    # 5. then on Thursday I tied a hoodie to my foot, and pretended to sleep
    t, a, b = at(5), at(5, "amarrei"), at(5, 8)
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("cama", a, 470, G, 1.15)
    deitado(a, 660, G - 110, expr="smug")
    sh(a, b, QUARTO, (540, G - 220, 1.0), (600, G - 200, 1.15))
    st.tag(w(5, "amarrei"), b, "AMARRADO NO PÉ")
    st.scene(b)
    prop("cama", b, 470, G, 1.15)
    deitado(b, 660, G - 110, expr="smug", blink=1.0).at(w(5, "dormi") + 0.2, 0.1, blink=0.0)
    sh(b, B1[5], "calca_noite", (500, G - 220, 1.1), (440, G - 200, 1.4))
    st.pow(w(5, "dormi"), B1[5], "ZZZ... NÃO!")
    sfx((t, "cloth", 0.7), (a, "pop", 0.6), (b, "crickets", 0.6))

    # 6. in the small hours I got dragged through the house! A microphone fell. And here a microphone has only one owner
    t, a, b, c, m = at(6), at(6, "me"), at(6, "e"), at(6, 10), at(6, "só")
    st.scene(t)
    prop("cama", t, 470, G, 1.15)
    deitado(t, 660, G - 110, expr="worried")
    sh(t, a, "calca_noite", (600, G - 200, 1.2))
    st.scene(a)
    dx = 620
    deitado(a, 400, G + 50, expr="shock").at(a + 0.1, b - a - 0.1, "lin", x=400 + dx)
    for n in ("corda", "blusao"):
        p = st.f.props[n]
        p.at(a + 0.1, b - a - 0.1, "lin", x=(380 if n == "corda" else 640) + dx)
    for k in range(3):
        fx(a + 0.3 + 0.4 * k, "dust", 0.5, x=260 + 190 * k, y=G + 60, s=1.2)
    sh(a, b, SALA, (420, G - 240, 1.0), (860, G - 240, 1.0))
    st.pow(w(6, "arrastaram"), b, "SOCORRO!")
    st.scene(b)
    prop("mic", b, 540, -200, 1.9, rot=-60.0).at(b, w(6, "microfone") - b, "lin", y=820, rot=12.0)
    st.f.shake(w(6, "microfone"), 0.4, 14)
    sh(b, c, "r_amar", CAM, (540, 940, 1.1))
    st.tag(w(6, "microfone"), c, "UM MICROFONE!")
    st.scene(c)
    put("nico", c, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(c, m, "r_roxo", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("primo_m", m, 540, expr="smug", armL=40, elbL=-110, **MIC)
    sh(m, B1[6], "r_verm", two(540, G - 80, 1.1), two(540, G - 80, 1.3))
    st.pow(w(6, "dono"), B1[6], "O PRIMO!")
    sfx((t, "crickets", 0.5), (a + 0.1, "whoosh", 0.8), (w(6, "microfone"), "metal", 0.9), (c, "rise", 0.6), (w(6, "dono"), "boom", 0.8))

    # 7. I heard a beat and ran to the garage. I opened it
    t, a, b = at(7), at(7, "e"), at(7, "abri")
    st.scene(t)
    put("nico", t, 540, expr="worried", over=K.gorro, armR=150, elbR=-100)
    sh(t, a, SALA, cl(540, "nico", 1.2), cl(540, "nico", 1.35))
    st.pow(w(7, "batida"), a, "TUM TIS TUM")
    st.scene(a)
    prop("porta", a, 850, G - 30, 1.1)
    put("nico", a, 120, expr="effort", over=K.gorro).walk(a, b, 560, "run")
    sh(a, b, "calca_corredor", (540, G - 420, 1.0), (620, G - 420, 1.1))
    st.scene(b)
    prop("porta", b, 540, G, 1.25).at(b + 0.05, 0.4, open=1.0)
    sh(b, B1[7], GARAGEM, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((w(7, "batida"), "boom", 0.6), (w(7, "batida") + 0.3, "boom", 0.5), (a, "step_wood", 0.6), (a + 0.3, "step_wood", 0.6), (a + 0.6, "step_wood", 0.6), (b, "door_open", 1.0))

    # 8. it was my cousin, my dad and my gran, filming a rap video in MY hoodies!
    t, a, b, c, e = at(8), at(8, 4), at(8, "e"), at(8, "gravando"), at(8, "com")
    for p, q, (n, _) in zip((t, a, b), (a, b, c), BANDA):
        st.scene(p)
        rima(n, p, q, 540)
        sh(p, q, GARAGEM, two(540, G - 50, 1.25))
        sfx((p, "whoosh", 0.7))
    st.scene(c)
    for n, x in BANDA:
        rima(n, c, e, x, s=0.9)
    sh(c, e, GARAGEM, two(540, G - 60, 0.98), two(540, G - 60, 1.06))
    st.pow(w(8, "clipe"), e, "CLIPE DE RAP!")
    st.scene(e)
    for n, x, y, s, k in (("blusao1", 235, 1030, 0.68, CINZA), ("blusao2", 845, 1030, 0.68, ROSA), ("blusao", 540, 800, 0.98, PRETO)):
        prop(n, e, x, y, s, run=B1[8], cor=float(k))
    brilho(e, B1[8])
    sh(e, B1[8], "r_verde", CAM, (540, 940, 1.06))
    st.tag(e, B1[8], "OS MEUS CASACOS!")
    sfx((c, "applause", 0.5), (e, "boom", 0.8), (w(8, "casacos"), "sparkle", 0.6))

    # 9. and he even rhymed: "the cousin's hoodie, it looks a treat!"
    t, a, b = at(9), at(9, "casaco"), at(9, "ficou")
    st.scene(t)
    rima("primo_m", t, a, 680)
    put("nico", t, 260, y=G + 40, expr="shock", over=K.gorro, z=60)
    sh(t, a, GARAGEM, two(500, G - 40, 1.1))
    st.scene(a)
    rima("primo_m", a, B1[9], 540, expr="smug")
    sh(a, B1[9], GARAGEM, two(540, G - 40, 1.1), two(540, G - 40, 1.3))
    st.bub("CASACO DO PRIMO,|FICOU UM MIMO!", a, B1[9], 540, 330, who="primo_m")
    sfx((a, "boing", 0.6), (b, "ding", 0.6), (w(9, "mimo"), "applause", 0.4))

    # 10. and it did look stylish: sweatshirt cloth, fleece-lined, hood and zip, a big print on the front, unisex
    t = at(10)
    je, la, ca, zi, es, un = at(10, "é"), at(10, "flanelado"), at(10, "tem"), at(10, 9), at(10, 11), at(10, 16)
    st.scene(t)
    put("nico_m", t, 540, expr="joy", **UP)
    fx(t, "rays", je - t, x=540, y=G - 300)
    sh(t, je, SALA, two(540, G - 20, 1.2), two(540, G - 20, 1.45))
    st.pow(t + 0.1, je, "ESTILOSO!")
    st.scene(je)
    prop("blusao", je, 540, 900, 1.3, run=ca, cor=float(CINZA))
    brilho(la, ca, y=860)
    sh(je, la, "r_azul", CAM)
    sh(la, ca, "r_azul", (540, 960, 1.0), (540, 930, 1.15))
    st.tag(w(10, "moletom"), la, "MOLETOM")
    st.tag(la, ca, "FLANELADO")
    st.scene(ca)
    p = prop("blusao", ca, 540, 1180, 2.1, run=es, cor=float(ROSA), mao=0.0)
    p.at(zi, 0, mao=1.0).at(w(10, "zíper"), 0.35, ab=0.0)
    sh(ca, zi, "r_roxo", (540, 740, 1.0), (540, 660, 1.2))
    sh(zi, es, "r_roxo", (560, 800, 1.1), (560, 800, 1.3))
    st.tag(w(10, "capuz"), zi, "CAPUZ")
    st.tag(w(10, "zíper"), es, "+ ZÍPER")
    st.scene(es)
    prop("blusao", es, 620, 860, 1.9, run=un, cor=float(VINHO))
    sh(es, un, "r_lar", (540, 960, 1.0), (460, 960, 1.25))
    st.tag(w(10, "estampa"), un, "ESTAMPA GRANDONA")
    st.scene(un)
    for n, x in (("primo_m", 330), ("vo_m", 760)):
        put(n, un, x, expr="joy", **UP)
    sh(un, B1[10], "r_menta", two(540, G - 60, 1.05), two(540, G - 60, 1.2))
    st.tag(w(10, "unissex"), B1[10], "UNISSEX")
    sfx((t, "ding", 0.6), (je, "pop", 0.7), (la, "cloth", 0.7), (ca, "pop", 0.7), (w(10, "zíper"), "ui_scratch", 0.8), (es, "pop", 0.7), (w(10, "grandona"), "sparkle", 0.5), (un, "ding", 0.6))

    # 11. my gran dropped a rhyme, and dropped the microphone! The whole garage cheered!
    t, v, a = at(11), at(11, "e"), at(11, 10)
    q = w(11, "largou") + 0.1
    st.scene(t)
    rima("vo_m", t, v, 540)
    sh(t, v, GARAGEM, two(540, G - 50, 1.2), two(540, G - 50, 1.35))
    st.scene(v)
    put("vo_m", v, 480, expr="smug", hold=C.mic_mao, armR=88, elbR=0, armL=40, elbL=-110).at(q, 0, hold=None)
    prop("mic", v, -3000, G - 240, 0.42).at(q, 0, x=690, y=G - 290).at(q, 0.28, "lin", y=G - 30, rot=95.0)
    fx(q + 0.28, "dust", 0.4, x=690, y=G, s=1.0)
    st.f.shake(q + 0.28, 0.35, 14)
    sh(v, a, GARAGEM, two(560, G - 40, 1.25), two(580, G - 40, 1.4))
    st.pow(q + 0.28, a, "TUM!")
    st.scene(a)
    for n, x in (("primo_m", 240), ("nico", 540), ("pai_m", 840)):
        put(n, a, x, s=0.95, expr="joy", **UP)
    fx(a, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(a, B1[11], GARAGEM, two(540, G - 50, 0.98), two(540, G - 50, 1.08))
    sfx((q, "whoosh", 0.5), (q + 0.28, "boom", 0.8), (a, "applause", 0.9))

    # 12. I gave up; I went to the orange cart and ordered one for each
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    p = prop("cel", a, 540, 790, 1.05)
    for k in range(5):
        q = a + (b - a) * k / 5
        p.at(q, 0, cor=float(k), n=float(min(3, 1 + k)))
        sfx((q, "ui_pop", 0.5))
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    for n, x in BANDA:
        put(n, b, x, s=0.92, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "um"), B1[12], "UM PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: black, grey, pink, burgundy. Where's the blue one?
    t, a, b, c, e = at(13), at(13, "não"), at(13, "contei"), at(13, "preto"), at(13, "cadê")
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
    p = prop("arm", c, 540, G, 0.92, fora=16.0)
    for k, n in enumerate(("preto", "cinza", "rosa", "vinho")):
        p.at(w(13, n), 0, conta=float(k + 1))
        sfx((w(13, n), "ui_pop", 0.7))
    sh(c, e, QUARTO, (540, G - 640, 1.05), (540, G - 710, 1.18))
    st.scene(e)
    prop("blusao", e, 540, 890, 1.35, run=B1[13], cor=float(AZUL), some=1.0)
    st.f.shake(w(13, "azul"), 0.4, 14)
    sh(e, B1[13], "r_amar", CAM, (540, 940, 1.1))
    st.tag(e, B1[13], "CADÊ O AZUL?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "azul"), "boom", 0.7))

    # 14. then the coat rack sneezed. I pulled. It was the neighbour. In the blue one! And he doesn't even live here!
    t, a, b, c, e = at(14), at(14, "puxei"), at(14, "era"), at(14, "de"), at(14, "e")
    m = w(14, "espirrou")
    st.scene(t)
    rack(t, 300, 1.0).at(m, 0.08, lean=14, squash=0.92).at(m + 0.12, 0.25, "back", lean=0, squash=1.0)
    put("nico", t, 800, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=450, y=G - 420, s=1.6)
    sh(t, a, SALA, two(540, G - 60, 1.05), two(500, G - 60, 1.12))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    prop("base", a, 300, G - 24, 1.0)
    put("viz_m", a, 300, y=G - 40, expr="shock", z=-120, **DURO)
    put("nico", a, 790, expr="shock", flip=-1, over=K.gorro, hold=C.cabideiro, armR=150, elbR=10)
    sh(a, b, SALA, two(540, G - 90, 0.98))
    st.scene(b)
    put("viz_m", b, 540, expr="worried", armL=30, elbL=-60, armR=30, elbR=-60)
    sh(b, c, "r_amar", cl(540, "viz_m", 1.3), cl(540, "viz_m", 1.5))
    st.scene(c)
    put("viz_m", c, 540, expr="joy", **HIPS)
    sh(c, e, "r_menta", two(540, G - 50, 1.25), two(540, G - 50, 1.5))
    st.tag(c, e, "DE CASACO AZUL!")
    st.scene(e)
    put("viz_m", e, 300, expr="joy", **UP)
    put("nico", e, 780, expr="angry", flip=-1, **HIPS)
    sh(e, B1[14], SALA, two(540, G - 60, 1.05), two(540, G - 60, 1.2))
    st.pow(w(14, "mora"), B1[14], "NEM MORA AQUI!")
    sfx((m, "puf", 0.9), (a, "whoosh", 0.8), (b, "boom", 0.8), (c, "sparkle", 0.7), (e, "laugh_crowd", 0.7))

    # 15. comment: blue, pink, burgundy, black or grey?
    t = at(15)
    st.scene(t)
    for k, (x, y, n) in enumerate(((210, 680, "azul"), (540, 680, "rosa"), (870, 680, "vinho"), (365, 1080, "preto"), (715, 1080, "cinza"))):
        q = w(15, n)
        prop("blusao%d" % k, t, x, y, 0.44, run=B1[15], cor=float(k)).at(q, 0.15, "back", s=0.5).at(q + 0.3, 0.2, s=0.44)
        sfx((q, "ding", 0.7))
    sh(t, B1[15], "r_verde", CAM, (540, 960, 1.02))
    st.tag(t, B1[15], "QUAL É O SEU?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the coat rack back at the start: he was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ele"), at(16, 13)
    st.scene(t)
    start(t)
    prop("luz", t, 185, G - 260, 0.5, a=0.9, z=-260, run=a)
    sh(t, a, SALA, two(520, G - 10, 1.0), two(360, G - 40, 1.28))
    st.tag(t + 0.1, a, "OLHA O CABIDEIRO!")
    st.scene(a)
    rack(a, 540, 1.0)
    prop("luz", a, 540, G - 160, 0.8, a=0.7, z=-260, run=b)
    sh(a, b, SALA, (540, G - 350, 1.1), (540, G - 260, 1.5))
    st.tag(w(16, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b)
    sh(b, st.end, SALA, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((8,), "epic"), ((13,), "dark"), ((15,), "light")])
