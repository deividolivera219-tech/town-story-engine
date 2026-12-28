"""'Um Minuto' (Ano Novo): at midnight the dead come back for one minute. See datas.py for how to run it."""
from . import natal_art as NA
from . import dois_art as DA
from . import datas_art as D
from . import sistema_art  # noqa: F401  (the hospital scene)
from .datas import BASE, G, GIVE, HOLD, HUG, LYING, OPEN, PRAY, UP, Stage, run

GHOST = float(0xA5D8FF)


def build():
    st = Stage("minuto", dict(
        BASE,
        g0=(NA.brilho, dict(col=GHOST, a=0.8, ph=0.0, z=-95)),
        g1=(NA.brilho, dict(col=GHOST, a=0.8, ph=0.0, z=-95)),
        g2=(NA.brilho, dict(col=GHOST, a=0.8, ph=0.0, z=-95)),
        barco=(D.barco, dict(ph=0.0, z=-100)),
        ondas=(D.ondas, dict(ph=0.0, z=-40)),
        banco=(DA.banquinho, dict(z=-80)),
        mesa=(D.prato_mesa, dict(cheio=1.0, z=200)),
        r0=(D.cartaz_retrato, dict(kind=1.0, rot=-5.0, z=-300)),
        r1=(D.cartaz_retrato, dict(kind=1.0, rot=4.0, z=-300)),
        r2=(D.cartaz_retrato, dict(kind=1.0, rot=-3.0, z=-300)),
        r3=(D.cartaz_retrato, dict(kind=1.0, rot=6.0, z=-300)),
        r4=(D.cartaz_retrato, dict(kind=1.0, rot=-7.0, z=-300)),
        r5=(D.cartaz_retrato, dict(kind=1.0, rot=3.0, z=-300)),
        des=(D.cartaz_retrato, dict(kind=0.0, rot=0.0, z=60)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    SQ, NIGHT = "praca_noite", "bairro_noite"

    def fire(t, t1, n=5.0, y=G - 1250):
        prop("fogos", t, 540, y, run=t1, n=n)

    def ghost(k, n, t, t1, x, **kw):
        """Someone back from the dead: standing in a pale blue light."""
        prop("g%d" % k, t, x, G - 300, 0.62, run=t1)
        return put(n, t, x, **kw)

    def pairs(t):
        """Everyone in the square hugging someone who came back."""
        for n, x in (("e1", 120), ("senhora", 250), ("e3", 800), ("irmao", 940)):
            put(n, t, x, expr="joy", flip=1 if n in ("e1", "e3") else -1, s=0.92, z=-60, **HUG)
        for k, x in enumerate((250, 940)):
            prop("g%d" % k, t, x, G - 300, 0.55, z=-120)

    # 0. hook: here, at the turn of the year, whoever has died comes back for one minute
    t, a, b = 0.0, at(0, "quem"), at(0, "só")
    st.scene(t)
    prop("relogio", t, 540, G - 830, 1.5).at(w(0, "novo"), 0, txt="00:00", col=0xFFD43B)
    fire(t, a, 7.0, G - 1200)
    for n, x in (("e1", 200), ("e5", 540), ("e7", 870)):
        put(n, t, x, expr="joy", flip=-1 if x > 540 else 1, **UP)
    sh(t, a, SQ, two(540, G - 190, 0.95), two(540, G - 190, 1.05))
    st.scene(a)
    fx(a, "rays", b - a, x=540, y=G - 400, s=1.0)
    for k, (n, x) in enumerate((("senhora", 230), ("vo_jovem", 540), ("diretora", 860))):
        ghost(k, n, a, b, x, expr="joy", flip=-1 if x > 540 else 1, **OPEN).at(a + 0.1 + 0.15 * k, 0.4, "back", s=1.0)
        fx(a + 0.05 + 0.15 * k, "puf", 0.6, x=x, y=G - 250, s=1.0)
        fx(a + 0.1, "sparkle", 1.2, x=x, y=G - 500, s=1.2)
    sh(a, b, SQ, two(z=1.02))
    st.pow(w(0, "volta"), b, "ELES VOLTAM!")
    st.scene(b)
    p = prop("relogio", b, 540, G - 620, 1.9, txt="00:00:59"[3:], col=0xFFD43B)
    p.at(b + 0.45, 0, txt="00:58")
    p.at(b + 0.9, 0, txt="00:57")
    sh(b, B1[0], SQ, (540, G - 620, 1.0), (540, G - 620, 1.2))
    st.rule(0.05, B1[0], "NA VIRADA DO ANO, QUEM JÁ MORREU VOLTA POR 1 MINUTO!")
    sfx((0.05, "boom", 0.6), (a, "sparkle", 0.9), (b, "tick", 1.0), (b + 0.45, "tick", 1.0), (b + 0.9, "tick", 1.0))

    # 1. the baker dances with his grandma, the teacher hugs her brother; when the minute ends they turn into light
    t, a, b, d = at(1), at(1, 7), at(1, "e"), at(1, "eles")
    st.scene(t)
    fire(t, a, 3.0)
    p = put("chef", t, 370, expr="joy", **HUG)
    q = ghost(0, "senhora", t, a, 680, expr="joy", flip=-1, **HUG)
    for k in range(5):
        for z, r in ((p, 1), (q, -1)):
            z.at(t + 0.42 * k, 0.2, jump=50 if k % 2 else 0, lean=9 * r if k % 2 else -9 * r)
    sh(t, a, SQ, two(530, z=1.2))
    st.tag(w(1, "avó"), a, "A AVÓ DELE")
    st.scene(a)
    put("professora", a, 420, expr="moved", z=10, **HUG).at(a + 0.2, 0.35, x=470)
    ghost(1, "irmao", a, b, 660, expr="moved", flip=-1, **HUG).at(a + 0.2, 0.35, x=610)
    fx(a + 0.5, "hearts", b - a - 0.5, x=540, y=G - 700)
    sh(a, b, SQ, two(540, z=1.3))
    st.scene(b)
    p = prop("relogio", b, 540, G - 620, 1.7, txt="00:02", col=0xFF3B3B)
    p.at(b + 0.6, 0, txt="00:01")
    p.at(d - 0.15, 0, txt="00:00")
    sh(b, d, SQ, (540, G - 620, 1.1), (540, G - 620, 1.3))
    st.scene(d)
    put("professora", d, 330, expr="cry", armR=100, elbR=10)
    ghost(1, "irmao", d, B1[1], 700, expr="smile", flip=-1, armR=140, elbR=10)
    k = w(1, "viram")
    st.f.actors["irmao"].at(k + 0.25, 0, x=-3000)
    st.f.props["g1"].at(k, 0.3, a=1.0, s=1.1).at(k + 0.6, 0.6, a=0.0)
    fx(k + 0.1, "sparkle", 1.1, x=700, y=G - 420, s=2.4)
    fx(k + 0.2, "burst", 0.6, x=700, y=G - 380, s=1.0)
    sh(d, B1[1], SQ, two(530, z=1.12))
    st.pow(k, B1[1], "VIRAM LUZ")
    sfx((t, "applause", 0.4), (b, "tick", 1.0), (b + 0.6, "tick", 1.0), (k + 0.15, "sparkle", 1.0))

    # 2. even the mayor's mother-in-law comes back, every year, only to complain about his clothes
    t, a = at(2), at(2, "só")
    st.scene(t)
    put("prefeito", t, 330, expr="worried")
    ghost(0, "diretora", t, a, 740, expr="angry", flip=-1, armL=40, elbL=-110, armR=40, elbR=-110)
    fx(t + 0.1, "puf", 0.6, x=740, y=G - 250)
    sh(t, a, SQ, two(535, z=1.12))
    st.tag(w(2, "sogra"), a, "A SOGRA DO PREFEITO")
    st.scene(a)
    ghost(0, "diretora", a, B1[2], 720, expr="angry", flip=-1, armR=95, elbR=0)
    put("prefeito", a, 300, expr="cry", s=0.95, lookx=0.8)
    sh(a, B1[2], SQ, two(530, G - 30, 1.2))
    st.bub("QUE ROUPA|É ESSA?!", a + 0.1, B1[2], 640, 440, side=-1, who="diretora")
    sfx((t + 0.1, "puf", 0.6), (a + 0.1, "laugh_crowd", 0.7))

    # 3. I'm Beto; my father went out fishing when I was seven, and the boat came back empty
    t, a, b, d = at(3), at(3, 4), at(3, "quando"), at(3, "e")
    st.scene(t)
    put("beto", t, 540, expr="sad")
    sh(t, a, SQ, cl(540, "beto", 1.5))
    st.lab(w(3, "beto"), a, "BETO", 540)
    st.scene(a)
    prop("barco", a, 560, G - 270, 0.95, run=b).at(a, b - a, "lin", x=640)
    prop("ondas", a, 540, G - 250, run=b)
    put("pai_pesca", a, 560, y=G - 330, z=-300, expr="joy", s=0.8, armL=150, elbL=10, hold=D.rede_mao).at(a, b - a, "lin", x=640)
    sh(a, b, "porto", two(560, G - 190, 1.05))
    st.scene(b)
    put("pai_pesca", b, 660, expr="moved", flip=-1, **HUG)
    put("beto_crianca", b, 400, expr="moved", **HUG)
    fx(b + 0.1, "hearts", d - b, x=530, y=G - 650, s=0.8)
    sh(b, d, "porto", two(530, z=1.2))
    st.tag(b, d, "EU TINHA SETE ANOS")
    st.scene(d)
    prop("barco", d, 760, G - 270, 0.95, run=B1[3]).at(d, B1[3] - d, "lin", x=560)
    prop("ondas", d, 540, G - 250, run=B1[3])
    put("beto_crianca", d, 210, expr="shock", lookx=0.8, z=50)
    fx(d, "rain", B1[3] - d)
    sh(d, B1[3], "porto", two(520, G - 90, 1.0), two(520, G - 90, 1.12))
    st.pow(w(3, "vazio"), B1[3], "VAZIO.")
    sfx((w(3, "beto"), "ui_pop", 0.4), (a, "bird", 0.4), (d, "sad", 0.7))

    # 4. everyone said he had died; my mother even sold her wedding ring so we could eat
    t, a, b = at(4), at(4, "e"), at(4, "pra")
    st.scene(t)
    put("beto_crianca", t, 540, expr="cry", z=100)
    put("homem", t, 190, expr="sad", lookx=0.7, z=-50)
    put("senhora", t, 870, expr="sad", flip=-1, z=-50)
    sh(t, a, "bairro", two(535, z=1.1))
    st.scene(a)
    put("mae_beto", a, 540, expr="teary", hold=D.alianca_mao, armR=55, elbR=100)
    sh(a, b, "barraco_dia", cl(540, "mae_beto", 1.3, y=G + 60))
    st.tag(w(4, "aliança"), b, "VENDEU A ALIANÇA")
    st.scene(b)
    prop("mesa", b, 590)
    put("beto_crianca", b, 180, z=300, expr="sad", looky=0.6)
    put("mae_beto", b, 880, expr="teary", flip=-1, looky=0.6)
    sh(b, B1[4], "barraco_dia", two(540, G - 10, 1.15))
    sfx((a, "sad", 0.6), (w(4, "aliança"), "coin", 0.5))

    # 5. that New Year I put on my best clothes and waited for him in the square. Midnight. He didn't come
    t, a, b, d = at(5), at(5, "e"), at(5, "deu"), at(5, 16)
    st.scene(t)
    put("beto_festa", t, 540, expr="joy", **UP).at(w(5, "melhor"), 0.3, armL=40, elbL=-110, armR=40, elbR=-110, expr="proud")
    fx(w(5, "melhor"), "sparkle", 1.0, x=540, y=G - 450, s=1.4)
    sh(t, a, "barraco_dia", two(540, G - 10, 1.2))
    st.tag(w(5, "melhor"), a, "A MINHA MELHOR ROUPA")
    st.scene(a)
    prop("relogio", a, 800, G - 780, 0.9, txt="23:58")
    put("beto_festa", a, 440, expr="love", lookx=0.5, looky=-0.5)
    sh(a, b, SQ, two(560, G - 90, 1.05))
    st.scene(b)
    prop("relogio", b, 540, G - 700, 1.6, txt="00:00", col=0xFFD43B)
    fire(b, d, 7.0)
    sh(b, d, SQ, (540, G - 760, 1.0), (540, G - 740, 1.1))
    st.scene(d)
    pairs(d)
    put("beto_festa", d, 540, expr="cry", z=100)
    sh(d, B1[5], SQ, two(540, z=1.02), two(540, z=1.3))
    st.pow(w(5, "veio"), B1[5], "ELE NÃO VEIO.")
    sfx((b, "boom", 0.7), (d, "sad", 0.8))

    # 6. the next year I took him a drawing; again he didn't come
    t, a = at(6), at(6, 9)
    st.scene(t)
    put("beto_festa", t, 540, expr="smile", hold=D.desenho_mao, armR=65, elbR=65)
    sh(t, a, SQ, two(570, G - 40, 1.4))
    st.tag(w(6, "outro"), a, "SEGUNDO ANO")
    st.scene(a)
    prop("des", a, 760, G - 330, 0.7).at(a + 0.1, 0.9, "ease", y=G + 40, rot=75.0)
    put("beto_festa", a, 480, expr="cry")
    pairs(a)
    st.f.actors["e3"].at(a, 0, x=-3000)
    st.f.actors["irmao"].at(a, 0, x=-3000)
    sh(a, B1[6], SQ, two(530, z=1.12))
    sfx((t, "pop", 0.5), (a + 0.8, "cloth", 0.6), (a, "sad", 0.7))

    # 7. and Alfredo said in front of everybody: "not even dead does your father want to see you"
    t, a, b = at(7), at(7, "falou"), at(7, "nem")
    st.scene(t)
    put("alfredo", t, 540, expr="smug", armL=40, elbL=-110, armR=40, elbR=-110)
    sh(t, a, "escola", cl(540, "alfredo", 1.35))
    st.lab(w(7, "alfredo"), a, "ALFREDO", 540, n="alfredo")
    st.tag(w(7, "metido"), a, "O MAIS METIDO DA ESCOLA")
    st.scene(a)
    for n, x in (("e1", 110), ("e2", 320), ("e6", 530)):
        put(n, a, x, expr="shock", s=0.85, z=-80, lookx=0.7)
    put("alfredo", a, 380, expr="smug", z=30, **GIVE)
    put("beto", a, 830, expr="sad", flip=-1, z=30)
    sh(a, b, "escola", two(540, z=1.0))
    st.scene(b)
    put("alfredo", b, 400, expr="joy", armR=95, elbR=0)
    put("beto", b, 820, expr="cry", flip=-1)
    sh(b, B1[7], "escola", two(560, G - 20, 1.2))
    st.bub("NEM MORTO O SEU PAI|QUER TE VER!", b, B1[7], 520, 440, who="alfredo")
    sfx((b, "laugh_crowd", 0.6), (B1[7] - 0.5, "boom", 0.4))

    # 8. I cried all night; I thought my father had forgotten me
    t, a = at(8), at(8, 5)
    st.scene(t)
    prop("cama", t, 540)
    put("beto", t, 760, y=G - 100, z=300, expr="cry", **LYING)
    sh(t, a, "barraco", two(520, G + 40, 1.15))
    st.scene(a)
    put("beto", a, 540, expr="teary", looky=0.5)
    sh(a, B1[8], "barraco", cl(540, "beto", 1.5), cl(540, "beto", 1.8))
    st.tag(w(8, "esquecido"), B1[8], "ELE ME ESQUECEU?")
    sfx((t, "crickets", 0.5), (a, "sad", 0.6))

    # 9. the third year I didn't even want to go; my mother held my hand: "just one more time"
    t, a, b = at(9), at(9, "mas"), at(9, "só")
    st.scene(t)
    put("beto", t, 540, expr="angry", armL=30, elbL=115, armR=30, elbR=115)
    sh(t, a, "barraco", two(540, z=1.35))
    st.tag(w(9, "terceiro"), a, "TERCEIRO ANO")
    st.scene(a)
    put("mae_beto", a, 700, expr="smile", flip=-1, armR=45, elbR=0)
    put("beto", a, 400, expr="sad", armR=40, elbR=0, lookx=0.6)
    sh(a, b, "barraco", two(550, z=1.2))
    st.scene(b)
    put("mae_beto", b, 680, expr="moved", flip=-1, armR=45, elbR=0)
    put("beto", b, 400, expr="teary", armR=40, elbR=0, lookx=0.6)
    sh(b, B1[9], "barraco", two(550, G - 20, 1.35))
    st.bub("SÓ MAIS|UMA VEZ.", b, B1[9], 560, 440, side=-1, who="mae_beto")
    sfx((b, "ding", 0.4))

    # 10. three, two, one. Midnight. The square filled with hugs; and beside me, nobody
    t, a, b = at(10), at(10, "a"), at(10, "e")
    st.scene(t)
    p = prop("relogio", t, 540, G - 1130, 1.2, txt="23:59", col=0xFF3B3B)
    p.at(w(10, "meia-noite"), 0, txt="00:00", col=0xFFD43B)
    put("beto", t, 420, expr="worried", looky=-0.8)
    put("mae_beto", t, 680, expr="worried", flip=-1, looky=-0.8)
    sh(t, a, SQ, two(540, G - 160, 1.0))
    ks = [w(10, k) for k in range(4)]
    for k, n in enumerate(("3", "2", "1")):
        st.pow(ks[k], ks[k + 1], n)
        sfx((ks[k], "tick", 1.0))
    st.scene(a)
    fire(a, b, 7.0)
    pairs(a)
    put("chef", a, 440, expr="joy", **HUG)
    ghost(2, "diretora", a, b, 640, expr="joy", flip=-1, **HUG)
    sh(a, b, SQ, two(540, z=0.98))
    st.scene(b)
    prop("luz", b, 760, G - 250, 0.5, col=float(0x868E96), a=0.35)
    put("beto", b, 400, expr="cry", lookx=0.9)
    sh(b, B1[10], SQ, two(560, z=1.15), two(560, z=1.3))
    st.pow(w(10, "ninguém"), B1[10], "NINGUÉM.")
    sfx((ks[3], "boom", 0.8), (a, "applause", 0.5), (w(10, "ninguém"), "sad", 0.8))

    # 11. that was when Bruna, Alfredo's sister, stopped in front of me and spoke very softly
    t, a = at(11), at(11, "parou")
    st.scene(t)
    put("bruna", t, 540, expr="shock").at(t + 0.6, 0.3, expr="worried")
    sh(t, a, SQ, cl(540, "bruna", 1.5))
    st.lab(w(11, "bruna"), a, "BRUNA", 540, n="bruna")
    st.tag(w(11, "irmã"), a, "A IRMÃ DO ALFREDO")
    st.scene(a)
    put("beto", a, 330, expr="cry")
    put("bruna", a, 960, expr="worried", flip=-1).walk(a, a + 0.8, 660)
    sh(a, B1[11], SQ, two(500, z=1.15), two(500, z=1.35))
    sfx((a, "step_concrete", 0.6), (a + 0.4, "step_concrete", 0.6), (w(11, "baixinho"), "rise", 0.5))

    # 12. "Beto, only the dead come back. If he never came, it's because he's alive."
    t, a, b = at(12), at(12, "se"), at(12, "é")
    st.scene(t)
    put("bruna", t, 540, expr="worried")
    sh(t, a, SQ, cl(540, "bruna", 1.45, y=G - 40))
    st.bub("SÓ VOLTA QUEM|MORREU...", w(12, "só") - 0.1, a, 540, 440, who="bruna")
    st.scene(a)
    put("beto", a, 540, expr="teary").at(w(12, "nunca"), 0.2, expr="shock")
    sh(a, b, SQ, cl(540, "beto", 1.6), cl(540, "beto", 2.1))
    st.scene(b)
    put("bruna", b, 540, expr="shock", **OPEN)
    fx(w(12, "vivo") - 0.05, "rays", B1[12] - w(12, "vivo") + 0.05, x=540, y=G - 400)
    st.f.shake(w(12, "vivo"), 0.5, 18)
    sh(b, B1[12], SQ, cl(540, "bruna", 1.35, y=G - 40), cl(540, "bruna", 1.7, y=G - 40))
    st.f.actors["bruna"].talk(b, B1[12] - 0.2)
    st.pow(w(12, "vivo") - 0.05, B1[12], "ELE TÁ VIVO!")
    sfx((a, "rise", 0.6), (w(12, "vivo") - 0.05, "boom", 0.9))

    # 13. my heart stopped; my mother fell to her knees in the middle of the square
    t, a = at(13), at(13, "a")
    st.scene(t)
    put("beto", t, 540, expr="shock", z=0)
    fx(t, "speed", a - t)
    sh(t, a, SQ, cl(540, "beto", 1.7), cl(540, "beto", 2.3))
    st.scene(a)
    k = w(13, "joelhos")
    put("mae_beto", a, 540, expr="shock", z=50, **PRAY).at(k - 0.35, 0.3, legL=70, legR=70, y=G + 75, expr="cry")
    put("beto", a, 230, expr="shock", z=-20)
    put("bruna", a, 860, expr="teary", flip=-1, z=-20)
    fx(k - 0.05, "dust", 0.6, x=540, y=G + 20)
    sh(a, B1[13], SQ, two(540, G + 30, 1.12))
    sfx((t, "thud", 0.9), (t + 0.7, "thud", 0.7), (k, "bodyfall", 0.6))

    # 14. we searched every port, every hospital; three months without stopping
    t, a, b = at(14), at(14, 6), at(14, "três")
    st.scene(t)
    put("beto", t, 380, expr="effort", hold=D.procura_mao, armR=65, elbR=65)
    put("mae_beto", t, 780, expr="worried", flip=-1)
    sh(t, a, "porto", two(560, G - 20, 1.15))
    st.tag(w(14, "porto"), a, "EM CADA PORTO")
    st.scene(a)
    put("beto", a, 340, expr="worried", hold=D.procura_mao, armR=65, elbR=65)
    put("professora", a, 760, expr="sad", flip=-1).at(a + 0.4, 0.2, tilt=9).at(a + 0.7, 0.2, tilt=-9).at(a + 1.0, 0.2, tilt=0)
    sh(a, b, "hospital", two(550, G - 20, 1.15))
    st.tag(a, b, "EM CADA HOSPITAL")
    st.scene(b)
    put("mae_beto", b, 100, expr="effort").walk(b, B1[14], 640)
    put("beto", b, -120, expr="effort", hold=D.procura_mao, armR=65, elbR=65).walk(b, B1[14], 400)
    put("bruna", b, -330, expr="effort").walk(b, B1[14], 170)
    fx(b, "rain", B1[14] - b)
    sh(b, B1[14], "bairro_noite", two(500, z=0.98))
    st.pow(b, B1[14], "3 MESES!")
    sfx((t, "whoosh", 0.6), (a, "whoosh", 0.6), (b, "step_concrete", 0.6), (b + 0.5, "step_concrete", 0.6), (b + 1.0, "step_concrete", 0.6))

    def drawings(t):
        for k, (x, y) in enumerate(((150, 1010), (400, 1090), (640, 1130), (150, 590), (400, 660), (920, 560))):
            prop("r%d" % k, t, x, G - y, 0.75)

    # 15. in a town far away there was a man with no memory, who drew the same boy every day
    t, a, b = at(15), at(15, "tinha"), at(15, "que")
    st.scene(t)
    put("mae_beto", t, 700, expr="worried", flip=1)
    put("beto", t, 400, expr="worried", lookx=0.7)
    sh(t, a, "porto", two(550, z=1.1))
    st.tag(w(15, "bem"), a, "UMA CIDADE BEM LONGE")
    st.scene(a)
    put("pai_sumido", a, 540, back=1, expr="sad")
    sh(a, b, "abrigo", two(540, G - 60, 1.15))
    st.tag(w(15, "sem"), b, "UM HOMEM SEM MEMÓRIA")
    st.scene(b)
    drawings(b)
    p = put("pai_sumido", b, 560, expr="sad", hold=D.retrato_mao, armR=65, elbR=65, lookx=0.7)
    for k in range(int((B1[15] - b) / 0.2)):
        p.at(b + 0.2 * k, 0.1, armL=60 if k % 2 else 45, elbL=85 if k % 2 else 70)
    sh(b, B1[15], "abrigo", two(530, G - 220, 0.95), two(530, G - 220, 1.02))
    st.pow(w(15, "mesmo"), B1[15], "O MESMO MENINO?!")
    sfx((a, "rise", 0.5), (w(15, "mesmo"), "ding", 0.8))

    # 16. I went in slowly; he looked at the drawing, looked at me, and said: "Beto?"
    t, a, b, d = at(16), at(16, "ele"), at(16, 7), at(16, "e")
    k = w(16, "beto")
    st.scene(t)
    prop("porta", t, 540, s=1.1, open=1.0)
    put("beto", t, 540, expr="worried", s=0.96).at(t, a - t, "lin", s=1.04, y=G + 30)
    sh(t, a, "abrigo", two(540, G - 40, 1.1))
    st.scene(a)
    put("pai_sumido", a, 480, expr="sad", hold=D.retrato_mao, armR=65, elbR=65, lookx=0.9)
    sh(a, b, "abrigo", two(530, G - 170, 1.55))
    st.scene(b)
    put("beto", b, 540, expr="teary")
    sh(b, d, "abrigo", cl(540, "beto", 1.7), cl(540, "beto", 1.95))
    st.scene(d)
    put("pai_sumido", d, 540, expr="shock").at(k, 0.2, expr="teary")
    sh(d, k + 0.45, "abrigo", cl(540, "pai_sumido", 1.5, y=G - 50), cl(540, "pai_sumido", 1.9, y=G - 50))
    st.bub("BETO?", k - 0.05, k + 0.45, 540, 400, s=1.4, who="pai_sumido")
    st.scene(k + 0.45)
    prop("luz", k + 0.45, 540, G - 480, 0.9, run=B1[16])
    put("pai_sumido", k + 0.45, 640, expr="cry", flip=-1, **HUG).at(k + 0.45, 0.25, x=610)
    put("beto", k + 0.45, 400, expr="cry", z=20, **HUG).at(k + 0.45, 0.25, x=460)
    fx(k + 0.55, "hearts", B1[16] - k - 0.4, x=540, y=G - 760, s=1.2)
    sh(k + 0.45, B1[16] + 0.35, "abrigo", two(540, G - 10, 1.3))
    sfx((t, "door_open", 0.6), (a, "tick", 0.8), (a + 0.7, "tick", 0.8), (b, "tick", 0.8), (k, "sparkle", 0.8), (k + 0.45, "boom", 0.4))

    # 17. this New Year my father was in the square; not for one minute: for ever
    t, a, b = B1[16] + 0.35, at(17, "e"), at(17, 11)
    st.scene(t)
    fire(t, a, 7.0)
    put("pai_pesca", t, 540, expr="joy", **UP)
    put("beto", t, 270, expr="joy", **UP)
    put("mae_beto", t, 830, expr="joy", flip=-1, **UP)
    sh(t, a, SQ, two(545, G - 90, 1.0))
    st.scene(a)
    p = prop("relogio", a, 540, G - 700, 1.7, txt="00:59", col=0xFFD43B)
    p.at(w(17, "um"), 0, txt="01:00")
    p.at(w(17, "minuto") + 0.2, 0, txt="01:01")
    fire(a, b, 3.0)
    sh(a, b, SQ, (540, G - 680, 1.05), (540, G - 680, 1.2))
    st.scene(b)
    fire(b, B1[17], 6.0)
    prop("luz", b, 540, G - 450, 0.9, run=B1[17])
    put("pai_pesca", b, 700, expr="moved", flip=-1, z=-10, **HUG)
    put("mae_beto", b, 360, expr="moved", z=-10, **HUG)
    put("beto", b, 535, expr="joy", z=60, **UP)
    fx(b, "hearts", B1[17] - b, x=540, y=G - 800, s=1.3)
    sh(b, B1[17], SQ, two(535, z=1.2))
    st.pow(w(17, "sempre"), B1[17], "FOI PRA SEMPRE!")
    sfx((t, "boom", 0.6), (a, "tick", 0.9), (w(17, "um"), "tick", 0.9), (b, "sparkle", 0.8), (b + 0.2, "applause", 0.6))

    # 18. Alfredo said sorry, crying; he said it was the smoke from the fireworks
    t, a = at(18), at(18, "ele")
    st.scene(t)
    put("alfredo", t, 380, expr="cry", **PRAY)
    put("beto", t, 760, expr="smile", flip=-1)
    sh(t, a, SQ, two(550, z=1.15))
    st.lab(t + 0.1, a, "ALFREDO", 380, n="alfredo")
    st.scene(a)
    put("alfredo", a, 540, expr="cry", armR=140, elbR=130)
    fx(a, "smoke", B1[18] - a, x=850, y=G - 200)
    sh(a, B1[18], SQ, two(540, G - 60, 1.3))
    st.bub("É A FUMAÇA|DOS FOGOS!", w(18, "era"), B1[18], 540, 400, who="alfredo")
    sfx((t, "sad", 0.4), (w(18, "era"), "laugh_crowd", 0.6))

    # 19. and you, who would you want to see for one minute?
    t, a = at(19), at(19, "comenta")
    st.scene(t)
    prop("relogio", t, 540, G - 860, 1.2, txt="00:00", col=0xFFD43B)
    prop("g0", t, 790, G - 300, 0.7, run=a)
    put("beto", t, 330, expr="smile", **GIVE)
    fx(t + 0.3, "sparkle", 1.6, x=790, y=G - 350, s=2.0)
    sh(t, a, SQ, two(550, G - 150, 1.0))
    st.scene(a)
    fire(a, st.end, 8.0)
    for n, x in (("mae_beto", 210), ("beto", 420), ("pai_pesca", 640), ("bruna", 870)):
        put(n, a, x, expr="joy", flip=-1 if x > 540 else 1, **UP)
    sh(a, st.end, SQ, two(540, G - 150, 0.95))
    sfx((t + 0.3, "sparkle", 0.6), (a, "boom", 0.6), (a + 0.3, "applause", 0.5))
    st.ending("QUEM VOCÊ QUERIA VER?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((3,), "soft"), ((10,), "dark"), ((13,), "epic"), ((15,), "soft"), ((17,), "light")])
