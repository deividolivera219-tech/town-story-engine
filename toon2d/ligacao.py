"""'A Ligacao': on your twelfth birthday the phone rings, and it is you, from the future. See datas.py for how to run it."""
from . import natal_art as NA
from . import dois_art as DA
from . import bonzinho_art as BZ
from . import sonho_art as SN
from . import cidade_art as A
from .datas import BASE, G, GIVE, HOLD, HUG, LYING, OPEN, PRAY, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)
CALL = dict(hold=A.fone_mao, armR=70, elbR=105)


def build():
    st = Stage("ligacao", dict(
        BASE,
        tel=(A.telefone, dict(ring=0.0, ph=0.0, fora=0.0, mesa=1.0, z=-20)),
        cabra=(A.cabra, dict(ph=0.0, z=20)),
        cabra2=(A.cabra, dict(ph=0.0, z=10)),
        linha=(A.linha, dict(ph=0.0, voz=0.0, z=-60)),
        banco=(DA.banquinho, dict(z=-80)),
        foto=(SN.retrato, dict(z=30)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    CASA, FUT, SQ = "sala_casa", "corredor_casa", "praca"

    def ring(t, d=0.9):
        sfx(*[(t + 0.09 * k, "ding", 0.55) for k in range(int(d / 0.09))])

    def seated(n, t, x, **kw):
        prop("banco", t, x, G, 0.75)
        return put(n, t, x, y=G - 120, squash=0.9, legL=16, legR=16, **kw)

    # 0. hook: when you turn twelve the phone rings, and the caller is you, from the future
    t, a, b = 0.0, at(0, 2), at(0, 10)
    st.scene(t)
    prop("tel", t, 540, G, 1.9, run=a, ring=1.0)
    sh(t, a, CASA, (540, G - 720, 1.0), (540, G - 780, 1.3))
    st.scene(a)
    prop("tel", a, 760, G, 1.25, run=b, ring=1.0)
    put("e6", a, 330, expr="shock", s=1.1, lookx=0.7).at(w(0, "telefone"), 0.2, expr="joy")
    sh(a, b, CASA, two(550, G - 60, 1.12))
    st.scene(b)
    fx(w(0, 14), "rays", B1[0] - w(0, 14), x=540, y=G - 420)
    put("beto", b, 300, expr="shock", **CALL)
    put("beto30", b, 770, expr="smile", flip=-1, **CALL)
    prop("linha", b, 540, G - 720, 0.75, run=B1[0], voz=1.0)
    sh(b, B1[0], "dream", two(540, G - 40, 1.05))
    st.pow(w(0, 14), B1[0], "É VOCÊ!")
    ring(0.05, 1.1)
    ring(a + 0.6, 0.8)
    sfx((w(0, 14), "boom", 0.7))
    st.rule(0.05, b, "FEZ 12 ANOS? O SEU EU DO FUTURO TE LIGA!")

    # 1. the future baker only called to say: don't buy the goat. He bought the goat
    t, a, b = at(1), at(1, 8), at(1, 12)
    st.scene(t)
    put("chef", t, 480, expr="worried", **CALL)
    sh(t, a, "bakery", two(540, G - 10, 1.25))
    st.scene(a)
    put("chef", a, 480, expr="shock", **CALL)
    sh(a, b, "bakery", cl(480, "chef", 1.35, y=G - 60))
    st.bub("NÃO COMPRA|A CABRA!", a + 0.05, b, 640, 420, side=-1)
    st.scene(b)
    prop("cabra", b, 700, G, 1.15, run=B1[1])
    prop("cabra2", b, 180, G - 30, 0.8, run=B1[1])
    put("chef", b, 380, expr="cry", armR=70, elbR=10)
    fx(b + 0.05, "puf", 0.6, x=700, y=G - 250)
    sh(b, B1[1], "bakery", two(530, G - 10, 1.1))
    st.pow(w(1, 13), B1[1], "ELE COMPROU!")
    sfx((t, "ui_pop", 0.5), (a, "beep", 0.4), (b + 0.05, "boing", 0.8), (b + 0.5, "laugh_crowd", 0.6))

    # 2. the mayor heard: stop eating, go for a run. He hung up on himself
    t, a, b = at(2), at(2, 3), at(2, 9)
    st.scene(t)
    put("prefeito", t, 480, expr="proud", **CALL)
    sh(t, a, "prefeitura", two(540, G - 20, 1.2))
    st.scene(a)
    put("prefeito", a, 480, expr="shock", **CALL).at(w(2, "correr"), 0.2, expr="angry")
    sh(a, b, "prefeitura", two(560, G - 90, 1.35))
    st.bub("PARA DE COMER|E VAI CORRER!", a + 0.05, b, 560, 420, side=-1)
    st.scene(b)
    prop("tel", b, 720, G, 1.3)
    put("prefeito", b, 380, expr="angry", armR=95, elbR=10).at(w(2, "desligou"), 0.12, armR=60, elbR=20)
    fx(w(2, "desligou") + 0.1, "burst", 0.5, x=720, y=G - 560, s=0.8)
    st.f.shake(w(2, "desligou") + 0.1, 0.4, 14)
    sh(b, B1[2], "prefeitura", two(545, G - 60, 1.15))
    st.pow(w(2, "cara"), B1[2], "DESLIGOU!")
    sfx((a, "beep", 0.4), (w(2, "desligou") + 0.1, "metal_heavy", 0.7), (w(2, "mesmo"), "laugh_crowd", 0.6))

    # 3. Alfredo, the most stuck-up kid in school, heard: you will be rich. He told the whole town
    t, a, b = at(3), at(3, 10), at(3, 14)
    st.scene(t)
    put("alfredo", t, 540, expr="smug", **HIPS)
    sh(t, a, "escola", cl(540, "alfredo", 1.35))
    st.lab(w(3, "alfredo"), a, "ALFREDO", 540, n="alfredo")
    st.tag(w(3, "metido"), a, "O MAIS METIDO DA ESCOLA")
    st.scene(a)
    put("alfredo", a, 480, expr="joy", **CALL)
    fx(w(3, "rico"), "coins", b - w(3, "rico") + 0.3, x=540, y=G - 700)
    sh(a, b, "escola", two(540, G - 60, 1.3))
    st.bub("VOCÊ VAI|SER RICO!", a + 0.05, b, 640, 420, side=-1)
    st.scene(b)
    for n, x in (("e1", 120), ("e3", 300), ("e5", 800), ("e7", 970)):
        put(n, b, x, expr="shock", lookx=0.7 if x < 540 else -0.7, flip=1 if x < 540 else -1, s=0.9, z=-60)
    put("alfredo", b, 540, expr="joy", z=30, **UP)
    sh(b, B1[3], SQ, two(540, G - 40, 0.98))
    st.pow(w(3, "cidade"), B1[3], "VOU SER RICO!")
    sfx((t, "ui_pop", 0.4), (w(3, "rico"), "coin", 0.8), (b, "applause", 0.5))

    # 4. I'm Beto; the day I turned twelve I sat next to the phone and waited
    t, a, b = at(4), at(4, 4), at(4, 11)
    st.scene(t)
    put("beto", t, 540, expr="smile")
    sh(t, a, CASA, cl(540, "beto", 1.5))
    st.lab(w(4, "beto"), a, "BETO", 540)
    st.scene(a)
    put("beto", a, 540, expr="joy", **UP)
    fx(a + 0.1, "sparkle", 1.2, x=540, y=G - 560, s=2.0)
    sh(a, b, CASA, two(540, G - 40, 1.2))
    st.pow(w(4, "doze"), b, "12 ANOS!")
    st.scene(b)
    prop("tel", b, 720, G, 1.1)
    seated("beto", b, 350, expr="smile", lookx=0.9).at(w(4, "esperei"), 0.3, expr="worried", tilt=6)
    sh(b, B1[4], CASA, two(540, G - 30, 1.15))
    sfx((w(4, "beto"), "ui_pop", 0.4), (w(4, "doze"), "sparkle", 0.6),
        *[(b + 0.45 * k, "tick", 0.8) for k in range(int((B1[4] - b) / 0.45))])

    # 5. it rang. I ran to answer: hello? is it me? But nobody replied
    t, a, b, d = at(5), at(5, 1), at(5, 4), at(5, 7)
    st.scene(t)
    prop("tel", t, 540, G, 1.8, run=a, ring=1.0)
    sh(t, a, CASA, (540, G - 700, 1.2), (540, G - 700, 1.45))
    st.scene(a)
    prop("tel", a, 720, G, 1.1, run=b, ring=1.0)
    put("beto", a, 60, expr="joy", lookx=0.8).walk(a, b - 0.15, 430, "run")
    sh(a, b, CASA, two(520, G - 30, 1.1))
    st.scene(b)
    put("beto", b, 480, expr="joy", **CALL)
    sh(b, d, CASA, two(540, G - 60, 1.4))
    st.bub("ALÔ? SOU EU?", b, d, 520, 400, who="beto")
    st.scene(d)
    put("beto", d, 480, expr="joy", **CALL).at(d + 0.35, 0.3, expr="worried")
    prop("linha", d, 540, G - 760, 0.75, run=B1[5])
    sh(d, B1[5], CASA, two(540, G - 90, 1.25), two(540, G - 60, 1.5))
    ring(t, 0.8)
    sfx((a, "step_wood", 0.6), (a + 0.25, "step_wood", 0.6), (a + 0.5, "step_wood", 0.6), (d + 0.35, "sad", 0.5))

    # 6. only a silence; and someone breathing, very softly
    t, a = at(6), at(6, 4)
    st.scene(t)
    prop("linha", t, 540, G - 480, 1.0, run=a)
    sh(t, a, "stage", (540, G - 480, 1.0), (540, G - 480, 1.15))
    st.tag(w(6, "silêncio"), a, "SILÊNCIO...")
    st.scene(a)
    prop("linha", a, 540, G - 740, 0.75, run=B1[6])
    put("beto", a, 480, expr="teary", **CALL)
    sh(a, B1[6], CASA, cl(500, "beto", 1.6), cl(500, "beto", 2.0))
    st.tag(w(6, "alguém"), B1[6], "QUEM TÁ AÍ?")
    sfx((t, "powerdown", 0.25), (a, "crickets", 0.5))

    # 7. from the kitchen my mum shouted: Beto, dinner! And the call dropped
    t, a, b = at(7), at(7, 7), at(7, 10)
    st.scene(t)
    put("mae_beto", t, 540, expr="smile")
    sh(t, a, "kitchen", two(540, G - 40, 1.25))
    st.scene(a)
    put("mae_beto", a, 540, expr="joy", **OPEN)
    sh(a, b, "kitchen", two(540, G - 60, 1.35))
    st.bub("BETO,|VEM JANTAR!", a, b, 540, 400, who="mae_beto")
    st.scene(b)
    prop("tel", b, 740, G, 1.1, fora=1.0)
    put("beto", b, 420, expr="sad", hold=A.fone_mao, armR=55, elbR=60, looky=0.4)
    sh(b, B1[7], CASA, two(550, G - 50, 1.25))
    st.pow(w(7, "caiu"), B1[7], "CAIU!")
    sfx((w(7, "caiu"), "beep", 0.6), (w(7, "caiu") + 0.45, "beep", 0.5))

    # 8. Alfredo said in front of everybody: if nobody spoke, it's because you have no future
    t, a, b = at(8), at(8, 12), at(8, 16)
    st.scene(t)
    for n, x in (("e1", 110), ("e2", 320), ("e6", 530)):
        put(n, t, x, expr="shock", s=0.85, z=-80, lookx=0.7)
    put("alfredo", t, 380, expr="smug", z=30, **GIVE)
    put("beto", t, 830, expr="sad", flip=-1, z=30)
    sh(t, a, "escola", two(540, z=1.0))
    st.scene(a)
    put("alfredo", a, 540, expr="smug", armR=95, elbR=0)
    sh(a, b, "escola", cl(540, "alfredo", 1.45))
    st.f.actors["alfredo"].talk(a, b)
    st.scene(b)
    put("alfredo", b, 380, expr="joy", armR=95, elbR=0)
    put("beto", b, 820, expr="cry", flip=-1)
    sh(b, B1[8], "escola", two(560, G - 30, 1.2))
    st.bub("VOCÊ NÃO|TEM FUTURO!", b, B1[8], 480, 440, who="alfredo")
    sfx((b, "laugh_crowd", 0.6), (w(8, "futuro"), "boom", 0.5))

    # 9. I believed him, and started living each day as if it were the last
    t, a = at(9), at(9, 3)
    st.scene(t)
    put("beto", t, 540, expr="teary", looky=0.5)
    sh(t, a, "quarto_noite", cl(540, "beto", 1.6), cl(540, "beto", 1.9))
    st.scene(a)
    put("beto", a, 200, expr="effort").walk(a, B1[9], 860, "run")
    fx(a, "speed", B1[9] - a)
    sh(a, B1[9], SQ, two(540, G - 40, 1.05))
    st.tag(w(9, "último"), B1[9], "O ÚLTIMO DIA?")
    sfx((t, "sad", 0.6), (a, "whoosh", 0.6))

    # 10. I said sorry to those I had hurt; and every night I hugged my mum very tight
    t, a, b = at(10), at(10, 7), at(10, 13)
    st.scene(t)
    put("beto", t, 370, expr="moved", hold=BZ.buque, armR=65, elbR=65)
    put("leticia", t, 760, expr="moved", flip=-1)
    sh(t, a, SQ, two(560, G - 20, 1.2))
    st.bub("DESCULPA!", w(10, "desculpa"), a, 420, 420, who="beto")
    st.scene(a)
    prop("cama", a, 740, G, 0.9, z=-150)
    put("mae_beto", a, 640, expr="smile", flip=-1)
    put("beto", a, 130, expr="joy", **OPEN).walk(a, b, 380)
    sh(a, b, "quarto_noite", two(520, G - 20, 1.1))
    st.scene(b)
    prop("luz", b, 540, G - 450, 0.8, run=B1[10])
    put("mae_beto", b, 610, expr="moved", flip=-1, **HUG)
    put("beto", b, 450, expr="moved", z=30, **HUG)
    fx(b + 0.1, "hearts", B1[10] - b, x=540, y=G - 760, s=1.2)
    sh(b, B1[10], "quarto_noite", two(535, G - 20, 1.35))
    st.tag(b, B1[10], "TODA NOITE")
    sfx((w(10, "desculpa"), "ding", 0.5), (b, "sparkle", 0.6))

    # 11. but time went by: I turned twenty, I turned thirty, and I was still here
    t, a, b, d = at(11), at(11, 6), at(11, 10), at(11, 13)
    st.scene(t)
    p = prop("relogio", t, 540, G - 620, 1.6, txt="12", col=0xFFD43B)
    for k in range(8):
        p.at(t + (a - t) * k / 8, 0, txt=str(12 + k))
    sh(t, a, "sky", (540, G - 620, 1.0), (540, G - 620, 1.2))
    for n, n1, x0, x1, txt in (("beto20", "vinte", a, b, "20 ANOS"), ("beto30", "trinta", b, d, "30 ANOS")):
        st.scene(x0)
        put(n, x0, 540, expr="joy", **UP)
        fx(x0, "puf", 0.6, x=540, y=G - 280, s=1.2)
        sh(x0, x1, "bairro", two(540, G - 60, 1.2))
        st.pow(w(11, n1), x1, txt)
        sfx((x0, "puf", 0.6))
    st.scene(d)
    put("beto30", d, 540, expr="shock", armR=60, elbR=-60, armL=60, elbL=-60)
    sh(d, B1[11], "bairro", cl(540, "beto30", 1.4))
    st.pow(w(11, "aqui"), B1[11], "EU TÔ AQUI!")
    sfx(*[(at(11) + (at(11, 6) - at(11)) * k / 8, "tick", 0.7) for k in range(8)])

    # 12. until one day a letter came: today it is your turn to call
    t, a, b = at(12), at(12, 4), at(12, 7)
    st.scene(t)
    put("beto30", t, 230, expr="worried", lookx=0.8)
    prop("porta", t, 640, knock=0.3)
    sh(t, a, FUT, two(480, G - 60, 1.0))
    st.scene(a)
    put("beto30", a, 480, expr="shock", hold=A.carta_mao, armR=65, elbR=65, lookx=0.7)
    sh(a, b, FUT, two(560, G - 70, 1.35))
    st.scene(b)
    put("beto30", b, 330, expr="shock", hold=A.carta_mao, armR=75, elbR=55, lookx=0.7)
    sh(b, B1[12], FUT, (500, G - 350, 1.75), (510, G - 350, 2.0))
    sfx((t, "wood_knock", 0.9), (a, "cloth", 0.6), (b, "ding", 0.7), (w(12, "ligar"), "rise", 0.5))

    # 13. I rehearsed it all: I'd tell that boy not to be afraid, it was all going to be fine
    t, a, b = at(13), at(13, 3), at(13, 12)
    st.scene(t)
    p = put("beto30", t, 300, expr="effort", hold=A.carta_mao, armR=65, elbR=65)
    p.walk(t, a, 640)
    sh(t, a, FUT, two(500, G - 30, 1.1))
    st.scene(a)
    put("beto30", a, 330, expr="smile", armR=75, elbR=20)
    put("beto", a, 770, expr="worried", flip=-1, looky=-0.4)
    prop("luz", a, 770, G - 300, 0.55, a=0.5, run=b)
    sh(a, b, "dream", two(545, G - 30, 1.12))
    st.bub("NÃO TENHA|MEDO!", w(13, "não") - 0.1, b, 450, 400, who="beto30")
    st.scene(b)
    put("beto30", b, 640, expr="joy", flip=-1, **HUG)
    put("beto", b, 440, expr="joy", z=20, **UP)
    fx(b, "sparkle", B1[13] - b, x=540, y=G - 600, s=2.0)
    sh(b, B1[13], "dream", two(540, G - 30, 1.25))
    sfx((a, "sparkle", 0.5), (b, "ding", 0.6))

    # 14. I dialled; it rang once; and a little voice answered: hello? is it me?
    t, a, b, d = at(14), at(14, 2), at(14, 5), at(14, 9)
    st.scene(t)
    prop("tel", t, 730, G, 1.15, fora=1.0)
    put("beto30", t, 400, expr="worried", hold=None, armR=75, elbR=5, looky=0.4)
    sh(t, a, FUT, two(560, G - 90, 1.3))
    st.scene(a)
    prop("tel", a, 540, G, 1.8, run=b, ring=1.0)
    sh(a, b, CASA, (540, G - 700, 1.2), (540, G - 700, 1.4))
    st.scene(b)
    put("beto30", b, 480, expr="shock", **CALL)
    sh(b, d, FUT, cl(500, "beto30", 1.45), cl(500, "beto30", 1.7))
    st.scene(d)
    put("beto", d, 480, expr="joy", **CALL)
    prop("luz", d, 540, G - 450, 0.85, a=0.5, run=B1[14])
    sh(d, B1[14], CASA, two(540, G - 60, 1.4))
    st.bub("ALÔ? SOU EU?", d, B1[14], 520, 450, who="beto")
    st.tag(d, B1[14], "18 ANOS ATRÁS")
    for k in range(3):
        sfx((t + 0.2 * k, "tick", 0.8))
    ring(a, 0.8)
    sfx((d, "sparkle", 0.6))

    # 15. I opened my mouth to speak; and then I heard, far in the background of the call:
    t, a, b = at(15), at(15, 6), at(15, 12)
    st.scene(t)
    put("beto30", t, 480, expr="joy", **CALL)
    sh(t, a, FUT, cl(500, "beto30", 1.6), cl(500, "beto30", 1.85))
    st.scene(a)
    put("beto30", a, 480, expr="shock", **CALL)
    sh(a, b, FUT, cl(500, "beto30", 2.0), cl(500, "beto30", 2.4))
    st.scene(b)
    prop("linha", b, 540, G - 480, 1.0, run=B1[15] + 0.1)
    sh(b, B1[15], "stage", (540, G - 480, 1.0), (540, G - 480, 1.3))
    sfx((t, "pop", 0.4), (a, "thud", 0.8), (b, "rise", 0.6))

    # 16. "Beto, dinner!"
    t = at(16)
    st.scene(t)
    prop("luz", t, 540, G - 500, 1.2, run=B1[16])
    put("mae_beto", t, 540, expr="joy", **OPEN)
    fx(t + 0.1, "sparkle", B1[16] - t, x=540, y=G - 380, s=2.4)
    sh(t, B1[16], "kitchen", two(540, G - 60, 1.3), two(540, G - 60, 1.5))
    st.bub("BETO,|VEM JANTAR!", t, B1[16], 540, 370, s=1.1, who="mae_beto")
    sfx((t, "sparkle", 0.9))

    # 17. it was my mother; it had been five years since she had gone to heaven
    t, a = at(17), at(17, 4)
    st.scene(t)
    put("beto30", t, 480, expr="shock", **CALL).at(w(17, "mãe"), 0.25, expr="teary")
    sh(t, a, FUT, cl(500, "beto30", 1.7), cl(500, "beto30", 2.0))
    st.scene(a)
    prop("tel", a, 850, G, 1.35, fora=1.0)
    prop("luz", a, 330, G - 420, 0.7, run=B1[17])
    prop("foto", a, 330, G - 180, 1.15)
    sh(a, B1[17], FUT, (400, G - 430, 1.25), (340, G - 420, 1.6))
    st.tag(w(17, "cinco"), B1[17], "5 ANOS SEM ELA")
    sfx((t, "thud", 0.7), (a, "sad", 0.8))

    # 18. I couldn't say anything, I just listened; that silence wasn't lack of a future: it was longing
    t, a, b, d = at(18), at(18, 5), at(18, 9), at(18, 16)
    st.scene(t)
    put("beto30", t, 480, expr="cry", **CALL)
    sh(t, a, FUT, cl(500, "beto30", 1.5), cl(500, "beto30", 1.75))
    st.scene(a)
    prop("linha", a, 540, G - 780, 0.75, run=b)
    put("beto30", a, 480, expr="moved", blink=1.0, **CALL)
    sh(a, b, FUT, two(540, G - 90, 1.3))
    st.scene(b)
    prop("linha", b, 540, G - 740, 0.8, run=d)
    put("beto", b, 290, expr="teary", **CALL)
    put("beto30", b, 780, expr="cry", flip=-1, **CALL)
    sh(b, d, "dream", two(540, G - 40, 1.05), two(540, G - 40, 1.15))
    st.scene(d)
    prop("luz", d, 540, G - 480, 1.1, run=B1[18] + 0.3)
    put("mae_beto", d, 700, expr="moved", flip=-1, **HUG)
    put("beto30", d, 380, expr="cry", **HUG)
    put("beto", d, 540, expr="moved", z=60)
    fx(d, "hearts", B1[18] - d + 0.3, x=540, y=G - 800, s=1.3)
    sh(d, B1[18] + 0.3, "dream", two(540, G - 30, 1.2), two(540, G - 30, 1.3))
    st.pow(w(18, "saudade"), B1[18] + 0.3, "ERA SAUDADE.")
    sfx((t, "sad", 0.6), (w(18, "saudade"), "boom", 0.6), (d, "sparkle", 0.8))

    # 19. and you, if you could call your past, what would you say?
    t, a = B1[18] + 0.3, at(19, "comenta")
    st.scene(t)
    prop("tel", t, 700, G, 1.35, run=a, ring=1.0)
    put("beto30", t, 330, expr="smile", **GIVE)
    sh(t, a, FUT, two(540, G - 70, 1.1))
    st.scene(a)
    prop("linha", a, 540, G - 740, 0.9, run=st.end, voz=1.0)
    put("beto", a, 290, expr="joy", **CALL)
    put("beto30", a, 780, expr="joy", flip=-1, **CALL)
    sh(a, st.end, "dream", two(540, G - 60, 1.0))
    ring(t + 0.4, 0.8)
    st.ending("O QUE VOCÊ IA FALAR?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((4,), "soft"), ((6,), "dark"), ((10,), "soft"), ((11,), "light"), ((14,), "dark"),
                ((16,), "soft"), ((19,), "light")])
