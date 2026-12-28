"""'O Barraco' (Natal): whoever knocks on Christmas night must be given supper. See datas.py for how to run it."""
from . import feio_art as FA
from . import natal_art as NA
from . import seis_art as SX
from . import datas_art as D
from .datas import BASE, G, GIVE, HOLD, HUG, OPEN, PRAY, UP, Stage, run


def build():
    st = Stage("barraco", dict(
        BASE,
        arv=(NA.arvore_natal, dict(lit=1.0, ph=0.0, z=-120)),
        ceia=(NA.mesa_ceia, dict(full=1.0, ph=0.0, z=200)),
        j0=(NA.janela_luz, dict(col=float(0xFFD43B), a=1.0, cover=0.0, ph=0.0, z=-300)),
        j1=(NA.janela_luz, dict(col=float(0xFFD43B), a=1.0, cover=0.0, ph=0.0, z=-300)),
        j2=(NA.janela_luz, dict(col=float(0xFFD43B), a=1.0, cover=0.0, ph=0.0, z=-300)),
        j3=(NA.janela_luz, dict(col=float(0xFFD43B), a=1.0, cover=0.0, ph=0.0, z=-300)),
        mans=(FA.mansao, dict(z=-1500)),
        mesap=(D.cadeira_mesa_f, dict(z=150)),
        ct=(D.contador, dict(v=0.0, z=2500)),
        gota=(D.goteira, dict(ph=0.0, n=4.0, z=120)),
        mesinha=(D.mesinha, dict(pao=1.0, copo=0.0, z=200)),
        portab=(D.porta_barraco, dict(open=0.0, knock=0.0, z=-200)),
        ml=(D.meia_estrela, dict(side=-1.0, rot=0.0, glow=0.0, ph=0.0, cord=1.0, z=-90)),
        mr=(D.meia_estrela, dict(side=1.0, rot=0.0, glow=0.0, ph=0.0, cord=0.0, z=-80)),
        est=(NA.estrela, dict(glow=1.0, ph=0.0, z=-70)),
        pl=(D.pao_meio, dict(side=-1.0, z=300)),
        pr=(D.pao_meio, dict(side=1.0, z=300)),
        agua=(SX.lago, dict(w=2600.0, ph=0.0, z=600)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    N, SHACK = "bairro_noite", "barraco"
    HAT = dict(over=NA.gorro)
    COLD = dict(shake=1.0, armL=35, elbL=100, armR=35, elbR=100)

    def star(t, t1, x=800, y=G - 830, s=0.8, glow=0.25):
        prop("ml", t, x, y, s, run=t1, glow=glow)

    # 0. hook: here, whoever knocks on Christmas night must be given a share of the supper
    t, a, b = 0.0, at(0, "alguém"), at(0, "obrigado")
    st.scene(t)
    prop("arv", t, 860, s=1.0, run=a)
    for n, x in (("e1", 150), ("e3", 360), ("e5", 590)):
        put(n, t, x, expr="joy", flip=-1 if x > 540 else 1, **dict(UP, **HAT))
    fx(0.1, "sparkle", 1.6, x=860, y=G - 700, s=1.6)
    sh(t, a, N, two(z=0.95), two(z=1.08))
    st.scene(a)
    prop("porta", a, 700)
    p = put("e7", a, 330, expr="worried", armR=100, elbR=40)
    for k in range(5):
        p.at(a + 0.15 + 0.22 * k, 0.1, armR=120 if k % 2 else 92)
    st.f.props["porta"].at(a + 0.15, b - a - 0.2, "lin", knock=1.0)
    sh(a, b, "bairro_noite", two(530, z=1.15))
    st.pow(w(0, "bater"), b, "TOC! TOC! TOC!")
    st.scene(b)
    prop("ceia", b, 540, run=B1[0])
    for n, x in (("e7", 200), ("e5", 540), ("e4", 860)):
        put(n, b, x, expr="joy", flip=-1 if x > 540 else 1, **dict(OPEN, **HAT))
    sh(b, B1[0], "sala_natal", two(z=1.0))
    st.rule(0.05, B1[0], "BATEU NA PORTA NO NATAL? TEM QUE DIVIDIR A CEIA!")
    sfx((0.05, "sparkle", 0.7), (w(0, "bater"), "wood_knock", 0.9), (w(0, "bater") + 0.35, "wood_knock", 0.9), (b, "ding", 0.6))

    # 1. so the rich turn the lights off and pretend nobody is home
    t, a, b = at(1), at(1, "fingem"), at(1, "ninguém")
    st.scene(t)
    prop("j0", t, 300, G - 720, 0.9, run=a, a=1.0)
    prop("j1", t, 790, G - 720, 0.9, run=a, a=1.0)
    for k, j in enumerate(("j0", "j1")):
        st.f.props[j].at(w(1, "apagam") + 0.25 * k, 0.05, a=0.0)
    sh(t, a, N, two(545, G - 330, 1.05))
    st.pow(w(1, "apagam"), a, "APAGA A LUZ!")
    st.scene(a)
    put("empresario", a, 360, expr="worried", armR=150, elbR=150, s=0.9)
    put("alfredo", a, 720, expr="worried", flip=-1, s=0.9, **PRAY)
    sh(a, B1[1], "room_night", two(z=1.2))
    st.bub("SHHH! NÃO TEM|NINGUÉM EM CASA!", b, B1[1], 420, 520, who="empresario")
    sfx((w(1, "apagam"), "ui_toggle", 0.9), (w(1, "apagam") + 0.25, "ui_toggle", 0.9), (b, "laugh_crowd", 0.4))

    # 2. last year the mayor spent the whole Christmas under the table, eating turkey in the dark
    t, a, b = at(2), at(2, "debaixo"), at(2, "comendo")
    st.scene(t)
    put("prefeito", t, 540, expr="smug", **HAT)
    sh(t, a, "prefeitura", cl(540, "prefeito", 1.4))
    st.tag(w(2, "prefeito"), a, "O PREFEITO")
    st.scene(a)
    prop("mesap", a, 540)
    put("prefeito", a, 540, s=0.78, expr="worried", **HAT)
    sh(a, b, "kitchen_night", two(z=1.1), two(540, G + 30, 1.35))
    st.scene(b)
    prop("mesap", b, 540)
    p = put("prefeito", b, 540, s=0.78, expr="love", hold=NA.peru_mao, armR=60, elbR=110, **HAT)
    for k in range(8):
        p.at(b + 0.2 * k, 0.1, nod=9 if k % 2 else -5)
    sh(b, B1[2], "kitchen_night", two(540, G + 40, 1.6))
    st.tag(b, B1[2], "PERU NO ESCURO")
    sfx((a, "whoosh", 0.5), (b, "plate", 0.6), (b + 0.7, "plate", 0.5), (b + 0.3, "laugh_crowd", 0.5))

    # 3. I'm Beto; I lived with my mother in a shack at the end of the last street
    t, a, b = at(3), at(3, "morava"), at(3, "barraco")
    st.scene(t)
    put("beto", t, 540, expr="sad")
    sh(t, a, SHACK, cl(540, "beto", 1.5))
    st.lab(w(3, "beto"), a, "BETO", 540)
    st.scene(a)
    put("mae_beto", a, 660, expr="smile", flip=-1, armL=70, elbL=20)
    put("beto", a, 400, expr="sad")
    sh(a, b, SHACK, two(z=1.2))
    st.scene(b)
    prop("casa", b, 540, s=1.15, run=B1[3])
    fx(b, "rain", B1[3] - b)
    sh(b, B1[3], N, two(540, G + 60, 0.95), two(540, G + 60, 1.12))
    st.tag(b, B1[3], "O BARRACO DA ÚLTIMA RUA")
    sfx((w(3, "beto"), "ui_pop", 0.4), (b, "sad", 0.6), (b, "amb_night", 0.5))

    # 4. when it rained it rained inside; some nights supper was only water with sugar
    t, a, b = at(4), at(4, 5), at(4, "só")
    st.scene(t)
    prop("gota", t, 540, G - 1130, run=a)
    put("beto", t, 330, expr="worried", lookx=0.3, looky=-0.9, **OPEN)
    put("mae_beto", t, 740, expr="worried", flip=-1, looky=-0.9, z=-10)
    sh(t, a, SHACK, two(540, G - 90, 1.0))
    st.pow(w(4, 2), a, "CHOVIA DENTRO!")
    st.scene(a)
    prop("mesinha", a, 540, s=1.0, pao=0.0, copo=1.0)
    put("beto", a, 300, expr="sad", looky=0.7)
    put("mae_beto", a, 790, expr="sad", flip=-1, looky=0.7)
    sh(a, b, SHACK, two(z=1.1))
    st.scene(b)
    put("beto", b, 540, expr="teary", hold=D.copo_mao, armR=45, elbR=105)
    sh(b, B1[4], SHACK, cl(540, "beto", 1.45, y=G + 60))
    st.tag(b, B1[4], "ÁGUA COM AÇÚCAR")
    sfx((t + 0.3, "tick", 0.8), (t + 0.8, "tick", 0.8), (t + 1.3, "tick", 0.8), (b, "sad", 0.6))

    # 5. that Christmas we had one loaf; just one, for the two of us
    t, a = at(5), at(5, 7)
    st.scene(t)
    prop("mesinha", t, 540, s=1.1)
    put("beto", t, 270, expr="love", looky=0.6, **PRAY)
    put("mae_beto", t, 820, expr="smile", flip=-1, looky=0.6)
    sh(t, a, SHACK, two(z=1.05))
    st.pow(w(5, "natal"), w(5, "gente"), "NOITE DE NATAL")
    st.scene(a)
    prop("mesinha", a, 540, s=1.1)
    prop("luz", a, 510, G - 360, 0.5, run=B1[5])
    sh(a, B1[5], SHACK, (510, G - 330, 1.7), (510, G - 350, 2.1))
    st.tag(a, B1[5], "UM PÃO SÓ, PRA DOIS")
    sfx((a, "sad", 0.6))

    # 6. Alfredo walked past and shouted: "not even Santa gets in there!"
    t, a, b = at(6), at(6, "passou"), w(6, "aí") - 0.15
    st.scene(t)
    put("alfredo", t, 540, expr="smug", armL=40, elbL=-110, armR=40, elbR=-110, **HAT)
    sh(t, a, N, cl(540, "alfredo", 1.35))
    st.lab(w(6, "alfredo"), a, "ALFREDO", 540, n="alfredo")
    st.tag(w(6, "metido"), a, "O MAIS METIDO DA ESCOLA")
    st.scene(a)
    prop("casa", a, 330, s=1.0, run=b)
    put("alfredo", a, 1150, expr="smug", flip=-1, z=300, **HAT).walk(a, b, 800)
    sh(a, b, N, two(560, G, 0.95))
    st.scene(b)
    put("alfredo", b, 540, expr="joy", armL=150, elbL=40, armR=150, elbR=40, **HAT)
    sh(b, B1[6], N, two(540, G - 40, 1.2))
    st.bub("AÍ, NEM O PAPAI|NOEL ENTRA!", b + 0.05, B1[6], 560, 470, who="alfredo")
    sfx((a, "step_concrete", 0.6), (a + 0.4, "step_concrete", 0.6), (b + 0.1, "laugh_crowd", 0.8))

    # 7. my mother pretended not to hear, and hung up the only thing left from her childhood: half a star
    t, a, b = at(7), at(7, 7), at(7, "metade")
    st.scene(t)
    put("mae_beto", t, 540, expr="teary", lookx=-0.6)
    sh(t, a, SHACK, cl(540, "mae_beto", 1.35))
    st.scene(a)
    star(a, b, 700, G - 850, 0.9)
    put("mae_beto", a, 540, expr="smile", armR=150, elbR=15, lookx=0.6, looky=-0.8)
    put("beto", a, 220, expr="smile", lookx=0.6, looky=-0.8)
    sh(a, b, SHACK, two(500, G - 130, 1.05))
    st.tag(w(7, "infância"), b, "DA INFÂNCIA DELA")
    st.scene(b)
    star(b, B1[7], 540, G - 850, 1.3, glow=0.8)
    sh(b, B1[7], SHACK, (540, G - 800, 1.3), (540, G - 830, 1.65))
    fx(b + 0.1, "sparkle", 1.2, x=540, y=G - 850, s=1.4)
    st.pow(b + 0.05, B1[7], "METADE DE UMA|ESTRELA")
    sfx((t, "sad", 0.4), (b + 0.1, "sparkle", 0.8))

    # 8. at midnight someone knocked: an old man, soaked by the rain, shivering
    t, a, b = at(8), at(8, "era"), at(8, "tremendo")
    st.scene(t)
    prop("portab", t, 540).at(w(8, "bateram"), 1.0, "lin", knock=1.0)
    put("beto", t, 200, expr="shock", back=0)
    sh(t, a, SHACK, two(480, G - 60, 1.05))
    st.pow(w(8, 1), w(8, "bateram"), "MEIA-NOITE")
    st.pow(w(8, "bateram"), a, "TOC! TOC! TOC!")
    st.scene(a)
    prop("portab", a, 540, s=1.05).at(a + 0.05, 0.35, "out", open=1.0)
    put("velho", a, 590, expr="sad", **COLD)
    fx(a, "rain", b - a)
    sh(a, b, SHACK, two(560, G - 20, 1.15))
    st.scene(b)
    prop("portab", b, 540, s=1.05, open=1.0)
    put("velho", b, 560, expr="teary", **COLD)
    fx(b, "rain", B1[8] - b)
    sh(b, B1[8], SHACK, cl(560, "velho", 1.75))
    k = w(8, "bateram")
    sfx((k, "wood_knock", 1.0), (k + 0.35, "wood_knock", 1.0), (k + 0.7, "wood_knock", 1.0), (a, "door_open", 0.8), (b, "sad", 0.4))

    # 9. he had knocked all over town: a hundred houses, and all hundred turned the lights off
    t, a, b = at(9), at(9, "cem"), at(9, "e")
    st.scene(t)
    prop("porta", t, 760, s=0.95).at(t + 0.2, a - t - 0.2, "lin", knock=1.0)
    p = put("velho", t, 400, expr="sad", armR=100, elbR=40)
    for k in range(8):
        p.at(t + 0.25 * k, 0.12, armR=120 if k % 2 else 92)
    fx(t, "rain", a - t)
    sh(t, a, N, two(560, z=1.1))
    st.scene(a)
    prop("ct", a, 540, G - 850, 1.0, v=0.0).at(a + 0.05, 0.9, "out", v=100.0)
    put("velho", a, 540, expr="teary", **COLD)
    fx(a, "rain", b - a)
    sh(a, b, N, two(540, G - 120, 1.05))
    st.scene(b)
    dk = (B1[9] - b - 0.5) / 4
    for k, (j, x, y) in enumerate((("j0", 270, 980), ("j1", 810, 980), ("j2", 270, 560), ("j3", 810, 560))):
        prop(j, b, x, G - y, 0.75, run=B1[9], a=1.0).at(b + 0.35 + dk * k, 0.04, a=0.0)
        sfx((b + 0.35 + dk * k, "ui_toggle", 0.9))
    put("velho", b, 540, y=G + 40, expr="cry", s=0.8, z=300)
    fx(b, "rain", B1[9] - b)
    sh(b, B1[9], N, two(540, G - 330, 0.98), two(540, G - 330, 1.03))
    sfx((t + 0.3, "wood_knock", 0.8), (t + 0.9, "wood_knock", 0.8), (a + 0.9, "ding", 0.5))

    # 10. mum looked at our only loaf and broke it in two: one piece for him, one for me
    t, a, b = at(10), at(10, "e"), at(10, "um")
    st.scene(t)
    prop("mesinha", t, 540, s=1.1)
    put("mae_beto", t, 820, expr="sad", flip=-1, looky=0.7)
    put("velho", t, 270, expr="sad", looky=0.7, **COLD)
    star(t, a, 540, G - 880, 0.7)
    sh(t, a, SHACK, two(540, G - 30, 1.05))
    st.scene(a)
    for n, d in (("pl", -1), ("pr", 1)):
        prop(n, a, 540 + d * 4, G - 560, 1.7).at(w(10, "partiu"), 0.35, "back", x=540 + d * 150)
    prop("luz", a, 540, G - 560, 0.6, run=b)
    sh(a, b, SHACK, (540, G - 560, 1.25), (540, G - 560, 1.4))
    st.pow(w(10, "partiu"), b, "PARTIU EM DOIS")
    st.scene(b)
    put("velho", b, 210, expr="moved", hold=D.meio_pao_mao, **HOLD)
    put("mae_beto", b, 540, expr="smile", **OPEN)
    put("beto", b, 850, expr="moved", flip=-1, hold=D.meio_pao_mao, **HOLD)
    sh(b, B1[10], SHACK, two(z=1.08))
    sfx((w(10, "partiu"), "rip", 0.5), (b, "pop", 0.4), (w(10, 16), "pop", 0.4))

    # 11. I asked: "and yours, mum?" She just smiled
    t, a = at(11), at(11, "ela")
    st.scene(t)
    put("beto", t, 540, expr="teary", hold=D.meio_pao_mao, looky=-0.5, **HOLD)
    sh(t, a, SHACK, two(540, z=1.35))
    st.bub("E O SEU, MÃE?", w(11, 2) - 0.1, a, 560, 480, who="beto")
    st.scene(a)
    put("mae_beto", a, 540, expr="teary").at(w(11, "sorriu"), 0.3, expr="moved")
    sh(a, B1[11], SHACK, cl(540, "mae_beto", 1.55), cl(540, "mae_beto", 1.85))
    fx(w(11, "sorriu"), "hearts", 1.0, x=540, y=G - 620, s=0.8)
    sfx((a, "sad", 0.6))

    # 12. then the old man looked at the wall and started to cry; slowly he put his hand in his pocket
    t, a, b = at(12), at(12, "e"), at(12, "ele")
    st.scene(t)
    star(t, a, 800, G - 830, 0.9, glow=0.6)
    put("velho", t, 400, expr="shock", lookx=0.8, looky=-0.7)
    sh(t, a, SHACK, two(580, G - 130, 1.1))
    st.scene(a)
    put("velho", a, 540, expr="cry", lookx=0.6, looky=-0.5)
    sh(a, b, SHACK, cl(540, "velho", 1.7), cl(540, "velho", 1.95))
    st.scene(b)
    put("beto", b, 200, expr="shock", s=0.95, z=-20)
    put("mae_beto", b, 880, expr="worried", flip=-1, z=-20)
    put("velho", b, 540, expr="teary", armR=8, elbR=10).at(w(12, "botou"), 0.8, armR=22, elbR=-60)
    sh(b, B1[12], SHACK, two(z=1.12), two(540, G + 60, 1.5))
    st.tag(w(12, "bolso"), B1[12], "O QUE ELE TIROU DO BOLSO?")
    sfx((t + 0.1, "rise", 0.4), (a, "sad", 0.5), (b, "tick", 0.7), (b + 0.7, "tick", 0.7), (b + 1.4, "tick", 0.7), (b + 2.1, "tick", 0.7))

    # 13. and he pulled out the other half of the star
    t, a = at(13), at(13, "metade")
    st.scene(t)
    put("velho", t, 540, expr="moved", hold=D.meia_mao, armR=70, elbR=70)
    sh(t, a, SHACK, two(560, G - 60, 1.45), two(570, G - 60, 1.65))
    st.scene(a)
    prop("ml", a, 330, G - 700, 2.0, cord=0.0, glow=0.5, rot=-14.0).at(a + 0.25, 0.5, "ease", x=538, rot=0.0)
    prop("mr", a, 750, G - 700, 2.0, glow=0.5, rot=14.0).at(a + 0.25, 0.5, "ease", x=542, rot=0.0)
    fx(a, "rays", B1[13] - a, x=540, y=G - 700, s=1.0)
    fx(a + 0.72, "burst", 0.7, x=540, y=G - 700, s=1.6)
    fx(a + 0.75, "sparkle", 1.0, x=540, y=G - 700, s=2.2)
    st.f.shake(a + 0.72, 0.4, 16)
    sh(a, B1[13], SHACK, (540, G - 640, 1.05), (540, G - 660, 1.25))
    st.pow(a + 0.75, B1[13], "A OUTRA METADE!")
    sfx((t, "rise", 0.7), (a + 0.72, "boom", 0.6), (a + 0.76, "sparkle", 0.9))

    # 14. he was my mother's father; a flood had torn them apart when she was four
    t, a, b = at(14), at(14, "os"), at(14, "quando")
    st.scene(t)
    put("velho", t, 330, expr="moved", hold=D.meia_mao, **HOLD)
    put("mae_beto", t, 750, expr="shock", flip=-1, **PRAY)
    sh(t, a, SHACK, two(540, G - 20, 1.2))
    st.pow(w(14, "pai"), a, "ERA O PAI DELA!")
    st.scene(a)
    prop("agua", a, 540, G - 190, run=b)
    put("vo_jovem", a, 400, expr="shock", **dict(armR=100, elbR=0, armL=150, elbL=10)).at(a, b - a, "lin", x=230)
    put("menina", a, 640, y=G - 60, expr="cry", flip=-1, **dict(armR=100, elbR=0, armL=150, elbL=10)).at(a, b - a, "lin", x=900)
    fx(a, "rain", b - a)
    sh(a, b, "street_dusk", two(560, z=1.0))
    st.tag(a, B1[14], "30 ANOS ANTES")
    st.scene(b)
    prop("agua", b, 540, G - 150, run=B1[14])
    put("menina", b, 560, y=G - 50, expr="cry", armL=150, elbL=10, armR=150, elbR=10)
    fx(b, "rain", B1[14] - b)
    sh(b, B1[14], "street_dusk", cl(560, "menina", 1.6, y=G - 50))
    sfx((w(14, "pai"), "boom", 0.4), (a, "whoosh", 0.8), (b, "sad", 0.6))

    # 15. and it was he who invented the rule, so he could knock on every door until he found his daughter
    t, a, b = at(15), at(15, "pra"), at(15, "até")
    st.scene(t)
    put("velho_rico", t, 540, expr="proud", hold=D.lei_mao, armR=70, elbR=70)
    sh(t, a, "prefeitura", two(540, G - 40, 1.3))
    st.pow(w(15, "inventou"), a, "ELE CRIOU A REGRA!")
    st.scene(a)
    prop("porta", a, 780, s=0.95).at(a, b - a, "lin", knock=1.0)
    p = put("vo_jovem", a, 380, expr="worried", armR=100, elbR=40)
    for k in range(10):
        p.at(a + 0.2 * k, 0.1, armR=120 if k % 2 else 92)
    sh(a, b, N, two(560, z=1.1))
    st.tag(a, b, "TODAS AS PORTAS")
    st.scene(b)
    prop("mr", b, 540, G - 860, 1.0, glow=0.9, run=B1[15])
    put("vo_jovem", b, 540, expr="teary", looky=-0.9, **PRAY)
    sh(b, B1[15], N, two(540, G - 150, 1.25))
    sfx((w(15, "inventou"), "ding", 0.7), (a, "wood_knock", 0.8), (a + 0.5, "wood_knock", 0.8), (b, "sparkle", 0.5))

    # 16. he knocked for thirty years, and she was behind the last one
    t, a = at(16), at(16, "e")
    third = (a - t) / 3
    for k, n in enumerate(("vo_jovem", "vo_50", "velho")):
        q = t + third * k
        st.scene(q)
        prop("porta", q, 780, s=0.95).at(q, third, "lin", knock=0.7)
        put(n, q, 390, expr=("worried", "sad", "teary")[k], armR=95, elbR=40).at(q + 0.15, 0.15, armR=120)
        sh(q, q + third, N, two(560, z=1.12), two(560, z=1.18))
        sfx((q + 0.1, "wood_knock", 0.9), (q + 0.4, "wood_knock", 0.8))
    st.pow(t, a, "30 ANOS")
    st.scene(a)
    prop("luz", a, 540, G - 480, 0.9, run=B1[16])
    put("velho", a, 440, expr="cry", z=20, **HUG).at(a + 0.1, 0.4, x=470)
    put("mae_beto", a, 660, expr="cry", flip=-1, **HUG).at(a + 0.1, 0.4, x=610)
    put("beto", a, 230, expr="teary", z=-30)
    fx(a + 0.4, "hearts", B1[16] - a - 0.4, x=540, y=G - 760, s=1.2)
    sh(a, B1[16], SHACK, two(520, G - 20, 1.25), two(530, G - 40, 1.45))
    st.tag(w(16, "última"), B1[16], "A ÚLTIMA PORTA")
    sfx((a + 0.4, "sparkle", 0.7))

    # 17. he was the richest man in town, but that night all he wanted was that piece of bread
    t, a = at(17), at(17, "mas")
    st.scene(t)
    prop("mans", t, 540)
    put("velho_rico", t, 540, expr="smile", z=400, **OPEN)
    fx(t + 0.2, "coins", a - t - 0.2, x=540, y=G - 900, s=1.2)
    sh(t, a, "bairro", two(540, G - 120, 0.95))
    st.tag(w(17, "mais"), a, "O MAIS RICO DA CIDADE")
    st.scene(a)
    star(a, B1[17], 540, G - 900, 0.9, glow=0.9)
    prop("mr", a, 540, G - 900, 0.9, glow=0.9, run=B1[17])
    put("velho", a, 540, expr="moved", hold=D.meio_pao_mao, armR=45, elbR=110)
    put("beto", a, 230, expr="moved")
    put("mae_beto", a, 850, expr="moved", flip=-1)
    sh(a, B1[17], SHACK, two(540, G - 90, 1.0), two(540, G - 60, 1.2))
    st.tag(w(17, "pedaço"), B1[17], "AQUELE PEDAÇO DE PÃO")
    sfx((w(17, "mais"), "coin", 0.8), (w(17, "mais") + 0.3, "coin", 0.7), (a, "sad", 0.4))

    # 18. today we live in a big house, and on Christmas our door stays open; even Alfredo comes to eat
    t, a, b = at(18), at(18, "e"), at(18, "até")
    st.scene(t)
    prop("mans", t, 540)
    for n, x in (("beto", 270), ("mae_beto", 540), ("velho_rico", 820)):
        put(n, t, x, expr="joy", z=400, flip=-1 if x > 540 else 1, **UP)
    fx(t + 0.1, "sparkle", 1.4, x=540, y=G - 700, s=2.0)
    sh(t, a, "bairro", two(540, G - 60, 1.0))
    st.scene(a)
    prop("porta", a, 540, s=1.15, open=1.0)
    prop("luz", a, 560, G - 450, 0.8, run=b)
    put("beto", a, 230, expr="joy", armR=100, elbR=10, **HAT)
    put("velho_rico", a, 850, expr="joy", flip=-1, armR=100, elbR=10, **HAT)
    sh(a, b, "sala_natal", two(540, G - 60, 1.05))
    st.pow(w(18, "porta"), b, "PORTA ABERTA!")
    st.scene(b)
    prop("ceia", b, 540, run=B1[18], full=1.0)
    put("alfredo", b, 540, expr="love", hold=NA.peru_mao, armR=50, elbR=110, **HAT)
    put("beto", b, 190, expr="joy", **HAT)
    put("mae_beto", b, 880, expr="joy", flip=-1)
    sh(b, B1[18], "sala_natal", two(540, z=1.05))
    st.lab(b + 0.05, B1[18], "ALFREDO", 540, n="alfredo")
    sfx((t + 0.1, "applause", 0.5), (w(18, "porta"), "door_open", 0.8), (b, "plate", 0.6), (b + 0.2, "laugh_crowd", 0.5))

    # 19. would you open the door, or turn off the light?
    t, a = at(19), at(19, "comenta")
    st.scene(t)
    prop("porta", t, 300, s=0.95).at(w(19, "abrir"), 0.3, open=1.0)
    prop("j0", t, 830, G - 640, 0.85, run=a, a=1.0).at(w(19, "apagar") + 0.2, 0.05, a=0.0)
    put("beto", t, 560, expr="smile", z=300, **OPEN)
    sh(t, a, N, two(555, z=1.0))
    st.scene(a)
    prop("arv", a, 830, run=st.end)
    prop("est", a, 540, G - 1050, 0.9, run=st.end)
    for n, x in (("beto", 220), ("velho_rico", 440), ("mae_beto", 660)):
        put(n, a, x, expr="joy", z=100, flip=-1 if x > 540 else 1, **dict(UP, **(HAT if n == "beto" else {})))
    sh(a, st.end, N, two(520, G - 150, 0.95))
    sfx((w(19, "abrir"), "door_open", 0.7), (w(19, "apagar") + 0.2, "ui_toggle", 0.9), (a, "applause", 0.5))
    st.ending("ABRIA OU APAGAVA?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((3,), "soft"), ((8,), "dark"), ((10,), "soft"), ((18,), "light")])
