"""'O Onibus Preto': on the last day of school the worst student is taken away in a black bus. See datas.py."""
from . import natal_art as NA
from . import cidade_art as A
from .porta import lapis
from .datas import BASE, G, GIVE, HOLD, HUG, LYING, OPEN, PRAY, UP, Stage, run

HIPS = dict(armL=40, elbL=-110, armR=40, elbR=-110)


def build():
    st = Stage("onibus", dict(
        BASE,
        bus=(A.onibus, dict(open=0.0, ph=0.0, eyes=1.0, z=-40)),
        robo=(A.robo, dict(ph=0.0, wave=1.0, z=-10)),
        fog=(A.foguete, dict(ph=0.0, fogo=0.0, z=-60)),
        carro=(A.carro_voador, dict(ph=0.0, z=60)),
        letras=(A.letras, dict(ph=0.0, z=80)),
        vent=(A.ventilador, dict(ph=0.0, on=0.0, z=10)),
        radio=(A.radio, dict(ph=0.0, z=10)),
        bike=(NA.bicicleta, dict(z=10)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    RUA, OFI = "bairro", "oficina"

    def bus(t, t1, x, x1=None, y=G, s=1.0, **kw):
        p = prop("bus", t, x, y, s, **kw)
        if x1 is not None:
            p.at(t, t1 - t, "out", x=x1)
        return p

    # 0. hook: on the last day of school the worst student is taken away in a black bus, and never comes back
    t, a, b = 0.0, at(0, 6), at(0, 16)
    st.scene(t)
    bus(t, a, 1500, 560, s=0.92)
    st.f.shake(0.1, 0.8, 12)
    sh(t, a, "street_dusk", two(540, G - 100, 1.0), two(540, G - 100, 1.06))
    st.scene(a)
    bus(a, b, 660, s=1.0, open=1.0)
    put("e2", a, 60, expr="cry", z=20, lookx=0.7).walk(a + 0.2, b - 0.4, 250)
    st.f.actors["e2"].at(b - 0.4, 0.3, x=340, s=0.7)
    sh(a, b, "street_dusk", two(540, G - 100, 1.0), two(520, G - 90, 1.15))
    st.scene(b)
    bus(b, B1[0], 420, -700, s=1.1)
    for n, x in (("e1", 260), ("e3", 500), ("e5", 740), ("e7", 960)):
        put(n, b, x, y=G + 90, expr="shock", s=0.85, z=40, lookx=-0.8)
    sh(b, B1[0], "street_dusk", two(560, G - 40, 1.0))
    st.pow(w(0, "nunca"), B1[0], "NUNCA MAIS VOLTA!")
    st.rule(0.05, b, "O PIOR ALUNO É LEVADO PELO ÔNIBUS PRETO!")
    sfx((0.05, "bus_pass", 0.9), (0.1, "boom", 0.6), (a, "door_open", 0.7), (b, "bus_pass", 0.7), (w(0, "nunca"), "thud", 0.7))

    # 1. nobody knows where they go: the bus has no plate, no name, and nobody has ever seen the driver
    t, a, b = at(1), at(1, 6), at(1, 14)
    st.scene(t)
    for n, x in (("e7", 170), ("e4", 420), ("e6", 670), ("e8", 910)):
        put(n, t, x, expr="worried", armR=60, elbR=-60, armL=60, elbL=-60, s=0.95)
    sh(t, a, "escola", two(540, z=1.0))
    st.pow(w(1, "onde"), a, "PRA ONDE?")
    st.scene(a)
    bus(a, b, 550, s=0.94)
    sh(a, b, "street_dusk", two(540, G - 130, 1.0), two(420, G - 130, 1.2))
    st.tag(w(1, "placa"), b, "SEM PLACA, SEM NOME")
    st.scene(b)
    put("motorista", b, 540, expr="neutral", over=A.quepe)
    sh(b, B1[1], "onibus_preto", cl(540, "motorista", 1.2), cl(540, "motorista", 1.5))
    st.pow(w(1, "motorista"), B1[1], "QUEM É ELE?")
    sfx((t, "ui_question", 0.5), (w(1, "placa"), "thud", 0.6), (w(1, "nome"), "thud", 0.6), (b, "rise", 0.5))

    # 2. so everybody studies, even asleep; the baker's son memorised the cereal box
    t, a, b = at(2), at(2, 5), at(2, 7)
    st.scene(t)
    for n, x in (("e1", 200), ("e3", 540), ("e5", 880)):
        put(n, t, x, expr="effort", hold=lapis, armR=60, elbR=70)
    sh(t, a, "sala_prova", two(540, z=1.02))
    st.tag(w(2, "estuda"), a, "TODO MUNDO ESTUDA")
    st.scene(a)
    prop("cama", a, 540, G, 1.05, z=-150)
    put("e6", a, 740, y=G - 100, expr="effort", z=300, blink=1.0, **LYING)
    prop("letras", a, 560, G - 640, 1.4, run=b)
    sh(a, b, "quarto_noite", two(540, G - 60, 1.12))
    st.pow(a, b, "ATÉ DORMINDO!")
    st.scene(b)
    put("e4", b, 430, expr="joy", hold=A.caixa_cereal_mao, armR=70, elbR=60)
    put("chef", b, 830, expr="proud", flip=-1, z=-20)
    sh(b, B1[2], "bakery", two(560, G - 30, 1.2))
    st.tag(w(2, "caixa"), B1[2], "DECOROU O CEREAL")
    sfx((t, "ui_scratch", 0.5), (a, "crickets", 0.4), (w(2, "cereal"), "ding", 0.5), (w(2, "cereal") + 0.3, "laugh_crowd", 0.5))

    # 3. I'm Beto; and I was always the last in the class
    t, a = at(3), at(3, 4)
    st.scene(t)
    put("beto", t, 540, expr="sad")
    sh(t, a, "escola", cl(540, "beto", 1.5))
    st.lab(w(3, "beto"), a, "BETO", 540)
    st.scene(a)
    for n, x in (("alfredo", 150), ("e1", 350), ("e3", 540), ("e5", 720)):
        put(n, a, x, expr="smug", s=0.9)
    put("beto", a, 930, expr="sad", flip=-1, y=G + 60, z=30, looky=0.6)
    sh(a, B1[3], "corredor", two(540, G - 30, 1.0), two(640, G - 30, 1.2))
    st.pow(w(3, "último"), B1[3], "O ÚLTIMO")
    sfx((w(3, "beto"), "ui_pop", 0.4), (w(3, "último"), "sad", 0.7))

    # 4. it wasn't laziness: I studied all night long; but the letters danced in front of me
    t, a, b = at(4), at(4, 3), at(4, 8)
    st.scene(t)
    put("beto", t, 540, expr="teary")
    sh(t, a, "quarto_noite", cl(540, "beto", 1.6))
    st.scene(a)
    prop("relogio", a, 760, G - 900, 0.8, txt="22:00")
    st.f.props["relogio"].at((a + b) / 2, 0, txt="04:00", col=0xFF3B3B)
    put("beto", a, 480, expr="effort", hold=lapis, armR=60, elbR=70)
    sh(a, b, "quarto_noite", two(540, G - 110, 1.15))
    st.scene(b)
    prop("letras", b, 540, G - 480, 2.0, run=B1[4])
    put("beto", b, 540, expr="dizzy")
    sh(b, B1[4], "sala_prova", two(540, G - 60, 1.3), two(540, G - 60, 1.45))
    st.pow(w(4, "dançavam"), B1[4], "AS LETRAS DANÇAM!")
    sfx((a, "tick", 0.8), ((a + b) / 2, "beep", 0.6), (b, "boing", 0.6), (b + 0.6, "boing", 0.5), (b + 1.2, "boing", 0.5))

    # 5. the only thing I could do was fix things: radio, fan, the neighbour's bicycle
    t, a, b, d = at(5), at(5, 9), at(5, 10), at(5, 11)
    FIX = dict(hold=A.chave_mao, armR=70, elbR=40)
    st.scene(t)
    put("beto", t, 540, expr="joy", **FIX)
    fx(w(5, "consertar"), "sparkle", 1.0, x=640, y=G - 500, s=1.6)
    sh(t, a, "quarto", two(560, G - 60, 1.3), two(560, G - 60, 1.45))
    st.pow(w(5, "consertar"), a, "CONSERTAR!")
    for name, x0, x1, y, s, txt in (("radio", a, b, G - 60, 1.7, "RÁDIO"), ("vent", b, d, G, 1.5, "VENTILADOR")):
        st.scene(x0)
        p = prop(name, x0, 740, y, s, run=x1)
        if name == "vent":
            p.at(x0 + 0.15, 0, on=1.0)
        put("beto", x0, 320, expr="joy", **FIX)
        fx(x0, "sparkle", x1 - x0, x=740, y=G - 420, s=1.4)
        sh(x0, x1, "quarto", two(540, G - 40, 1.2))
        st.tag(x0, x1, txt)
        sfx((x0, "metal", 0.6), (x0 + 0.2, "ding", 0.6))
    st.scene(d)
    prop("bike", d, 560, G, 1.0)
    put("beto", d, 210, expr="joy", **FIX)
    put("senhora", d, 900, expr="joy", flip=-1, **UP)
    sh(d, B1[5], RUA, two(545, G - 20, 1.08))
    st.tag(d, B1[5], "A BICICLETA DA VIZINHA")
    sfx((d, "metal", 0.6), (d + 0.3, "ding", 0.6), (d + 0.5, "applause", 0.4))

    # 6. but the teacher always said: Beto, that won't be in the test
    t, a = at(6), at(6, 6)
    st.scene(t)
    put("professora", t, 540, expr="angry", **HIPS)
    sh(t, a, "sala_prova", cl(540, "professora", 1.3))
    st.f.actors["professora"].talk(t + 0.8, a)
    st.scene(a)
    prop("radio", a, 540, G - 20, 1.0, run=B1[6])
    put("professora", a, 830, expr="angry", flip=-1, armR=95, elbR=0)
    put("beto", a, 250, expr="sad", looky=0.5)
    sh(a, B1[6], "sala_prova", two(540, z=1.1))
    st.bub("ISSO NÃO CAI|NA PROVA!", a, B1[6], 640, 420, side=-1, who="professora")
    sfx((w(6, "prova"), "ui_error", 0.6))

    # 7. and Alfredo, top of the class, had even given me a suitcase as a present
    t, a = at(7), at(7, 6)
    st.scene(t)
    put("alfredo", t, 540, expr="smug", hold=A.dez_mao, armR=70, elbR=70)
    sh(t, a, "escola", cl(560, "alfredo", 1.3))
    st.lab(w(7, "alfredo"), a, "ALFREDO", 540, n="alfredo")
    st.tag(w(7, "primeiro"), a, "O PRIMEIRO DA TURMA")
    st.scene(a)
    put("alfredo", a, 350, expr="joy", hold=A.mala_mao, armR=70, elbR=10)
    put("beto", a, 830, expr="shock", flip=-1)
    sh(a, B1[7], "escola", two(560, z=1.15))
    st.bub("BOA VIAGEM!", w(7, "mala"), B1[7], 460, 420, who="alfredo")
    sfx((a, "whoosh", 0.5), (w(7, "presente"), "laugh_crowd", 0.6))

    # 8. the last day came; the headmistress opened the envelope and read: Beto. Zero
    t, a, b = at(8), at(8, 4), at(8, 10)
    st.scene(t)
    for n, x in (("e1", 150), ("e3", 380), ("beto", 610), ("alfredo", 860)):
        put(n, t, x, expr="worried" if n != "alfredo" else "smug", s=0.95)
    sh(t, a, "escola", two(540, z=1.0))
    st.pow(w(8, "último"), a, "ÚLTIMO DIA!")
    st.scene(a)
    put("diretora", a, 500, expr="neutral", hold=A.envelope_fechado, armR=65, elbR=65)
    sh(a, b, "stage", two(540, G - 60, 1.25), two(540, G - 60, 1.45))
    st.scene(b)
    put("diretora", b, 300, expr="sad", hold=A.envelope_fechado, armR=80, elbR=50).at(w(8, "zero"), 0, hold=A.envelope_mao)
    put("beto", b, 800, expr="shock", flip=-1).at(w(8, "zero"), 0.15, expr="cry", squash=0.92)
    st.f.shake(w(8, "zero"), 0.5, 18)
    sh(b, B1[8], "stage", two(540, G - 50, 1.12), two(540, G - 50, 1.25))
    st.pow(w(8, "zero"), B1[8], "ZERO!")
    sfx((a, "rise", 0.5), (w(8, "envelope"), "cloth", 0.7), (w(8, "zero"), "boom", 1.0))

    # 9. my mum hugged me so tight that I felt her heart trembling
    t, a = at(9), at(9, 8)
    st.scene(t)
    put("mae_beto", t, 620, expr="cry", flip=-1, **HUG)
    put("beto", t, 450, expr="cry", z=30, **HUG)
    sh(t, a, "street_dusk", two(535, G - 20, 1.3), two(535, G - 20, 1.4))
    st.scene(a)
    put("mae_beto", a, 620, expr="cry", flip=-1, shake=0.6, **HUG)
    put("beto", a, 450, expr="teary", z=30, blink=1.0, **HUG)
    fx(a, "hearts", B1[9] - a, x=540, y=G - 760, s=1.2)
    sh(a, B1[9], "street_dusk", two(535, G - 60, 1.6), two(535, G - 60, 1.8))
    sfx((t, "sad", 0.8), *[(a + 0.4 * k, "thud", 0.5) for k in range(int((B1[9] - a) / 0.4))])

    # 10. then the black bus turned the corner; the door opened by itself; inside it was all dark
    t, a, b = at(10), at(10, 7), at(10, 11)
    st.scene(t)
    bus(t, a, 1500, 640, s=0.9)
    put("beto", t, 130, expr="shock", s=0.9, z=30, lookx=0.8)
    sh(t, a, "street_dusk", two(540, G - 120, 1.0))
    st.scene(a)
    bus(a, b, 700, s=1.5).at(w(10, "abriu"), 0.5, "ease", open=1.0)
    put("beto", a, 100, expr="shock", s=0.9, z=30, lookx=0.8)
    sh(a, b, "street_dusk", two(480, G - 160, 1.0), two(420, G - 160, 1.15))
    st.pow(w(10, "sozinha"), b, "SOZINHA?!")
    st.scene(b)
    sh(b, B1[10], "onibus_preto", (540, G - 500, 1.0), (540, G - 500, 1.35))
    st.tag(w(10, "escuro"), B1[10], "TUDO ESCURO...")
    sfx((t, "bus_pass", 0.9), (w(10, "abriu"), "door_open", 1.0), (b, "powerdown", 0.5))

    # 11. I went in; the door closed; and the bus drove all night long
    t, a, b = at(11), at(11, 2), at(11, 5)
    st.scene(t)
    bus(t, a, 740, s=1.5, open=1.0)
    p = put("beto", t, 120, expr="teary", hold=A.mala_mao, armR=20, elbR=10, z=20)
    p.at(t, a - t, "lin", x=300)
    sh(t, a, "street_dusk", two(480, G - 120, 1.05))
    st.scene(a)
    bus(a, b, 640, s=1.5, open=1.0).at(w(11, "fechou") - 0.1, 0.15, "ease", open=0.0)
    st.f.shake(w(11, "fechou"), 0.4, 16)
    sh(a, b, "street_dusk", two(480, G - 160, 1.2))
    st.scene(b)
    bus(b, B1[11], 1250, s=0.8).at(b, B1[11] - b, "lin", x=100)
    sh(b, B1[11], "bairro_noite", two(540, G - 200, 1.0))
    st.tag(b, B1[11], "A NOITE INTEIRA")
    sfx((w(11, "fechou"), "door_close", 1.0), (b, "bus_pass", 0.7), (b, "crickets", 0.4))

    # 12. when it stopped I opened my eyes, very slowly; and it was not a prison
    t, a, b = at(12), at(12, 3), at(12, 9)
    st.scene(t)
    bus(t, a, 900, 550, s=0.92)
    sh(t, a, "bairro_noite", two(540, G - 140, 1.0))
    st.scene(a)
    put("beto", a, 540, expr="worried", blink=1.0).at(w(12, "olhos"), b - w(12, "olhos"), "lin", blink=0.0)
    sh(a, b, "onibus_preto", cl(540, "beto", 1.7), cl(540, "beto", 2.1))
    st.scene(b)
    put("beto", b, 540, expr="shock")
    fx(b, "rays", B1[12] - b, x=540, y=G - 420)
    sh(b, B1[12], OFI, cl(540, "beto", 1.8), cl(540, "beto", 1.35))
    sfx((t, "freada", 0.6), (b, "rise", 0.8))

    # 13. it was a giant workshop! There was a robot, a rocket, and loads of people who also got zero
    t, a, b, d = at(13), at(13, 4), at(13, 6), at(13, 8)
    st.scene(t)
    prop("robo", t, 830, G, 1.0)
    prop("fog", t, 230, G - 40, 1.15)
    put("beto", t, 540, expr="joy", s=0.8, z=40, **UP)
    fx(t, "rays", a - t, x=540, y=G - 480)
    sh(t, a, OFI, two(540, G - 260, 1.1), two(540, G - 260, 0.88))
    st.pow(w(13, "gigante"), a, "UMA OFICINA GIGANTE!")
    st.scene(a)
    prop("robo", a, 700, G, 1.35)
    put("beto", a, 270, expr="joy", lookx=0.7)
    sh(a, b, OFI, two(540, G - 90, 1.12))
    st.tag(a, b, "ROBÔ!")
    st.scene(b)
    prop("fog", b, 700, G - 60, 1.1, fogo=1.0).at(b + 0.3, d - b, "ease", y=G - 330)
    put("beto", b, 270, expr="shock", lookx=0.7, looky=-0.6)
    fx(b + 0.2, "smoke", d - b, x=700, y=G - 60)
    st.f.shake(b + 0.2, 0.7, 10)
    sh(b, d, OFI, two(540, G - 190, 1.0))
    st.tag(b, d, "FOGUETE!")
    st.scene(d)
    for n, x in (("e2", 130), ("homem", 340), ("leticia", 550), ("velho", 760), ("e7", 960)):
        put(n, d, x, expr="joy", hold=A.zero_mao, armR=150, elbR=15, s=0.88)
    fx(d, "sparkle", B1[13] - d, x=540, y=G - 700, s=2.0)
    sh(d, B1[13], OFI, two(540, G - 60, 0.98))
    st.pow(w(13, "zero"), B1[13], "TODOS TIRARAM ZERO!")
    sfx((t, "boom", 0.6), (t + 0.2, "sparkle", 0.8), (a, "beep", 0.7), (b + 0.2, "roar", 0.4), (d, "applause", 0.8))

    # 14. the driver took off his cap: the greatest inventor in the world; 'I was last in my class too'
    t, a, b = at(14), at(14, 5), at(14, 13)
    st.scene(t)
    k = w(14, "tirou")
    put("motorista", t, 540, expr="neutral", over=A.quepe)
    put("inventor", t, -3000)
    st.f.actors["motorista"].at(t, k - t, "ease", armR=150, elbR=110)
    st.f.actors["motorista"].at(k, 0, x=-3000)
    st.f.actors["inventor"].at(k, 0, x=540, expr="smile", hold=A.quepe_mao, armR=60, elbR=60)
    fx(k, "sparkle", 0.8, x=540, y=G - 560, s=1.6)
    sh(t, a, OFI, cl(560, "motorista", 1.4))
    st.scene(a)
    put("inventor", a, 540, expr="proud", hold=A.quepe_mao, armR=60, elbR=60)
    fx(a, "rays", b - a, x=540, y=G - 420)
    st.f.shake(a, 0.4, 14)
    sh(a, b, OFI, two(550, G - 60, 1.3), two(550, G - 60, 1.45))
    st.pow(w(14, "inventor"), b, "O MAIOR INVENTOR!")
    st.scene(b)
    put("inventor", b, 370, expr="smile", **GIVE)
    put("beto", b, 790, expr="shock", flip=-1)
    sh(b, B1[14], OFI, two(560, G - 40, 1.2))
    st.bub("EU TAMBÉM FUI|O ÚLTIMO!", b, B1[14], 470, 420, who="inventor")
    sfx((k, "whoosh", 0.6), (a, "boom", 0.8), (a + 0.1, "sparkle", 0.6), (b, "ding", 0.5))

    # 15. a test only measures one thing; this bus comes for those it can't measure
    t, a = at(15), at(15, 6)
    st.scene(t)
    put("inventor", t, 500, expr="moved", hold=A.zero_mao, armR=70, elbR=60)
    sh(t, a, OFI, cl(560, "inventor", 1.25, y=G - 30), cl(560, "inventor", 1.45, y=G - 30))
    st.f.actors["inventor"].talk(t, a)
    st.tag(w(15, "mede"), a, "SÓ MEDE UMA COISA")
    m = (a + B1[15]) / 2
    st.scene(a)
    bus(a, m, 640, s=1.3, open=1.0, eyes=1.0)
    prop("luz", a, 420, G - 300, 0.8, run=m)
    put("beto", a, 190, expr="moved", z=30)
    sh(a, m, OFI, two(540, G - 150, 1.0))
    st.scene(m)
    prop("luz", m, 540, G - 440, 0.95, run=B1[15] + 0.2)
    put("inventor", m, 640, expr="moved", flip=-1, **HUG)
    put("beto", m, 440, expr="cry", z=30, **HUG)
    fx(m, "hearts", B1[15] - m + 0.2, x=540, y=G - 760, s=1.2)
    sh(m, B1[15] + 0.2, OFI, two(540, G - 20, 1.3), two(540, G - 20, 1.45))
    st.pow(w(15, "medir") - 0.3, B1[15] + 0.2, "NÃO DÁ PRA MEDIR")
    sfx((t, "ding", 0.4), (a, "door_open", 0.5), (m, "sparkle", 0.8))

    # 16. a year later I was the first to come back home: flying, in a car I had built myself
    t, a, b = B1[15] + 0.2, at(16, 3), at(16, 10)
    st.scene(t)
    prop("relogio", t, 540, G - 620, 1.4, txt="1 ANO", col=0xFFD43B)
    sh(t, a, "sky", (540, G - 620, 1.0), (540, G - 620, 1.15))
    st.scene(a)
    for n, x in (("e1", 130), ("mae_beto", 380), ("e3", 640), ("alfredo", 900)):
        put(n, a, x, expr="shock", looky=-0.9, s=0.95)
    sh(a, b, RUA, two(540, G - 60, 1.0), two(420, G - 60, 1.2))
    st.pow(w(16, "primeiro"), b, "O PRIMEIRO A VOLTAR!")
    st.scene(b)
    m = w(16, "carro")
    prop("carro", b, -250, G - 560, 1.05).at(b, m + 0.3 - b, "out", x=540)
    p = put("beto", b, -250, y=G - 580, expr="joy", s=0.9, z=20, **UP)
    p.at(b, m + 0.3 - b, "out", x=540)
    fx(b, "speed", m + 0.3 - b)
    sh(b, m, "sky", two(540, G - 560, 1.0))
    sh(m, B1[16], "sky", two(540, G - 560, 1.0), two(540, G - 560, 1.08))
    st.pow(b, m, "VOANDO!")
    sfx((t, "ding", 0.6), (a, "ui_question", 0.5), (b, "whoosh", 1.0), (m, "applause", 0.8))

    # 17. the next day the whole school wanted to get zero
    t, a = at(17), at(17, 6)
    st.scene(t)
    for n, x in (("e1", 130), ("e2", 340), ("e4", 550), ("e5", 760), ("e7", 960)):
        put(n, t, x, expr="joy", s=0.9, **UP)
    sh(t, a, "escola", two(540, z=1.0))
    st.scene(a)
    for n, x in (("e1", 200), ("e4", 540), ("e7", 880)):
        put(n, a, x, expr="joy", hold=A.zero_mao, armR=150, elbR=15)
    sh(a, B1[17], "sala_prova", two(540, z=1.05))
    st.pow(w(17, "tirar"), B1[17], "QUERO ZERO!")
    sfx((t, "applause", 0.6), (a, "boing", 0.6))

    # 18. Alfredo tried three times; got ten in all three, and left crying
    t, a, b = at(18), at(18, 5), at(18, 9)
    st.scene(t)
    put("alfredo", t, 540, expr="effort", hold=lapis, armR=60, elbR=70)
    sh(t, a, "sala_prova", cl(540, "alfredo", 1.35), cl(540, "alfredo", 1.6))
    st.tag(w(18, "três"), a, "TENTATIVA 1, 2, 3...")
    st.scene(a)
    put("alfredo", a, 500, expr="shock", hold=A.dez_mao, armR=70, elbR=65)
    sh(a, b, "sala_prova", two(560, G - 60, 1.3))
    st.pow(w(18, "dez"), b, "10! 10! 10!")
    st.scene(b)
    put("alfredo", b, 400, expr="cry", hold=A.dez_mao, armR=30, elbR=40).walk(b, B1[18], 720)
    sh(b, B1[18], "corredor", two(560, G - 20, 1.2))
    sfx((w(18, "dez"), "ding", 0.8), (w(18, "dez") + 0.2, "ding", 0.8), (w(18, "dez") + 0.4, "ding", 0.8), (b, "sad", 0.7),
        (b + 0.3, "laugh_crowd", 0.5))

    # 19. and you, what are you really good at, that school never saw?
    t, a, b = at(19), at(19, 8), at(19, "comenta")
    st.scene(t)
    put("beto", t, 400, expr="smile", **GIVE)
    prop("robo", t, 800, G, 1.0)
    sh(t, a, OFI, two(570, G - 60, 1.15))
    st.scene(a)
    put("beto", a, 540, expr="joy", armR=150, elbR=20, hold=A.chave_mao)
    sh(a, b, OFI, cl(560, "beto", 1.35), cl(560, "beto", 1.55))
    st.tag(a, b, "E A ESCOLA NUNCA VIU?")
    st.scene(b)
    prop("robo", b, 910, G, 0.95)
    prop("fog", b, 140, G - 40, 1.1)
    put("mae_beto", b, 330, expr="joy", **UP)
    put("beto", b, 530, expr="joy", z=20, **UP)
    put("inventor", b, 730, expr="joy", flip=-1, **UP)
    sh(b, st.end, OFI, two(540, G - 60, 1.0))
    sfx((t, "ui_question", 0.5), (b, "applause", 0.6))
    st.ending("NO QUE VOCÊ É BOM?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "dark"), ((2,), "light"), ((3,), "soft"), ((8,), "dark"), ((13,), "epic"), ((15,), "soft"),
                ((16,), "epic"), ((17,), "light")])
