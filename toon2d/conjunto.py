"""'Grandpa, where is my set?': who is taking the black T-shirt and trousers? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import conjunto_art as C
from .datas import BASE, G, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
SALA, MUSEU, QUARTO, CORR, RUA = "conj_sala", "conj_museu", "calca_quarto", "calca_corredor", "jeans_praca"
CAM = (540, 960, 1.0)
CAMISETA, CALCA, CONJUNTO = 0.0, 1.0, 2.0
QX, QY = 620, 600                                                  # the gold frame on the living-room wall


def build():
    pc = dict(q=2.0, some=0.0, ph=0.0, mao=0.0)
    st = Stage("conjunto", dict(
        BASE,
        peca=(C.peca, dict(pc, z=50)), **{"peca%d" % k: (C.peca, dict(pc, z=40)) for k in range(3)},
        arm=(C.armario, dict(fora=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        farinha=(K.farinha, dict(k=1.0, peg=0.0, z=-150)),
        pegada=(K.pegada, dict(ph=0.0, z=20)), chinelo=(K.chinelo, dict(ph=0.0, z=20)),
        caixa=(C.caixa, dict(ph=0.0, z=100)),
        quadro=(C.quadro, dict(q=2.0, treme=0.0, ph=0.0, z=-140)),
        manequim=(C.manequim, dict(ph=0.0, z=-120)), cordao=(C.cordao, dict(z=30)), placa=(C.placa, dict(z=-130)),
        cel=(C.celular, dict(n=1.0, z=60)),
        gato=(C.gato, dict(flip=1, oc=1.0, eyes=0.0, happy=0.0, ph=0.0, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def start(t):
        put("avo_a", t, 880, y=G - 40, s=0.78, expr="worried", z=-60, flip=-1)
        return put("nico", t, 400, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def vovo(t, x, **kw):
        return put("avo_a", t, x, over=C.cartola, **dict(dict(expr="proud", armL=100, elbL=20, armR=40, elbR=-110), **kw))

    def show(t, x=540):
        """The set on its plinth behind the rope."""
        prop("manequim", t, x, G, 0.92)
        prop("cordao", t, x, G + 50, 0.95)

    # 0. grandpa! where is my set?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t)
    sh(t, a, SALA, two(540, G - 10, 1.0), two(540, G - 10, 1.06))
    st.scene(a)
    prop("peca", a, 540, 740, 0.72, run=B1[0], some=1.0)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.62, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.1))
    st.rule(0.05, B1[0], "CADÊ O MEU CONJUNTO?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "conjunto"), "boom", 0.6))

    # 1. "it wasn't me, grandson!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    put("avo_a", t, 300, expr="worried", **OPEN)
    sh(t, a, SALA, two(470, G - 20, 1.05), two(450, G - 60, 1.15))
    st.bub("NÃO FUI EU,|MEU NETO!", t, a, 320, 480, who="avo_a")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had a brand-new black set: the T-shirt, the trousers, and a giant signature on both
    t, a, b, c = at(2), at(2, 6), at(2, 8), at(2, 10)
    st.scene(t)
    prop("peca", t, 540, 850, 0.78, run=a)
    fx(t, "rays", a - t, x=540, y=850)
    fx(w(2, "novinho"), "sparkle", a - w(2, "novinho"), x=540, y=760, s=2.4)
    sh(t, a, "r_amar", CAM, (540, 930, 1.1))
    st.tag(w(2, "conjunto"), a, "1 CONJUNTO PRETO")
    for p, q, n, bg, k in ((a, b, "CAMISETA", "r_menta", CAMISETA), (b, c, "CALÇA", "r_azul", CALCA)):
        st.scene(p)
        prop("peca", p, 540, 890, 1.1, run=q, q=k).at(p + 0.01, 0.18, "back", s=1.32)
        sh(p, q, bg, CAM, (540, 960, 1.05))
        st.tag(p, q, n)
        sfx((p, "pop", 0.8))
    m = at(2, "dos")
    st.scene(c)
    prop("peca", c, 760, 860, 1.9, run=m, q=CAMISETA)
    sh(c, m, "r_lar", (540, 960, 1.0), (500, 920, 1.15))
    st.tag(w(2, "assinatura"), m, "ASSINATURA GIGANTE")
    st.scene(m)
    prop("peca0", m, 290, 800, 0.72, run=B1[2], q=CAMISETA)
    prop("peca1", m, 800, 860, 0.9, run=B1[2], q=CALCA)
    sh(m, B1[2], "r_roxo", CAM, (540, 960, 1.05))
    st.tag(m, B1[2], "DOS DOIS LADOS")
    sfx((t, "door_open", 0.6), (c, "sparkle", 0.7), (m, "pop", 0.7))

    # 3. Monday the T-shirt vanished, Tuesday the trousers, Wednesday my patience
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(2):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(2 ** k - 1)).at(m, 0, fora=float(2 ** (k + 1) - 1))
        fx(m, "puf", 0.45, x=540 + (2 * k - 3) * 447 / 4 * 0.92, y=G - 730, s=0.55)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.05), (470 + 30 * k, G - 700, 1.2))
        st.tag(m, d[k + 1], ("CADÊ A CAMISETA?", "CADÊ A CALÇA?")[k])
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))
    a, b = d[2], w(3, 9) - 0.08
    st.scene(a)
    prop("folha", a, 540, 860, 1.15, dia=2.0)
    sh(a, b, QUARTO, CAM)
    st.scene(b)
    p = put("nico", b, 540, expr="angry", **UP)
    for k in range(6):
        p.at(b + 0.2 * k, 0.1, lean=7 if k % 2 else -7)
    st.f.shake(w(3, "paciência"), 0.5, 14)
    sh(b, d[3], "r_verm", cl(540, "nico", 1.3), cl(540, "nico", 1.7))
    st.pow(w(3, "paciência"), d[3], "AAAAAH!")
    sfx((a, "cloth", 0.7), (b, "rise", 0.6), (w(3, "paciência"), "boom", 0.8))

    # 4. I suspected the cat, again; he turned up in sunglasses; innocent
    t, a, b = at(4), at(4, "ele"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 800, G, 0.85, run=a, flip=-1, oc=0.0)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.pow(w(4, "novo"), a, "DE NOVO!")
    st.scene(a)
    prop("gato", a, 200, G - 60, 1.4, run=b).at(a, 0.5, "out", x=460)
    sh(a, b, "r_verde", (540, G - 420, 1.0), (600, G - 420, 1.25))
    st.tag(w(4, "óculos"), b, "ÓCULOS ESCUROS?!")
    st.scene(b)
    prop("gato", b, 540, G - 100, 1.4, run=B1[4])
    sh(b, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.12))
    st.pow(b + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "whoosh", 0.4), (b, "ding", 0.8))

    # 5. then on Thursday I spread flour on the floor, and stayed hidden
    t, a, b = at(5), at(5, "espalhei"), at(5, 7)
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("farinha", a, 540, G - 40, 1.05, k=0.0).at(a + 0.1, 0.9, "out", k=1.0)
    put("nico", a, 540, y=G + 40, expr="smug", over=K.gorro, hold=K.saco_farinha, armR=95, elbR=40, z=80)
    sh(a, b, CORR, two(560, G - 40, 1.0), two(560, G - 40, 1.12))
    st.pow(w(5, "farinha"), b, "FARINHA!")
    st.scene(b)
    prop("farinha", b, 540, G - 40, 1.05)
    prop("caixa", b, 540, G + 90, 1.15, run=B1[5])
    sh(b, B1[5], CORR, two(540, G - 20, 1.05), two(540, G + 60, 1.4))
    st.tag(w(5, "escondido"), B1[5], "ESCONDIDO")
    sfx((t, "cloth", 0.7), (w(5, "farinha"), "whoosh", 0.8), (b, "pop", 0.7), (b + 0.3, "crickets", 0.5))

    # 6. in the morning there were prints all over the house! Slipper prints. And here slippers have only one owner
    t, a, b, c, m = at(6), at(6, 7), at(6, "chinelo"), at(6, 10), at(6, "só")
    st.scene(t)
    prop("farinha", t, 540, G - 40, 1.05, peg=5.0)
    sh(t, a, CORR, (540, G - 260, 1.0), (540, G - 60, 1.3))
    st.tag(w(6, "pegada"), a, "PEGADA NA CASA INTEIRA!")
    st.scene(a)
    prop("pegada", a, 540, 860, 1.3, run=b)
    sh(a, b, "r_azul", CAM)
    st.scene(b)
    prop("chinelo", b, 540, 850, 1.5, run=c)
    st.f.shake(b, 0.4, 14)
    sh(b, c, "r_amar", CAM, (540, 960, 1.15))
    st.tag(b + 0.05, c, "DE CHINELO!")
    st.scene(c)
    put("nico", c, 540, expr="shock", over=K.gorro, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(c, m, "r_roxo", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("avo_a", m, 540, expr="smug", hold=lambda cv, x, y: K.chinelo(cv, x, y - 90, 0.42), armR=140, elbR=20, armL=40, elbL=-110)
    sh(m, B1[6], "r_verm", two(540, G - 80, 1.1), two(540, G - 80, 1.3))
    st.pow(w(6, "dono"), B1[6], "O VÔ!")
    sfx((t, "bird", 0.5), (a, "ding", 0.5), (b, "boom", 0.8), (c, "rise", 0.6), (w(6, "dono"), "boom", 0.8))

    # 7. I followed the flour to the garage. I opened it
    t, a, b = at(7), at(7, "até"), at(7, "abri")
    st.scene(t)
    prop("farinha", t, 540, G - 40, 1.05, peg=5.0)
    put("nico", t, 330, y=G + 120, expr="worried", over=K.gorro, hold=K.lupa, armR=60, elbR=50, z=80).walk(t, a, 560)
    sh(t, a, CORR, two(540, G - 20, 1.05))
    st.scene(a)
    prop("porta", a, 790, G - 30, 1.1)
    put("nico", a, 180, expr="effort", over=K.gorro).walk(a, b, 480, "run")
    sh(a, b, CORR, (540, G - 420, 1.0), (620, G - 420, 1.1))
    st.scene(b)
    prop("porta", b, 540, G, 1.25).at(b + 0.05, 0.4, open=1.0)
    sh(b, B1[7], MUSEU, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((t, "step_wood", 0.5), (a, "step_wood", 0.6), (a + 0.3, "step_wood", 0.6), (b, "door_open", 1.0))

    # 8. it was my grandpa! He had opened a museum, with a queue outside, just to show MY set!
    t, a, b, c, m = at(8), at(8, 4), at(8, "com"), at(8, "só"), at(8, 16)
    st.scene(t)
    vovo(t, 540, armL=165, armR=165, elbL=10, elbR=10, expr="joy")
    sh(t, a, MUSEU, two(540, G - 50, 1.25))
    st.scene(a)
    show(a, 620)
    vovo(a, 190, z=80)
    sh(a, b, MUSEU, two(540, G - 60, 1.0), two(540, G - 60, 1.05))
    st.scene(b)
    prop("placa", b, 920, G, 1.0)
    for n, x in (("tia_a", 100), ("viz_a", 290), ("vo_a", 480), ("pai_a", 665)):
        put(n, b, x, s=0.76, expr="joy")
    sh(b, c, RUA, two(540, G - 60, 1.0), two(560, G - 60, 1.06))
    st.pow(w(8, "fila"), c, "FILA NA PORTA!")
    st.scene(c)
    show(c, 540)
    fx(c, "rays", B1[8] - c, x=540, y=G - 480)
    sh(c, m, MUSEU, two(540, G - 130, 1.0), two(540, G - 130, 1.1))
    st.scene(m)
    prop("peca", m, 540, 890, 0.82, run=B1[8])
    fx(m, "sparkle", B1[8] - m, x=540, y=760, s=2.4)
    sh(m, B1[8], "r_verm", CAM, (540, 940, 1.06))
    st.tag(m, B1[8], "O MEU CONJUNTO!")
    sfx((t, "boom", 0.8), (a, "sparkle", 0.6), (b, "laugh_crowd", 0.5), (c, "rise", 0.5), (m, "boom", 0.8))

    # 9. he thought the print was a famous person's autograph! "Five reais a photo, grandson!"
    t, a, b = at(9), at(9, "autógrafo"), at(9, "cinco")
    e = at(9, "que")
    st.scene(t)
    vovo(t, 540, hold=K.lupa, armR=70, elbR=60)
    sh(t, e, MUSEU, two(540, G - 60, 1.25))
    st.scene(e)
    prop("peca", e, 730, 870, 1.8, run=a, q=CAMISETA)
    sh(e, a, "r_lar", CAM, (480, 940, 1.15))
    st.tag(e, a, "A ESTAMPA")
    st.scene(a)
    prop("quadro", a, 290, 930, 1.0, q=CAMISETA)
    vovo(a, 760, flip=-1, armR=120, elbR=10)
    sh(a, b, MUSEU, two(540, G - 60, 1.05), two(540, G - 60, 1.15))
    st.pow(a, b, "AUTÓGRAFO?!")
    st.scene(b)
    vovo(b, 620, expr="smug", armR=95, elbR=20, hold=C.nota)
    put("nico", b, 200, y=G + 50, expr="shock", over=K.gorro, z=60)
    sh(b, B1[9], MUSEU, two(500, G - 20, 1.05), two(540, G - 20, 1.15))
    st.bub("CINCO REAIS A FOTO,|MEU NETO!", b, B1[9], 560, 400, who="avo_a")
    sfx((a, "sparkle", 0.6), (b, "coin", 0.8), (w(9, "foto"), "ui_pop", 0.6))

    # 10. and it really is a work of art: roomy T-shirt, wide trousers with a drawstring, the print all the way down. The look comes ready!
    t, ca, cl_, co, es, ja = at(10), at(10, 6), at(10, 10), at(10, "com"), at(10, 18), at(10, "já")
    st.scene(t)
    prop("quadro", t, 540, 860, 1.9)
    fx(t, "sparkle", ca - t, x=540, y=780, s=2.4)
    sh(t, ca, "r_amar", CAM, (540, 900, 1.08))
    st.tag(w(10, "obra"), ca, "OBRA DE ARTE!")
    st.scene(ca)
    prop("peca", ca, 540, 890, 1.35, run=cl_, q=CAMISETA)
    sh(ca, cl_, "r_azul", CAM, (540, 940, 1.06))
    st.tag(w(10, "larguinha"), cl_, "LARGUINHA")
    st.scene(cl_)
    prop("peca", cl_, 540, 900, 1.35, run=co, q=CALCA)
    sh(cl_, co, "r_menta", CAM, (540, 940, 1.06))
    st.tag(w(10, "larga"), co, "CALÇA LARGA")
    st.scene(co)
    prop("peca", co, 540, 1290, 2.2, run=es, q=CALCA, mao=1.0)
    sh(co, es, "r_roxo", CAM, (540, 900, 1.15))
    st.tag(w(10, "cordão"), es, "CORDÃO NA CINTURA")
    st.scene(es)
    prop("peca", es, 760, 1750, 2.0, run=ja).at(es + 0.2, ja - es - 0.3, "lin", y=300)
    sh(es, ja, "r_lar", CAM, CAM)
    st.tag(es + 0.1, ja, "ESTAMPA DE LADO")
    st.scene(ja)
    put("nico_a", ja, 540, expr="joy", **UP)
    fx(ja, "rays", B1[10] - ja, x=540, y=G - 300)
    sh(ja, B1[10], "r_verde", two(540, G - 20, 1.2), two(540, G - 20, 1.35))
    st.tag(ja, B1[10], "LOOK PRONTO!")
    sfx((t, "sparkle", 0.7), (ca, "pop", 0.7), (cl_, "pop", 0.7), (co, "cloth", 0.7), (es, "whoosh", 0.6), (ja, "ding", 0.8))

    # 11. my dad paid twice! My gran cried in front of the trousers!
    t, a = at(11), at(11, 6)
    st.scene(t)
    put("pai_a", t, 300, expr="joy", hold=C.nota, armR=95, elbR=20)
    vovo(t, 800, flip=-1, expr="joy", armR=85, elbR=10)
    sh(t, a, MUSEU, two(540, G - 60, 1.05), two(540, G - 60, 1.18))
    st.pow(w(11, "duas"), a, "2 VEZES!")
    st.scene(a)
    prop("quadro", a, 770, 950, 1.05, q=CALCA)
    put("vo_a", a, 260, expr="cry", armR=120, elbR=10, armL=150, elbL=-100)
    sh(a, B1[11], MUSEU, two(520, G - 80, 1.05), two(480, G - 80, 1.2))
    st.pow(w(11, "chorou"), B1[11], "BUÁÁÁ!")
    sfx((w(11, "pagou"), "coin", 0.8), (w(11, "duas"), "coin", 0.9), (w(11, "chorou"), "sad", 0.6))

    # 12. I gave up; I went to the orange cart and ordered another one
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    prop("cel", a, 540, 790, 1.05)
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    put("nico", b, 540, y=G + 60, expr="joy", s=0.9, z=-10, **UP)
    prop("peca", b, 540, 560, 0.56, run=B1[12])
    fx(b, "burst", 0.6, x=540, y=640, s=1.8)
    sh(b, B1[12], "r_lar", CAM, (540, 950, 1.05))
    sfx((t, "powerdown", 0.5), (a, "ui_pop", 0.6), (b, "coin", 0.9))

    # 13. mystery solved, right? No! I went to put the new one on. Where is it?
    t, a, b, c = at(13), at(13, "não"), at(13, "fui"), at(13, "cadê")
    st.scene(t)
    put("nico", t, 540, expr="proud", over=K.gorro, **HIPS)
    sh(t, a, QUARTO, cl(540, "nico", 1.15), cl(540, "nico", 1.3))
    st.tag(w(13, "resolvido"), a, "RESOLVIDO?")
    st.scene(a)
    put("nico", a, 540, expr="shock", over=K.gorro, **UP)
    st.f.shake(a, 0.3, 14)
    sh(a, b, "r_verm", cl(540, "nico", 1.5))
    st.scene(b)
    prop("arm", b, 540, G, 0.92, fora=3.0)
    sh(b, c, QUARTO, (540, G - 640, 1.05), (450, G - 720, 1.35))
    st.scene(c)
    prop("peca", c, 540, 860, 0.85, run=B1[13], some=1.0)
    st.f.shake(c, 0.4, 14)
    sh(c, B1[13], "r_amar", CAM, (540, 940, 1.1))
    st.tag(c, B1[13], "CADÊ O NOVO?!")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (b, "door_open", 0.6), (c, "boom", 0.7))

    # 14. then I looked at the living-room wall. He had framed my set! And the cat in sunglasses? He was the guard!
    t, a, b, c = at(14), at(14, "ele"), at(14, 12), at(14, "era")
    st.scene(t)
    put("nico", t, 300, expr="worried", over=K.gorro)
    sh(t, a, SALA, two(480, G - 20, 1.1), (560, 800, 1.35))
    st.scene(a)
    prop("quadro", a, QX, QY, 1.0, run=b)
    prop("luz", a, QX, QY, 0.8, a=0.7, z=-260, run=b)
    sh(a, b, SALA, (QX, QY + 20, 1.9), (QX, QY + 20, 2.3))
    st.tag(w(14, "emoldurou"), b, "ELE EMOLDUROU!")
    st.scene(b)
    prop("gato", b, 540, G - 60, 1.3, run=c)
    sh(b, c, "r_verde", (560, G - 400, 1.0), (620, G - 420, 1.3))
    st.tag(w(14, "óculos"), c, "O GATO?!")
    st.scene(c)
    prop("gato", c, 480, G + 20, 1.1, run=B1[14], oc=2.0)
    st.f.shake(w(14, "segurança"), 0.4, 14)
    sh(c, B1[14], SALA, two(560, G - 40, 1.0), two(560, G - 60, 1.15))
    sfx((t, "ui_question", 0.5), (a, "boom", 0.8), (w(14, "emoldurou"), "sparkle", 0.6), (c, "zap", 0.6), (w(14, "segurança"), "boom", 0.9))

    # 15. comment: just the T-shirt, just the trousers, or the set?
    t = at(15)
    st.scene(t)
    for k, (x, y, s, q) in enumerate(((270, 660, 0.58, w(15, "camiseta")), (270, 1120, 0.58, w(15, "calça")), (785, 890, 0.62, w(15, "conjunto")))):
        prop("peca%d" % k, t, x, y, s, run=B1[15], q=float(k)).at(q, 0.15, "back", s=s * 1.14).at(q + 0.35, 0.2, s=s)
        sfx((q, "ding", 0.7))
    sh(t, B1[15], "r_verde", CAM, (540, 960, 1.02))
    st.tag(t, B1[15], "QUAL VOCÊ USAVA?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the wall back at the start: it was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ele"), at(16, 13)
    st.scene(t)
    start(t)
    sh(t, a, SALA, two(540, G - 10, 1.0), (580, 900, 1.25))
    st.tag(t + 0.1, a, "OLHA A PAREDE!")
    st.scene(a)
    prop("quadro", a, QX, QY, 1.0, run=b)
    sh(a, b, SALA, (QX, QY + 60, 1.5), (QX, QY + 20, 2.2))
    st.tag(w(16, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b)
    sh(b, st.end, SALA, two(540, G - 10, 1.12), two(540, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((8,), "epic"), ((13,), "dark"), ((15,), "light")])
