"""'Brother, where are my tank tops?': who is taking the ribbed tank tops? The end runs back into the start. See datas.py for how to run it.

Narration: ElevenLabs "Paulo - Social media".
"""
from . import calca_art as K
from . import gato_art as GA
from . import regata_art as C
from .datas import BASE, G, HOLD, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
COZ, LAJE, QUARTO, CORR = "reg_cozinha", "reg_laje", "calca_quarto", "calca_corredor"
CAM = (540, 960, 1.0)
TURMA = (("irmao_r", 230), ("pai_r", 540), ("vo_r", 850))
PRETA, BRANCA, CINZA = 0.0, 1.0, 2.0


def build():
    pc = dict(cor=0.0, some=0.0, ph=0.0)
    st = Stage("regata", dict(
        BASE,
        peca=(C.peca, dict(pc, z=50)), **{"peca%d" % k: (C.peca, dict(pc, z=40)) for k in range(3)},
        arm=(C.armario, dict(fora=0.0, conta=0.0, z=-100)),
        folha=(K.folhinha, dict(dia=0.0, z=90)),
        termo=(C.termometro, dict(n=25.0, ph=0.0, z=60)),
        teto=(C.teto, dict(ph=0.0, cai=0.0, z=40)),
        grelha=(C.grelha, dict(ph=0.0, z=-140)), mesa=(C.mesa, dict(z=-40)),
        gel=(C.geladeira, dict(ab=0.0, olho=1.0, treme=0.0, ph=0.0, z=-130)),
        cel=(C.celular, dict(cor=0.0, n=1.0, z=60)),
        gato=(GA.gato, dict(flip=1, eyes=0.0, happy=0.0, ph=0.0, roupa=None, z=0)),
    ))
    st.end = st.f.duration = st.black                                       # no end card: the last word calls the first one
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx

    def start(t, t1):
        prop("gel", t, 185, G - 40, 0.8, run=t1)
        put("irmao_r", t, 890, y=G - 40, s=0.78, expr="worried", z=-60, flip=-1)
        return put("nico", t, 530, y=G + 60, expr="shock", s=1.1, z=60, **UP)

    def samba(n, t0, t1, x, expr="joy", y=G, **kw):
        """Dances to the pagode: hips left, hips right."""
        p = put(n, t0, x, y=y, expr=expr, **dict(dict(armL=120, elbL=40, armR=120, elbR=40), **kw))
        k, i = t0, 0
        while k < t1 - 0.3:
            p.at(k, 0.16, lean=9 if i % 2 else -9, squash=0.94).at(k + 0.16, 0.14, squash=1.0)
            k, i = k + 0.34, i + 1
        return p

    # 0. brother! where are my tank tops?!
    t, a = 0.0, at(0, "cadê")
    st.scene(t)
    start(t, a)
    sh(t, a, COZ, two(520, G - 10, 1.0), two(520, G - 10, 1.07))
    st.scene(a)
    prop("peca", a, 540, 740, 1.0, run=B1[0], some=1.0, cor=BRANCA)
    put("nico", a, 540, y=G + 70, expr="shock", s=0.8, z=200, **UP)
    st.f.shake(a, 0.5, 14)
    sh(a, B1[0], "r_verm", CAM, (540, 960, 1.12))
    st.rule(0.05, B1[0], "CADÊ AS MINHAS REGATAS?!")
    sfx((0.03, "boom", 0.8), (0.05, "whoosh", 0.6), (a, "ui_error", 0.6), (w(0, "regatas"), "boom", 0.6))

    # 1. "it wasn't me, bro!" Liar
    t, a = at(1), at(1, "mentira")
    st.scene(t)
    prop("gel", t, 185, G - 40, 0.8, run=a)
    put("irmao_r", t, 640, expr="worried", **OPEN)
    sh(t, a, COZ, two(520, G - 60, 1.05), two(560, G - 90, 1.2))
    st.bub("NÃO FUI EU,|MANO!", t, a, 600, 330, who="irmao_r")
    st.scene(a)
    put("nico", a, 540, expr="angry", **HIPS)
    sh(a, B1[1], "r_verm", cl(540, "nico", 1.35), cl(540, "nico", 1.7))
    st.pow(a + 0.05, B1[1], "MENTIRA!")
    sfx((t, "ui_pop", 0.6), (a, "thud", 0.8))

    # 2. I had six ribbed tank tops: two black, two white and two grey
    t, a = at(2), at(2, 5)
    st.scene(t)
    prop("arm", t, 540, G, 0.92)
    sh(t, a, QUARTO, (540, G - 520, 1.0), (540, G - 720, 1.15))
    st.tag(w(2, "seis"), a, "6 REGATAS CANELADAS")
    cs = [a, at(2, 7), at(2, "e"), B1[2]]
    for k, bg in enumerate(("r_amar", "r_azul", "r_lar")):
        st.scene(cs[k])
        prop("peca0", cs[k], 330, 800, 0.98, run=cs[k + 1], cor=float(k))
        prop("peca1", cs[k], 730, 960, 0.98, run=cs[k + 1], cor=float(k)).at(cs[k] + 0.12, 0.18, "back", s=1.08)
        sh(cs[k], cs[k + 1], bg, CAM, (540, 960, 1.05))
        st.tag(cs[k], cs[k + 1], "2 %sS" % C.NOMES[k])
        sfx((cs[k], "pop", 0.8), (cs[k] + 0.12, "pop", 0.6))
    sfx((t, "door_open", 0.6))

    # 3. Monday the black ones vanished, Tuesday the white ones, Wednesday the grey ones
    d = [at(3), at(3, "terça"), at(3, "quarta"), B1[3]]
    for k in range(3):
        a, b, m = d[k], w(3, 1 + 4 * k) - 0.08, w(3, 3 + 4 * k)
        st.scene(a)
        prop("folha", a, 540, 860, 1.15, dia=float(k))
        sh(a, b, QUARTO, CAM)
        st.scene(b)
        prop("arm", b, 540, G, 0.92, fora=float(4 ** k - 1)).at(m, 0, fora=float(4 ** (k + 1) - 1))
        for h in (2 * k, 2 * k + 1):
            fx(m, "puf", 0.45, x=540 + (2 * h - 5) * 447 / 6 * 0.92, y=G - 730, s=0.45)
        sh(b, d[k + 1], QUARTO, (520, G - 640, 1.05), (470 + 70 * k, G - 700, 1.2))
        st.tag(m, d[k + 1], "CADÊ AS %sS?" % C.NOMES[k])
        sfx((a, "cloth", 0.7), (m, "puf", 0.8), (m + 0.1, "ui_error", 0.4))

    # 4. I suspected the cat, again; he turned up in a duck ring; innocent
    t, a, b = at(4), at(4, "ele"), at(4, "inocente")
    st.scene(t)
    put("nico", t, 230, expr="smug", over=K.gorro, hold=K.lupa, armR=70, elbR=60)
    prop("gato", t, 800, G, 0.85, run=a, flip=-1)
    sh(t, a, QUARTO, two(540, G - 60, 1.1))
    st.pow(w(4, "novo"), a, "DE NOVO!")
    st.scene(a)
    prop("gato", a, 200, G - 60, 1.35, run=b, roupa=C.boia).at(a, 0.5, "out", x=510)
    sh(a, b, "r_azul", (540, G - 420, 1.0), (560, G - 420, 1.15))
    st.tag(w(4, "boia"), b, "BOIA DE PATINHO?!")
    st.scene(b)
    prop("gato", b, 550, G - 100, 1.35, run=B1[4], happy=1.0, roupa=C.boia)
    sh(b, B1[4], "r_menta", (540, G - 380, 1.0), (540, G - 380, 1.1))
    st.pow(b + 0.05, B1[4], "INOCENTE!")
    sfx((t, "ui_question", 0.5), (a, "whoosh", 0.4), (w(4, "patinho"), "boing", 0.6), (b, "ding", 0.8))

    # 5. then on Thursday it hit forty degrees. And there was I, in a hoodie!
    t, a, b = at(5), at(5, "fez"), at(5, "e")
    st.scene(t)
    prop("folha", t, 540, 860, 1.15, dia=3.0)
    sh(t, a, QUARTO, CAM)
    st.scene(a)
    prop("termo", a, 410, 900, 1.25, run=b).at(a, b - a - 0.25, "lin", n=40.0)
    sh(a, b, "r_lar", CAM, (540, 960, 1.1))
    st.scene(b)
    p = put("nico_m", b, 540, expr="dizzy", armL=12, armR=12)
    for k in range(6):
        p.at(b + 0.25 * k, 0.25, lean=8 if k % 2 else -8)
    fx(b, "rays", B1[5] - b, x=540, y=300)
    sh(b, B1[5], "r_lar", two(540, G - 40, 1.2), two(540, G - 60, 1.4))
    st.pow(w(5, "casaco"), B1[5], "SOCORRO!")
    sfx((t, "cloth", 0.7), (a, "rise", 0.7), (w(5, "graus"), "ding", 0.7), (w(5, "casaco"), "deflate", 0.7))

    # 6. out of nowhere sauce dripped on my head! I looked up. And in this house barbecue has only one owner
    t, a, c, m = at(6), at(6, "olhei"), at(6, 10), at(6, "só")
    q = w(6, "pingou")
    st.scene(t)
    prop("teto", t, 540, 860, 0.9).at(q - 0.1, 0.28, "lin", cai=0.5).at(q + 0.19, 0, cai=-0.1)
    put("nico", t, 540, y=G + 20, expr="neutral", over=K.gorro).at(q + 0.18, 0, over=C.molho, expr="shock").at(q + 0.18, 0.1, squash=0.9).at(q + 0.28, 0.15, squash=1.0)
    sh(t, a, QUARTO, two(540, G - 110, 1.0), two(540, G - 110, 1.15))
    st.pow(q + 0.18, a, "PLOFT!")
    st.scene(a)
    prop("teto", a, 540, 1240, 1.5, run=c)
    sh(a, c, QUARTO, (540, 900, 1.0), (540, 800, 1.25))
    st.tag(a + 0.1, c, "MOLHO NO TETO?!")
    st.scene(c)
    put("nico", c, 540, expr="shock", over=C.molho, armL=150, elbL=-100, armR=150, elbR=-100)
    sh(c, m, "r_roxo", cl(540, "nico", 1.35), cl(540, "nico", 1.6))
    st.scene(m)
    put("irmao_r", m, 540, expr="smug", hold=C.espeto, armR=80, elbR=60, armL=40, elbL=-110)
    sh(m, B1[6], "r_verm", two(540, G - 80, 1.1), two(540, G - 80, 1.3))
    st.pow(w(6, "dono"), B1[6], "O IRMÃO!")
    sfx((q + 0.18, "puf", 0.8), (a, "ui_question", 0.6), (c, "rise", 0.6), (w(6, "dono"), "boom", 0.8))

    # 7. I heard a pagode, and climbed to the rooftop. I opened the door
    t, a, b = at(7), at(7, "e"), at(7, "abri")
    st.scene(t)
    put("nico", t, 540, expr="worried", over=C.molho, armR=150, elbR=-100)
    sh(t, a, QUARTO, cl(540, "nico", 1.2), cl(540, "nico", 1.35))
    st.pow(w(7, "pagode"), a, "TUM TCHÁ TUM!")
    st.scene(a)
    prop("porta", a, 790, G - 230, 1.0)
    put("nico", a, 160, y=G + 40, expr="effort", over=C.molho).walk(a, b, 520, "run").at(a, b - a, "lin", y=G - 120)
    sh(a, b, CORR, (540, G - 460, 1.0), (620, G - 500, 1.1))
    st.scene(b)
    prop("porta", b, 540, G, 1.25).at(b + 0.05, 0.4, open=1.0)
    sh(b, B1[7], LAJE, (540, G - 420, 1.0), (540, G - 420, 1.4))
    sfx((w(7, "pagode"), "boom", 0.5), (w(7, "pagode") + 0.3, "tick", 0.6), (a, "step_wood", 0.6), (a + 0.3, "step_wood", 0.6), (a + 0.6, "step_wood", 0.6), (b, "door_open", 1.0))

    # 8. it was my brother, my dad and my gran, having a barbecue, in MY tank tops!
    t, a, b, c, e = at(8), at(8, 4), at(8, "e"), at(8, "fazendo"), at(8, "com")
    for p, q, (n, _) in zip((t, a, b), (a, b, c), TURMA):
        st.scene(p)
        samba(n, p, q, 540, **(dict(hold=C.espeto, armR=80, elbR=60) if n == "irmao_r" else {}))
        sh(p, q, LAJE, two(540, G - 50, 1.25))
        sfx((p, "whoosh", 0.7))
    st.scene(c)
    prop("grelha", c, 870, G - 10, 0.85, run=e)
    for n, x in (("vo_r", 120), ("pai_r", 350), ("irmao_r", 600)):
        samba(n, c, e, x, s=0.88, **(dict(hold=C.espeto, armR=80, elbR=60) if n == "irmao_r" else {}))
    sh(c, e, LAJE, two(540, G - 60, 1.0), two(560, G - 60, 1.08))
    st.pow(w(8, "churrasco"), e, "CHURRASCO!")
    st.scene(e)
    for n, x, y, s, k in (("peca1", 250, 1030, 0.76, BRANCA), ("peca2", 830, 1030, 0.76, CINZA), ("peca", 540, 800, 1.0, PRETA)):
        prop(n, e, x, y, s, run=B1[8], cor=k)
    fx(e, "sparkle", B1[8] - e, x=540, y=760, s=2.4)
    sh(e, B1[8], "r_verde", CAM, (540, 940, 1.06))
    st.tag(e, B1[8], "AS MINHAS REGATAS!")
    sfx((c, "applause", 0.5), (e, "boom", 0.8), (w(8, "regatas"), "sparkle", 0.6))

    # 9. and he even shouted: "in a tank top nobody pays for the meat!"
    t, a = at(9), at(9, "de")
    st.scene(t)
    prop("grelha", t, 860, G - 10, 0.85, run=a)
    samba("irmao_r", t, a, 560, hold=C.espeto, armR=80, elbR=60)
    put("nico", t, 190, y=G + 40, expr="shock", over=C.molho, z=60)
    sh(t, a, LAJE, two(520, G - 40, 1.05))
    st.scene(a)
    prop("grelha", a, 890, G - 10, 0.85, run=B1[9])
    samba("irmao_r", a, B1[9], 480, expr="smug", hold=C.espeto, armR=80, elbR=60)
    sh(a, B1[9], LAJE, two(540, G - 40, 1.1), two(520, G - 40, 1.25))
    st.bub("DE REGATA, NINGUÉM|PAGA A CARNE!", a, B1[9], 500, 330, who="irmao_r")
    sfx((a, "boing", 0.6), (w(9, "carne"), "applause", 0.5))

    # 10. and it did look stylish: ribbed, close-fitting, on its own or under a shirt, and the kit comes with two
    t, ca, ju, da, ou, ki = at(10), at(10, "é"), at(10, "justinha"), at(10, "dá"), at(10, "ou"), at(10, 18)
    st.scene(t)
    put("nico_r2", t, 540, expr="joy", **UP)
    fx(t, "rays", ca - t, x=540, y=G - 300)
    sh(t, ca, COZ, two(540, G - 20, 1.2), two(540, G - 20, 1.45))
    st.pow(t + 0.1, ca, "ESTILOSO!")
    st.scene(ca)
    prop("peca", ca, 540, 930, 1.9, run=ju, cor=CINZA)
    sh(ca, ju, "r_azul", CAM, (540, 900, 1.15))
    st.tag(w(10, "canelada"), ju, "CANELADA")
    st.scene(ju)
    put("nico_r0", ju, 540, expr="proud", **HIPS)
    sh(ju, da, "r_menta", two(540, G - 40, 1.35), two(540, G - 20, 1.6))
    st.tag(ju, da, "JUSTINHA NO CORPO")
    st.scene(da)
    put("nico_r1", da, 540, expr="joy", **UP)
    sh(da, ou, "r_amar", two(540, G - 50, 1.25), two(540, G - 50, 1.4))
    st.tag(w(10, "sozinha"), ou, "SOZINHA")
    st.scene(ou)
    put("nico_rc", ou, 540, expr="proud", **HIPS)
    sh(ou, ki, "r_lar", two(540, G - 50, 1.25), two(540, G - 50, 1.45))
    st.tag(ou, ki, "POR BAIXO DA CAMISA")
    st.scene(ki)
    prop("peca0", ki, 330, 860, 1.0, run=B1[10], cor=PRETA)
    prop("peca1", ki, 750, 940, 1.0, run=B1[10], cor=BRANCA).at(w(10, "duas"), 0.2, "back", s=1.12)
    sh(ki, B1[10], "r_verde", CAM, (540, 950, 1.05))
    st.tag(ki, B1[10], "KIT COM 2")
    sfx((t, "ding", 0.6), (ca, "pop", 0.7), (ju, "cloth", 0.7), (da, "pop", 0.7), (ou, "cloth", 0.7), (ki, "pop", 0.7), (w(10, "duas"), "ding", 0.8))

    # 11. my gran danced samba on the table! The neighbour even jumped the wall!
    t, a = at(11), at(11, 8)
    st.scene(t)
    prop("mesa", t, 540, G, 1.1)
    samba("vo_r", t, a, 540, y=G - 258, z=300, s=0.92)
    for n, x in (("irmao_r", 130), ("pai_r", 950)):
        put(n, t, x, s=0.85, expr="joy", z=-80, **UP)
    sh(t, a, LAJE, two(540, G - 190, 1.0), two(540, G - 220, 1.2))
    st.scene(a)
    m = w(11, "pulou")
    put("viz_r", a, 800, y=G - 190, s=0.9, expr="effort", z=-90, **UP).at(m - 0.1, 0.28, "out", y=G - 480, x=680).at(m + 0.18, 0.26, "lin", y=G, x=500).at(m + 0.44, 0.1, squash=0.8, expr="joy").at(m + 0.54, 0.16, squash=1.0)
    fx(m + 0.44, "dust", 0.5, x=500, y=G, s=1.3)
    sh(a, B1[11], LAJE, two(600, G - 150, 1.0), two(540, G - 90, 1.12))
    st.pow(m + 0.44, B1[11], "PULOU!")
    sfx((t, "applause", 0.6), (w(11, "sambou"), "boing", 0.6), (m - 0.1, "whoosh", 0.8), (m + 0.44, "thud", 0.9))

    # 12. I gave up; I went to the orange cart and ordered a kit for each
    t, a, b = at(12), at(12, "entrei"), at(12, 5)
    st.scene(t)
    put("nico", t, 540, expr="sad", over=C.molho, armL=5, armR=5)
    sh(t, a, QUARTO, cl(540, "nico", 1.25))
    st.scene(a)
    p = prop("cel", a, 540, 790, 1.05)
    for k in range(3):
        q = a + (b - a) * k / 3
        p.at(q, 0, cor=float(k), n=float(k + 1))
        sfx((q, "ui_pop", 0.5))
    sh(a, b, "r_lar", CAM, (540, 940, 1.08))
    st.scene(b)
    for n, x in TURMA:
        put(n, b, x, s=0.92, expr="joy", **UP)
    fx(b, "burst", 0.6, x=540, y=G - 700, s=1.8)
    sh(b, B1[12], "r_lar", two(540, G - 60, 0.98), two(540, G - 60, 1.08))
    st.pow(w(12, "kit"), B1[12], "1 KIT PRA CADA!")
    sfx((t, "powerdown", 0.5), (b, "coin", 0.9), (b + 0.1, "applause", 0.5))

    # 13. mystery solved, right? No! I counted again: two black, two white, one grey. Where's the other grey one?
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
    p = prop("arm", c, 540, G, 0.92, fora=32.0)
    for k, i in ((1, 7), (2, 8), (3, 9), (4, 10), (5, 12)):
        p.at(w(13, i), 0, conta=float(k))
        sfx((w(13, i), "ui_pop", 0.7))
    sh(c, e, QUARTO, (540, G - 640, 1.05), (540, G - 710, 1.18))
    st.scene(e)
    prop("peca", e, 540, 890, 1.35, run=B1[13], cor=CINZA, some=1.0)
    st.f.shake(w(13, "outra"), 0.4, 14)
    sh(e, B1[13], "r_amar", CAM, (540, 940, 1.1))
    st.tag(e, B1[13], "CADÊ A OUTRA CINZA?")
    sfx((w(13, "resolvido"), "ding", 0.6), (a, "boom", 0.8), (e, "rise", 0.6), (w(13, "outra"), "boom", 0.7))

    # 14. then the fridge sneezed. I opened it. It was my mum! In the grey one, keeping cool!
    t, a, b, c, e = at(14), at(14, "abri"), at(14, "era"), at(14, "de"), at(14, 12)
    m = w(14, "espirrou")
    st.scene(t)
    prop("gel", t, 300, G, 1.0, run=a).at(m, 0, treme=1.0).at(m + 0.35, 0.1, treme=0.0)
    put("nico", t, 820, expr="shock", flip=-1, over=K.gorro)
    fx(m, "dust", 0.6, x=480, y=G - 540, s=1.6)
    sh(t, a, COZ, two(540, G - 100, 1.0), two(520, G - 100, 1.08))
    st.pow(m, a, "ATCHIM!")
    st.scene(a)
    prop("gel", a, 480, G, 1.0, run=b, ab=1.0)
    put("mae_r", a, 480, y=G - 50, s=0.94, expr="shock", z=-60, armL=8, armR=8)
    put("nico", a, 900, expr="shock", flip=-1, over=K.gorro, **UP)
    sh(a, b, COZ, two(540, G - 100, 1.0), two(520, G - 100, 1.06))
    st.scene(b)
    put("mae_r", b, 540, expr="worried", armL=30, elbL=-60, armR=30, elbR=-60)
    sh(b, c, "r_amar", cl(540, "mae_r", 1.3), cl(540, "mae_r", 1.5))
    st.pow(w(14, "mãe"), c, "MÃE?!")
    st.scene(c)
    put("mae_r", c, 540, expr="joy", **HIPS)
    sh(c, e, "r_menta", two(540, G - 50, 1.25), two(540, G - 50, 1.5))
    st.tag(c, e, "DE REGATA CINZA!")
    st.scene(e)
    prop("gel", e, 560, G, 1.0, run=B1[14], ab=1.0)
    put("mae_r", e, 560, y=G - 50, s=0.94, expr="proud", z=-60, **HIPS)
    sh(e, B1[14], COZ, two(500, G - 100, 1.0), two(540, G - 100, 1.15))
    sfx((m, "puf", 0.9), (a, "door_open", 0.9), (b, "boom", 0.8), (c, "sparkle", 0.7), (e, "laugh_crowd", 0.7))

    # 15. comment: black, white or grey?
    t = at(15)
    st.scene(t)
    for k, (x, y, n) in enumerate(((270, 700, "preta"), (810, 700, "branca"), (540, 1130, "cinza"))):
        q = w(15, n)
        prop("peca%d" % k, t, x, y, 0.62, run=B1[15], cor=float(k)).at(q, 0.15, "back", s=0.72).at(q + 0.35, 0.2, s=0.62)
        sfx((q, "ding", 0.7))
    sh(t, B1[15], "r_verde", CAM, (540, 960, 1.02))
    st.tag(t, B1[15], "QUAL É A SUA?")
    sfx((t, "ui_pop", 0.7))

    # 16. and look at the fridge back at the start: she was there all along! And there was I, shouting...
    t, a, b = at(16), at(16, "ela"), at(16, 13)
    st.scene(t)
    start(t, a)
    prop("luz", t, 185, G - 380, 0.6, a=0.9, z=-260, run=a)
    sh(t, a, COZ, two(520, G - 10, 1.0), two(360, G - 60, 1.28))
    st.tag(t + 0.1, a, "OLHA A GELADEIRA!")
    st.scene(a)
    prop("gel", a, 540, G, 1.0, run=b)
    sh(a, b, COZ, (540, G - 450, 1.0), (640, G - 500, 1.9))
    st.tag(w(16, "tempo"), b, "O TEMPO TODO!")
    st.scene(b)
    start(b, st.end)
    sh(b, st.end, COZ, two(520, G - 10, 1.12), two(520, G - 10, 1.0))
    sfx((t, "whoosh", 0.7), (a, "ding", 0.8), (w(16, "gritando"), "rise", 0.5))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((5,), "dark"), ((8,), "epic"), ((13,), "dark"), ((15,), "light")])
