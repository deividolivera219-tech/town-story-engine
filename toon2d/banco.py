"""'O Velho do Banco': it is forbidden to talk to the old man in the square. See datas.py for how to run it."""
from . import amor_art as AM
from . import cidade_art as A
from . import invisivel_art as IN
from . import praca_art as P
from . import seis_art as SX
from .datas import BASE, G, GIVE, OPEN, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
SEATED = dict(y=G - 130, squash=0.9, legL=16, legR=16)


def bola_mao(c, x, y):
    IN.bola(c, x, y - 45, 0.0, 0.8)


def build():
    st = Stage("banco", dict(
        BASE,
        banco=(P.banco_praca, dict(z=-200)),
        placa=(A.placa_regra, dict(l1="PROIBIDO", l2="FALAR COM ELE", z=-40)),
        bola=(IN.bola, dict(rot=0.0, z=40)),
        pipa=(SX.pipa, dict(ph=0.0, hx=-3000.0, hy=0.0, z=-60)),
        bolo1=(A.prato, dict(kind=3.0, z=40)),
        bolo2=(A.prato, dict(kind=3.0, z=41)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    SQ = "praca"

    def old(t, x=540, expr="sad", **kw):
        """The old man on his yellow bench."""
        prop("banco", t, x, G, 1.0)
        return put("velho", t, x, expr=expr, **{**SEATED, **kw})

    # 0. hook: an old man sits in the square, and it's forbidden to talk to him
    t, a = 0.0, at(0, "e")
    st.scene(t)
    old(t)
    sh(t, a, SQ, two(540, G - 60, 1.0), two(540, G - 60, 1.35))
    st.scene(a)
    old(a, 330)
    prop("placa", a, 780, G, 1.0)
    for n, x in (("e2", 60), ("e6", 1010)):
        put(n, a, x, y=G + 60, expr="worried", s=0.75, z=60, lookx=0.6 if x < 500 else -0.6)
    st.f.shake(w(0, "proibido"), 0.4, 16)
    sh(a, B1[0], SQ, two(540, G - 60, 1.0), two(540, G - 60, 1.1))
    st.pow(w(0, "proibido"), B1[0], "PROIBIDO!")
    st.rule(0.05, a, "É PROIBIDO FALAR COM ESSE VELHO!")
    sfx((0.05, "boom", 0.7), (0.4, "bird", 0.5), (w(0, "proibido"), "ui_error", 0.7), (w(0, "proibido"), "thud", 0.7))

    # 1. it's on the sign, signed by the mayor: whoever talks pays a fine
    t, a = at(1), at(1, "quem")
    st.scene(t)
    prop("placa", t, 340, G, 1.0)
    put("prefeito", t, 780, expr="proud", flip=-1, **HIPS)
    sh(t, a, SQ, two(540, G - 60, 1.05), two(540, G - 60, 1.2))
    st.tag(w(1, "assinado"), a, "ASSINADO: O PREFEITO")
    st.scene(a)
    put("policial", a, 290, expr="angry", hold=P.multa_mao, armR=75, elbR=50)
    put("e4", a, 800, expr="shock", flip=-1)
    sh(a, B1[1], SQ, two(500, G - 60, 1.2))
    st.pow(w(1, "multa"), B1[1], "MULTA!")
    sfx((t, "wood_knock", 0.7), (w(1, "multa"), "ui_error", 0.7), (w(1, "multa"), "thud", 0.6))

    # 2. the baker only said "good morning"; he lost his wages and two cakes
    t, a = at(2), at(2, "perdeu")
    st.scene(t)
    old(t, 740, lookx=-0.7)
    put("chef", t, 260, expr="joy", armR=120, elbR=30)
    sh(t, a, SQ, two(520, G - 60, 1.1))
    st.bub("BOM DIA!", w(2, "bom"), a, 330, 420, who="chef")
    st.scene(a)
    put("policial", a, 230, expr="smug", hold=P.multa_mao, armR=75, elbR=50)
    put("chef", a, 830, expr="cry", flip=-1, armL=60, armR=60)
    k = w(2, "dois")
    for i, x in enumerate((430, 640)):
        prop("bolo1" if i == 0 else "bolo2", k + 0.12 * i, x, G + 40, 0.9, run=B1[2])
    sh(a, B1[2], SQ, two(530, G - 50, 1.1), two(530, G - 50, 1.2))
    st.pow(w(2, "salário"), B1[2], "-1 SALÁRIO -2 BOLOS")
    sfx((w(2, "bom"), "ui_pop", 0.6), (w(2, "salário"), "coin", 0.8), (k, "pop", 0.7), (k + 0.3, "laugh_crowd", 0.5))

    # 3. I'm Beto; one day my ball stopped right at his feet
    t, a, b = at(3), at(3, "um"), at(3, "parou")
    st.scene(t)
    put("beto", t, 540, expr="smile")
    prop("bola", t, 740, G - 60, 1.0)
    sh(t, a, "bairro", cl(540, "beto", 1.4))
    st.lab(w(3, "beto"), a, "BETO", 540)
    st.scene(a)
    put("beto", a, 300, expr="joy", legR=60)
    prop("bola", a, 460, G - 60, 1.0).at(a + 0.25, b - a - 0.25, "lin", x=1350, rot=900)
    sh(a, b, SQ, two(540, G - 30, 1.1))
    st.scene(b)
    old(b, 700, "neutral", looky=0.7, lookx=-0.3)
    prop("bola", b, 60, G - 60, 1.0).at(b, 0.6, "out", x=590, rot=720)
    sh(b, B1[3], SQ, two(620, G - 50, 1.15), two(640, G - 20, 1.45))
    st.pow(w(3, "pé"), B1[3], "XIII...")
    sfx((w(3, "beto"), "ui_pop", 0.4), (a + 0.2, "boing", 0.7), (b, "boing", 0.4), (b + 0.6, "thud", 0.5), (w(3, "pé"), "rise", 0.5))

    # 4. he gave me the ball back, smiled, and I said "thank you"
    t, a, b = at(4), at(4, "sorriu"), at(4, "obrigado")
    st.scene(t)
    old(t, 720, "neutral", flip=-1, hold=bola_mao, armR=75, elbR=15)
    put("beto", t, 260, expr="nervous", armR=60, elbR=20)
    sh(t, a, SQ, two(520, G - 60, 1.15))
    st.scene(a)
    old(a, 540, "smile")
    sh(a, b, SQ, cl(540, "velho", 1.4, y=G - 130), cl(540, "velho", 1.7, y=G - 130))
    st.scene(b)
    put("beto", b, 540, expr="smile", hold=bola_mao, armR=60, elbR=70)
    sh(b, B1[4], SQ, cl(540, "beto", 1.35), cl(540, "beto", 1.55))
    st.bub("OBRIGADO.", b, B1[4], 540, 380, who="beto")
    sfx((t, "cloth", 0.5), (a, "ding", 0.6), (b, "ui_pop", 0.7), (b + 0.5, "boom", 0.4))

    # 5. the old man began to cry: "nobody has spoken to me in twenty years"
    t, a = at(5), at(5, "faz")
    st.scene(t)
    old(t, 540, "moved").at(w(5, "chorar"), 0.3, expr="cry")
    sh(t, a, SQ, cl(540, "velho", 1.45, y=G - 130), cl(540, "velho", 1.7, y=G - 130))
    st.scene(a)
    old(a, 700, "cry", lookx=-0.6)
    put("beto", a, 280, expr="shock").at(w(5, "ninguém"), 0.3, expr="teary")
    sh(a, B1[5], SQ, two(520, G - 60, 1.15), two(560, G - 60, 1.3))
    st.bub("FAZ 20 ANOS QUE|NINGUÉM FALA COMIGO.", a, B1[5], 570, 420, who="velho")
    sfx((t, "sad", 0.7), (a, "bird", 0.3), (w(5, "ninguém"), "sad", 0.6))

    # 6. I came back every day, in secret; he taught me to whistle, fly a kite, and not fear the dark
    t, a, b, c = at(6), at(6, "ele"), at(6, "fazer") - 0.1, at(6, "não")
    st.scene(t)
    old(t, 740, "smile", lookx=-0.6)
    put("beto", t, -60, expr="smirk", s=0.95).walk(t, a - 0.2, 380)
    sh(t, a, SQ, two(540, G - 60, 1.1))
    st.tag(w(6, "escondido"), a, "ESCONDIDO")
    st.scene(a)
    prop("banco", a, 540, G, 1.15)
    put("velho", a, 660, expr="smile", flip=-1, **SEATED)
    put("beto", a, 400, expr="effort", **{**SEATED, "y": G - 140})
    sh(a, b, SQ, two(530, G - 100, 1.35))
    st.pow(w(6, "assobiar"), b, "FIU FIU!")
    st.scene(b)
    prop("pipa", b, 700, G - 900, 1.2, hx=405.0, hy=G - 470.0)
    put("beto", b, 300, expr="joy", armR=125, elbR=20, looky=-0.7)
    put("velho", b, 760, expr="joy", looky=-0.7, flip=-1, armR=120, elbR=20)
    sh(b, c, SQ, two(540, G - 200, 1.0))
    st.tag(w(6, "pipa"), c, "PIPA")
    st.scene(c)
    prop("banco", c, 540, G, 1.15)
    put("velho", c, 660, expr="smile", flip=-1, looky=-0.6, **SEATED)
    put("beto", c, 400, expr="joy", looky=-0.7, **{**SEATED, "y": G - 140})
    prop("luz", c, 540, G - 420, 0.8, run=B1[6])
    sh(c, B1[6], "praca_noite", two(540, G - 120, 1.15), two(540, G - 120, 1.3))
    st.pow(w(6, "escuro"), B1[6], "SEM MEDO!")
    sfx((t + 0.3, "step_concrete", 0.5), (t + 0.8, "step_concrete", 0.5), (w(6, "assobiar"), "fiiiu", 0.7), (b, "whoosh", 0.6),
        (c, "crickets", 0.6), (w(6, "escuro"), "sparkle", 0.6))

    # 7. but Alfredo, the snootiest boy at school, saw it all, and told the mayor
    t, a, b = at(7), at(7, "viu"), at(7, "e")
    st.scene(t)
    put("alfredo", t, 540, expr="smug", **HIPS)
    fx(t, "rays", a - t, x=540, y=G - 420)
    sh(t, a, "escola", cl(540, "alfredo", 1.25), cl(540, "alfredo", 1.45))
    st.lab(w(7, "alfredo"), a, "ALFREDO", 540)
    st.scene(a)
    prop("banco", a, 680, G, 1.1)
    put("velho", a, 780, expr="smile", flip=-1, **SEATED)
    put("beto", a, 570, expr="joy", **{**SEATED, "y": G - 140})
    put("alfredo", a, 170, y=G + 70, expr="shock", z=80, armR=110, elbR=30)
    sh(a, b, SQ, two(500, G - 50, 1.05))
    st.pow(w(7, "tudo"), b, "VIU TUDO!")
    st.scene(b)
    put("alfredo", b, 310, expr="smug", **GIVE)
    put("prefeito", b, 760, expr="shock", flip=-1).at(w(7, "prefeito"), 0.3, expr="angry")
    sh(b, B1[7], "prefeitura", two(540, G - 60, 1.15))
    st.bub("ELE FALOU|COM O VELHO!", b, B1[7], 440, 420, who="alfredo")
    sfx((t, "ding", 0.5), (a, "camera", 0.7), (w(7, "prefeito"), "boom", 0.6))

    # 8. the mayor came shouting: "that old man is nobody! Arrest the boy!"
    t, a, b = at(8), at(8, "esse"), at(8, "prende")
    st.scene(t)
    put("prefeito", t, 1150, expr="angry", flip=-1, **UP).walk(t, a - 0.1, 540, "run")
    fx(t, "speed", a - t)
    sh(t, a, SQ, two(540, G - 50, 1.1))
    st.scene(a)
    old(a, 760, "sad", looky=0.6)
    put("prefeito", a, 300, expr="angry", armR=90, elbR=0)
    st.f.shake(w(8, "ninguém"), 0.5, 16)
    sh(a, b, SQ, two(540, G - 60, 1.1), two(500, G - 60, 1.25))
    st.bub("ESSE VELHO|NÃO É NINGUÉM!", a, b, 400, 400, who="prefeito")
    st.scene(b)
    put("policial", b, 280, expr="angry", armR=90, elbR=0)
    put("beto", b, 560, expr="shock", z=30, armL=30, elbL=-100, armR=30, elbR=100)
    put("prefeito", b, 850, expr="angry", flip=-1, armR=100, elbR=0)
    sh(b, B1[8], SQ, two(550, G - 50, 1.15), two(550, G - 50, 1.25))
    st.pow(b + 0.1, B1[8], "PRENDE ELE!")
    sfx((t, "step_concrete", 0.8), (t + 0.3, "step_concrete", 0.8), (w(8, "ninguém"), "boom", 0.7), (b, "metal", 0.8))

    # 9. the old man got up from the bench for the first time; the whole square stopped
    t, a = at(9), at(9, "a")
    st.scene(t)
    old(t, 540, "neutral").at(w(9, "levantou"), 0.7, y=G, legL=0, legR=0, squash=1.0, expr="neutral")
    sh(t, a, SQ, two(540, G - 60, 1.15), two(540, G - 80, 1.45))
    st.pow(w(9, "primeira"), a, "PELA 1ª VEZ")
    st.scene(a)
    prop("banco", a, 540, G, 0.9)
    put("velho", a, 540, expr="neutral", s=0.95)
    for n, x in (("chef", 130), ("e3", 300), ("senhora", 800), ("e5", 960)):
        put(n, a, x, y=G + 80, expr="shock", s=0.8, z=70, lookx=0.7 if x < 540 else -0.7)
    sh(a, B1[9], SQ, two(540, G - 60, 1.0), two(540, G - 60, 1.1))
    sfx((w(9, "levantou"), "rise", 0.8), (w(9, "primeira"), "boom", 0.7), (w(9, "parou"), "powerdown", 0.5))

    # 10. he straightened the mayor's tie and said softly: "let the boy go, son"
    t, a = at(10), at(10, "deixa")
    st.scene(t)
    put("velho", t, 370, expr="teary", armR=58, elbR=5, z=20)
    put("prefeito", t, 690, expr="angry", flip=-1).at(w(10, "gravata"), 0.4, expr="shock")
    sh(t, a, SQ, two(530, G - 80, 1.25), two(530, G - 120, 1.6))
    st.scene(a)
    put("velho", a, 370, expr="moved", armR=58, elbR=5, z=20)
    put("prefeito", a, 690, expr="shock", flip=-1)
    sh(a, B1[10], SQ, two(530, G - 80, 1.3), two(530, G - 80, 1.4))
    st.bub("DEIXA O MENINO IR,|FILHO.", a, B1[10], 500, 380, who="velho")
    sfx((w(10, "gravata"), "cloth", 0.8), (a, "sad", 0.6))

    # 11. son. The old man was the mayor's father
    t, a = at(11), at(11, "o")
    st.scene(t)
    put("beto", t, 540, expr="shock")
    sh(t, a, SQ, cl(540, "beto", 1.5), cl(540, "beto", 1.9))
    st.pow(t + 0.05, a, "FILHO?!")
    st.scene(a)
    prop("luz", a, 540, G - 420, 0.9, run=B1[11])
    put("velho", a, 360, expr="teary")
    put("prefeito", a, 730, expr="teary", flip=-1)
    sh(a, B1[11], SQ, two(545, G - 60, 1.1), two(545, G - 60, 1.3))
    st.lab(w(11, "pai"), B1[11], "PAI", 360, "velho")
    st.lab(w(11, "prefeito"), B1[11], "FILHO", 730, "prefeito")
    st.f.shake(t, 0.4, 14)
    sfx((t, "boom", 0.9), (w(11, "pai"), "ui_pop", 0.7), (w(11, "prefeito"), "ui_pop", 0.7))

    # 12. he swept streets all his life to pay for his son's school; and the son was ashamed of him
    t, a, b = at(12), at(12, "pra"), at(12, "e")
    st.scene(t)
    p = put("velho", t, 420, expr="effort", hold=AM.vassoura, armR=60, elbR=30)
    for i in range(6):
        p.at(t + 0.3 * i, 0.3, lean=8 if i % 2 else -8)
    sh(t, a, "bairro", two(540, G - 50, 1.15))
    st.tag(w(12, "vida"), a, "A VIDA INTEIRA")
    st.scene(a)
    put("velho", a, 340, expr="smile", armR=70, elbR=10)
    put("prefeito_menino", a, 730, expr="joy", s=0.9, **UP)
    sh(a, b, "escola", two(540, G - 50, 1.15))
    st.lab(w(12, "filho"), b, "O FILHO", 730, "prefeito_menino")
    st.scene(b)
    put("velho", b, 300, expr="teary", hold=AM.vassoura, armR=60, elbR=30)
    put("prefeito", b, 780, expr="frown", lookx=0.9, **HIPS)
    sh(b, B1[12], "bairro", two(540, G - 60, 1.1), two(480, G - 60, 1.25))
    st.pow(w(12, "vergonha"), B1[12], "VERGONHA...")
    sfx(*((t + 0.35 * i, "ui_scratch", 0.6) for i in range(5)), (a, "coin", 0.6), (b, "sad", 0.8))

    # 13. that day the whole town queued to say "good morning"; the last in line was the mayor
    t, a, b = at(13), at(13, "bom"), at(13, 12)
    st.scene(t)
    prop("banco", t, 160, G, 0.8)
    put("velho", t, 160, expr="moved", **{**SEATED, "y": G - 104, "s": 0.85})
    for n, x in (("chef", 400), ("e2", 550), ("senhora", 700), ("e6", 850), ("menina", 990)):
        put(n, t, x, expr="smile", flip=-1, s=0.82)
    sh(t, a, SQ, two(480, G - 60, 1.0), two(600, G - 60, 1.1))
    st.pow(w(13, "fila"), a, "A CIDADE INTEIRA!")
    st.scene(a)
    old(a, 720, "cry", flip=-1)
    put("chef", a, 270, expr="joy", armR=120, elbR=30)
    fx(a, "hearts", b - a, x=560, y=G - 760, s=1.0)
    sh(a, b, SQ, two(520, G - 60, 1.15))
    st.bub("BOM DIA!", a, b, 330, 420, who="chef")
    st.scene(b)
    for n, x in (("e5", 100), ("e3", 260), ("e1", 420)):
        put(n, b, x, expr="smile", flip=-1, s=0.85)
    put("prefeito", b, 760, expr="cry", flip=-1, looky=0.5, armL=20, armR=20)
    sh(b, B1[13], SQ, two(500, G - 50, 1.05), two(700, G - 60, 1.45))
    st.tag(w(13, "último"), B1[13], "O ÚLTIMO DA FILA")
    sfx((t, "applause", 0.5), (a, "ui_pop", 0.6), (w(13, 18), "boom", 0.5), (w(13, "prefeito"), "sad", 0.6))

    # 14. and you, would you forgive that son?
    t, a = at(14), at(14, "comenta")
    st.scene(t)
    put("beto", t, 540, expr="smile", **OPEN)
    sh(t, a, SQ, cl(540, "beto", 1.2), cl(540, "beto", 1.4))
    st.scene(a)
    prop("banco", a, 540, G, 1.15)
    put("velho", a, 410, expr="smile", **SEATED)
    put("prefeito", a, 670, expr="cry", flip=-1, **SEATED)
    prop("luz", a, 540, G - 420, 0.9, run=st.end)
    sh(a, st.end, SQ, two(540, G - 60, 1.1))
    sfx((t, "ui_question", 0.5), (a, "bird", 0.5))
    st.ending("PERDOAVA?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((4,), "soft"), ((8,), "dark"), ((10,), "soft"), ((11,), "epic"), ((14,), "light")])
