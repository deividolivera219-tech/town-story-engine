"""'A Fila': a queue that never ends, to a blue door everybody leaves crying. See datas.py for how to run it."""
from . import praca_art as P
from . import preso_art as PR
from .datas import BASE, G, GIVE, HUG, UP, Stage, run

CHAIR = dict(y=G - 150, squash=0.9, legL=16, legR=16)
ALL = ("e1", "senhora", "e2", "homem", "e3", "professora", "e4", "e5", "menina", "e6", "e7", "e8")


def build():
    st = Stage("fila", dict(
        BASE,
        azul=(P.porta_azul, dict(open=0.0, ph=0.0, z=-120)),
        cad1=(P.cadeira_simples, dict(z=-220)),
        cad2=(P.cadeira_simples, dict(z=-220)),
        banca=(P.banca_pao, dict(z=30)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    RUA, SALA = "bairro", "salinha"

    def queue(t, x0, n, dx=150, first=0, expr="neutral", s=0.85, **kw):
        """n people in line facing right, the front one at x0."""
        for k in range(n):
            put(ALL[(first + k) % len(ALL)], t, x0 - dx * k, expr=expr, s=s, z=-k, **kw)

    # 0. hook: a queue that never ends, and nobody knows what it's for
    t, a = 0.0, at(0, "e")
    st.scene(t)
    prop("azul", t, 1250, G, 1.0)
    queue(t, 1000, 12, 165)
    sh(t, a, RUA, (960, G - 330, 1.0), (-120, G - 330, 1.0))
    st.scene(a)
    queue(a, 850, 5, 170, 3, "worried", armL=60, elbL=-60, armR=60, elbR=60)
    sh(a, B1[0], RUA, two(520, G - 60, 1.05), two(520, G - 60, 1.2))
    st.pow(w(0, "sabe"), B1[0], "PRA QUÊ?!")
    st.rule(0.05, a, "ESSA FILA NUNCA ACABA!")
    sfx((0.05, "boom", 0.6), (0.1, "whoosh", 0.8), (a, "ui_question", 0.6))

    # 1. at the end there's a blue door; everyone who goes in comes out crying, and tells nothing
    t, a, b = at(1), at(1, "todo"), at(1, 12)
    st.scene(t)
    prop("azul", t, 700, G, 1.1)
    queue(t, 330, 3, 170, 0, "worried")
    sh(t, a, RUA, two(540, G - 60, 1.0), two(640, G - 60, 1.25))
    st.pow(w(1, "azul"), a, "PORTA AZUL")
    st.scene(a)
    m = w(1, "sai")
    prop("azul", a, 700, G, 1.1).at(a + 0.1, 0.3, open=1.0)
    put("homem", a, 330, expr="neutral").walk(a, m - 0.1, 660).at(m - 0.05, 0.05, flip=-1, expr="cry").walk(m, b, 330)
    sh(a, b, RUA, two(540, G - 60, 1.15))
    st.pow(w(1, "chorando"), b, "SAI CHORANDO!")
    st.scene(b)
    put("homem", b, 640, expr="cry", flip=-1)
    put("e2", b, 280, expr="worried", **GIVE)
    sh(b, B1[1], RUA, two(500, G - 60, 1.25))
    st.bub("O QUE TEM LÁ?", b, B1[1], 380, 420, who="e2")
    sfx((t, "rise", 0.5), (w(1, "azul"), "ding", 0.6), (a, "door_open", 0.7), (m, "sad", 0.7), (b, "ui_pop", 0.5))

    # 2. the baker has been queueing for three years; he's built a bakery right there
    t, a = at(2), at(2, "ele")
    st.scene(t)
    queue(t, 900, 2, 170, 4)
    put("chef", t, 540, expr="neutral")
    put("e7", t, 330, expr="neutral", s=0.85, z=-3)
    put("e8", t, 160, expr="neutral", s=0.85, z=-4)
    sh(t, a, RUA, two(540, G - 60, 1.1), two(540, G - 60, 1.35))
    st.pow(w(2, "três"), a, "3 ANOS!")
    st.scene(a)
    prop("banca", a, 540, G, 1.0)
    put("chef", a, 540, y=G - 60, expr="joy", **UP)
    put("e7", a, 80, expr="smile", s=0.85, z=60)
    put("e6", a, 1010, expr="smile", flip=-1, s=0.85, z=60)
    sh(a, B1[2], RUA, two(540, G - 130, 0.98), two(540, G - 130, 1.1))
    sfx((w(2, "três"), "ui_pop", 0.6), (a, "pop", 0.8), (a + 0.2, "wood_knock", 0.7), (w(2, "mesmo"), "laugh_crowd", 0.5))

    # 3. the mayor tried to jump the queue; he got booed and went to the back
    t, a, b = at(3), at(3, "levou"), at(3, "e")
    st.scene(t)
    queue(t, 900, 2, 175, 0, "shock", flip=1)
    queue(t, 350, 2, 175, 2, "shock")
    put("prefeito", t, 540, y=G + 60, expr="smirk", z=60).at(w(3, "furar"), 0.3, "out", y=G, x=560)
    sh(t, a, RUA, two(540, G - 60, 1.05), two(540, G - 60, 1.2))
    st.scene(a)
    for n, x in (("e1", 110), ("e3", 290)):
        put(n, a, x, expr="angry", **UP)
    for n, x in (("e2", 800), ("e4", 980)):
        put(n, a, x, expr="angry", flip=-1, **UP)
    put("prefeito", a, 540, expr="shock", z=30)
    st.f.shake(a, 0.5, 12)
    sh(a, b, RUA, two(540, G - 60, 1.05))
    st.pow(a + 0.05, b, "UUUUUH!")
    st.scene(b)
    queue(b, 960, 4, 165, 5, "smile")
    put("prefeito", b, 480, expr="shock", z=20).walk(b, B1[3] - 0.5, 180, "run").at(B1[3] - 0.45, 0.1, expr="frown")
    sh(b, B1[3], RUA, two(500, G - 60, 1.05), two(380, G - 60, 1.2))
    st.tag(w(3, "final"), B1[3], "FINAL DA FILA")
    sfx((w(3, "furar"), "whoosh", 0.7), (a, "laugh_crowd", 0.8), (a, "ui_error", 0.6), (w(3, "final"), "thud", 0.7))

    # 4. I'm Beto; since my dad left I didn't talk to anybody
    t, a, b = at(4), at(4, "desde"), at(4, 11)
    st.scene(t)
    put("beto", t, 540, expr="neutral")
    sh(t, a, RUA, cl(540, "beto", 1.4))
    st.lab(w(4, "beto"), a, "BETO", 540)
    st.scene(a)
    prop("porta", a, 790, G, open=1.0)
    put("vo_jovem", a, 640, expr="sad", lookx=0.8).walk(a + 0.1, b, 860)
    put("beto", a, 260, expr="teary", lookx=0.7, armR=70, elbR=10)
    sh(a, b, "corredor_casa", two(540, G - 50, 1.1))
    st.lab(a + 0.1, w(4, "embora"), "PAI", 640, "vo_jovem")
    st.scene(b)
    for n, x in (("e1", 160), ("e3", 330), ("e5", 960)):
        put(n, b, x, expr="joy", s=0.85, z=-40)
    put("beto", b, 660, y=G + 40, expr="sad", looky=0.7, z=60)
    sh(b, B1[4], "escola", two(560, G - 40, 1.05), two(660, G - 40, 1.5))
    st.tag(w(4, "falava"), B1[4], "SOZINHO")
    sfx((w(4, "beto"), "ui_pop", 0.4), (w(4, "embora"), "door_close", 0.8), (b, "sad", 0.7))

    # 5. so I joined the queue; rain passed, sun passed, a year passed
    t, a, b, c = at(5), at(5, "passou"), at(5, 7), at(5, 9)
    st.scene(t)
    queue(t, 960, 4, 170, 6)
    put("beto", t, -60, expr="neutral", s=0.95).walk(t, a - 0.1, 270)
    sh(t, a, RUA, two(540, G - 60, 1.0), two(460, G - 60, 1.15))
    st.scene(a)
    queue(a, 800, 2, 520, 7, "worried")
    put("beto", a, 540, expr="sad", armL=20, armR=20)
    fx(a, "rain", b - a)
    sh(a, b, "street_dusk", two(540, G - 60, 1.15))
    st.pow(w(5, "chuva"), b, "CHUVA!")
    st.scene(b)
    prop("luz", b, 760, G - 1150, 1.0, run=c)
    queue(b, 800, 2, 520, 7, "dizzy")
    put("beto", b, 540, expr="dizzy")
    sh(b, c, RUA, two(540, G - 60, 1.15))
    st.pow(w(5, "sol"), c, "SOL!")
    st.scene(c)
    queue(c, 850, 2, 570, 7, "sleepy")
    put("beto", c, 540, expr="sleepy")
    sh(c, B1[5], "bairro_noite", two(540, G - 60, 1.15), two(540, G - 60, 1.3))
    st.pow(w(5, "ano"), B1[5], "1 ANO!")
    sfx((t + 0.2, "step_concrete", 0.5), (t + 0.6, "step_concrete", 0.5), (a, "whoosh", 0.7), (b, "whoosh", 0.7), (c, "whoosh", 0.7), (w(5, "ano"), "ding", 0.7))

    # 6. Alfredo, the richest boy at school, paid to go in ahead of me
    t, a = at(6), at(6, "pagou")
    st.scene(t)
    put("alfredo", t, 540, expr="smug", hold=PR.saco, armR=70, elbR=50)
    fx(t, "rays", a - t, x=540, y=G - 420)
    sh(t, a, RUA, cl(540, "alfredo", 1.25), cl(540, "alfredo", 1.45))
    st.lab(w(6, "alfredo"), a, "ALFREDO", 540)
    st.scene(a)
    prop("azul", a, 850, G, 1.05)
    put("beto", a, 210, expr="shock")
    put("alfredo", a, 520, expr="smug", hold=PR.saco, armR=70, elbR=50, z=20)
    sh(a, B1[6], RUA, two(540, G - 60, 1.1))
    st.pow(w(6, "frente"), B1[6], "NA MINHA FRENTE!")
    sfx((t, "ding", 0.5), (a, "coin", 0.9), (w(6, "frente"), "ui_error", 0.6))

    # 7. he came out crying too, and gave me a hug. Alfredo!
    t, a, b = at(7), at(7, "e"), at(7, 9)
    st.scene(t)
    prop("azul", t, 800, G, 1.1, open=1.0)
    put("alfredo", t, 760, expr="cry", flip=-1).walk(t, a, 520)
    put("beto", t, 210, expr="shock")
    sh(t, a, RUA, two(530, G - 60, 1.1))
    st.scene(a)
    put("alfredo", a, 640, expr="cry", flip=-1, **HUG)
    put("beto", a, 440, expr="shock", z=30, armL=20, armR=20)
    fx(a, "hearts", b - a, x=540, y=G - 800, s=1.0)
    sh(a, b, RUA, two(540, G - 60, 1.25))
    st.tag(w(7, "abraço"), b, "UM ABRAÇO?!")
    st.scene(b)
    put("beto", b, 540, expr="shock", armL=40, elbL=-150, armR=40, elbR=150)
    st.f.shake(b, 0.4, 14)
    sh(b, B1[7], RUA, cl(540, "beto", 1.4), cl(540, "beto", 1.8))
    st.pow(b + 0.05, B1[7], "O ALFREDO!")
    sfx((t, "door_open", 0.6), (t + 0.1, "sad", 0.6), (a, "cloth", 0.7), (b, "boom", 0.8))

    # 8. my turn came; my hand was shaking; I opened the door
    t, a, b = at(8), at(8, 4), at(8, "eu")
    st.scene(t)
    prop("azul", t, 760, G, 1.1)
    put("beto", t, 280, expr="nervous")
    sh(t, a, RUA, two(540, G - 60, 1.1))
    st.pow(w(8, "vez"), a, "MINHA VEZ")
    st.scene(a)
    prop("azul", a, 760, G, 1.1)
    p = put("beto", a, 480, expr="nervous", armR=70, elbR=10)
    k = a
    while k < b - 0.1:
        p.at(k, 0.05, armR=76).at(k + 0.06, 0.05, armR=64)
        k += 0.12
    sh(a, b, RUA, two(560, G - 90, 1.35), two(600, G - 110, 1.7))
    st.scene(b)
    prop("azul", b, 760, G, 1.1).at(w(8, "abri"), 0.8, "out", open=1.0)
    prop("luz", b, 760, G - 380, 0.8, a=0.0, run=B1[8]).at(w(8, "abri"), 0.8, a=0.9)
    put("beto", b, 430, expr="shock", armR=70, elbR=10)
    sh(b, B1[8], RUA, two(570, G - 60, 1.15), two(640, G - 90, 1.45))
    sfx((t, "boom", 0.6), (a, "rise", 0.7), (w(8, "abri"), "door_open", 0.9), (w(8, "porta"), "sparkle", 0.6))

    # 9. no treasure, no monster; just two chairs, and a smiling little old lady
    t, a, b, c = at(9), at(9, 3), at(9, 6), at(9, 9)
    st.scene(t)
    put("beto", t, 540, expr="shock", lookx=-0.7)
    sh(t, a, SALA, cl(540, "beto", 1.3))
    st.pow(w(9, "tesouro"), a, "SEM TESOURO")
    st.scene(a)
    put("beto", a, 540, expr="nervous", flip=-1, lookx=0.7)
    sh(a, b, SALA, cl(540, "beto", 1.45))
    st.pow(w(9, "monstro"), b, "SEM MONSTRO")
    st.scene(b)
    prop("cad1", b, 330, G, 1.1)
    prop("cad2", b, 750, G, 1.1)
    sh(b, c, SALA, two(540, G - 60, 1.05), two(540, G - 60, 1.15))
    st.pow(w(9, "duas"), c, "2 CADEIRAS")
    st.scene(c)
    prop("cad2", c, 540, G, 1.0)
    put("vovo_fila", c, 540, expr="smile", **CHAIR)
    sh(c, B1[9], SALA, two(540, G - 80, 1.25), two(540, G - 80, 1.5))
    sfx((w(9, "tesouro"), "ui_error", 0.4), (w(9, "monstro"), "ui_error", 0.4), (b, "wood_knock", 0.6), (c, "ding", 0.7))

    def pair(t, x0=360, x1=720, e0="nervous", e1="smile", **kw):
        prop("cad1", t, x0, G, 1.0)
        prop("cad2", t, x1, G, 1.0)
        put("beto", t, x0, expr=e0, z=20, **{**CHAIR, **kw})
        put("vovo_fila", t, x1, expr=e1, flip=-1, armR=62, elbR=5, **CHAIR)

    # 10. she held my hand and asked: "how are you? Really."
    t, a, b = at(10), at(10, "como"), at(10, "de")
    st.scene(t)
    pair(t, armR=62, elbR=5)
    sh(t, a, SALA, two(540, G - 80, 1.2), two(540, G - 80, 1.35))
    st.scene(a)
    prop("cad2", a, 540, G, 1.0)
    put("vovo_fila", a, 540, expr="moved", flip=-1, **CHAIR)
    sh(a, b, SALA, two(540, G - 70, 1.35))
    st.bub("COMO VOCÊ TÁ?", a, b, 540, 390, who="vovo_fila")
    st.scene(b)
    pair(b, e0="teary", e1="moved", armR=62, elbR=5)
    sh(b, B1[10], SALA, two(520, G - 80, 1.3), two(420, G - 100, 1.7))
    st.tag(b + 0.1, B1[10], "DE VERDADE.")
    sfx((t, "cloth", 0.6), (a, "sparkle", 0.6), (b, "boom", 0.4))

    # 11. nobody had ever asked me that; I cried out everything I'd been holding in
    t, a = at(11), at(11, "eu")
    st.scene(t)
    prop("cad1", t, 540, G, 1.0)
    put("beto", t, 540, expr="teary", **CHAIR)
    sh(t, a, SALA, cl(540, "beto", 1.35, y=G - 130), cl(540, "beto", 1.75, y=G - 130))
    st.pow(w(11, "nunca"), a, "NINGUÉM. NUNCA.")
    st.scene(a)
    prop("luz", a, 540, G - 440, 0.95, run=B1[11])
    put("vovo_fila", a, 640, expr="moved", flip=-1, **HUG)
    put("beto", a, 440, expr="cry", z=30, **HUG)
    fx(a + 0.3, "hearts", B1[11] - a - 0.3, x=540, y=G - 800, s=1.1)
    sh(a, B1[11], SALA, two(540, G - 50, 1.2), two(540, G - 50, 1.4))
    sfx((t, "sad", 0.7), (a, "cloth", 0.6), (a + 0.3, "sad", 0.6))

    # 12. when I came out the queue was even longer; and I understood what it's for
    t, a = at(12), at(12, "e")
    st.scene(t)
    prop("azul", t, 960, G, 1.0, open=1.0)
    put("beto", t, 700, expr="shock", flip=-1, z=40)
    queue(t, 500, 9, 130, 0, "worried")
    sh(t, a, RUA, (700, G - 330, 1.0), (-120, G - 330, 1.0))
    st.pow(w(12, "maior"), a, "MAIOR AINDA!")
    st.scene(a)
    prop("luz", a, 540, G - 420, 0.8, run=B1[12])
    put("beto", a, 540, expr="teary").at(w(12, "entendi"), 0.4, expr="smile")
    sh(a, B1[12], RUA, cl(540, "beto", 1.35), cl(540, "beto", 1.6))
    st.pow(w(12, "entendi"), B1[12], "EU ENTENDI!")
    sfx((t, "door_open", 0.6), (t + 0.3, "whoosh", 0.7), (w(12, "entendi"), "ding", 0.8), (w(12, "serve"), "sparkle", 0.7))

    # 13. so I took a chair, sat outside, and asked the next one: "how are you?"
    t, a, b = at(13), at(13, "sentei"), at(13, "como")
    st.scene(t)
    prop("azul", t, 860, G, 1.0, open=1.0)
    prop("cad1", t, 720, G - 60, 0.95).at(t + 0.1, a - t - 0.2, x=410)
    put("beto", t, 610, expr="joy", flip=-1, armR=80, elbR=10).walk(t + 0.1, a - 0.1, 300)
    sh(t, a, RUA, two(540, G - 60, 1.05))
    st.scene(a)
    prop("azul", a, 880, G, 1.0, open=1.0)
    prop("cad1", a, 600, G, 1.0)
    put("beto", a, 600, expr="smile", flip=-1, **CHAIR)
    put("menina", a, 120, expr="worried", s=0.95).walk(a, b - 0.3, 260)
    sh(a, b, RUA, two(530, G - 60, 1.05), two(500, G - 60, 1.15))
    st.scene(b)
    prop("cad1", b, 700, G, 1.0)
    put("beto", b, 700, expr="moved", flip=-1, armR=62, elbR=5, **CHAIR)
    put("menina", b, 360, expr="teary", armR=50, elbR=10)
    prop("luz", b, 530, G - 420, 0.9, run=B1[13])
    fx(b + 0.3, "hearts", B1[13] - b - 0.3, x=250, y=G - 640, s=0.8)
    sh(b, B1[13], RUA, two(530, G - 60, 1.25), two(530, G - 60, 1.4))
    st.bub("COMO VOCÊ TÁ?", b, B1[13], 610, 420, who="beto")
    sfx((t, "ui_scratch", 0.6), (a, "wood_knock", 0.7), (b, "sparkle", 0.8))

    # 14. and you, how are you? Really. Comment!
    t, a = at(14), at(14, "comenta")
    st.scene(t)
    put("beto", t, 540, expr="smile", **GIVE)
    sh(t, a, RUA, cl(540, "beto", 1.25), cl(540, "beto", 1.6))
    st.bub("COMO VOCÊ TÁ?|DE VERDADE.", w(14, "como"), a, 540, 380, who="beto")
    st.scene(a)
    for n, x, s in (("alfredo", 160, 0.95), ("vovo_fila", 350, 1.0), ("beto", 550, 1.0), ("menina", 740, 0.95), ("chef", 920, 1.0)):
        put(n, a, x, expr="joy", s=s, **UP)
    sh(a, st.end, RUA, two(540, G - 60, 1.0))
    sfx((t, "ui_question", 0.4), (a, "applause", 0.5))
    st.ending("COMO VOCÊ TÁ?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((4,), "soft"), ((8,), "dark"), ((9,), "soft"), ((12,), "epic"), ((14,), "light")])
