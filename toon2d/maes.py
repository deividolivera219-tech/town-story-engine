"""'As Mentiras da Mae' (Dia das Maes): every lie a mother told shows up on the wall. See datas.py for how to run it."""
from . import natal_art as NA
from . import preso_art as PR
from . import datas_art as D
from .porta import lapis
from .datas import BASE, G, GIVE, HOLD, HUG, LYING, OPEN, PRAY, UP, Stage, run


def build():
    def frase(*lines, **kw):
        return D.frase_f(lines, **kw), dict(k=1.0, under=0.0, z=-90)

    st = Stage("maes", dict(
        BASE,
        esc=(D.parede_escrita, dict(n=60.0, a=1.0, seed=0.0, lindo=0.0, z=-1300)),
        f_hook=frase("TÔ CHEGANDO", "EM 5 MINUTOS!"),
        f_rex=frase("O REX FOI MORAR", "NUMA FAZENDA"),
        f_lindo=frase("O MEU FILHO", "É LINDO!"),
        f1=frase("EU JÁ COMI,", "FILHO."),
        f2=frase("EU NÃO TÔ", "COM FRIO."),
        f3=frase("TÔ CHORANDO POR", "CAUSA DA CEBOLA."),
        f4=frase("VOCÊ NASCEU DA", "MINHA BARRIGA."),
        f5=frase("EU QUERIA TER", "OUTRA MÃE.", col=0x1C5FB0),
        rex=(PR.cachorro, dict(wag=0.0, flip=1, z=0)),
        cort=(D.cortina, dict(open=0.0, ph=0.0, z=-60)),
        tanque=(D.tanque, dict(ph=0.0, z=150)),
        varal=(D.varal, dict(ph=0.0, z=-200)),
        sapato=(D.sapato_furado, dict(ph=0.0, z=50)),
        mesa=(D.prato_mesa, dict(cheio=1.0, z=200)),
        gel=(NA.geladeira, dict(full=0.0, z=-60)),
        manta=(D.manta, dict(z=500)),
        bebe=(D.caixa_bebe, dict(ph=0.0, z=120)),
    ))
    at, w, B1, put, prop, sh, cl, two, sfx, fx = st.at, st.w, st.b1, st.put, st.prop, st.sh, st.cl, st.two, st.sfx, st.fx
    WALL, NIGHT = "parede", "bairro_noite"

    def write(name, t, d, x=540, y=G - 850, s=1.0):
        prop(name, t, x, y, s, k=0.0).at(t, d, "lin", k=1.0)

    def wall(t, a=0.55, seed=0.0):
        prop("esc", t, 540, G - 100, a=a, seed=seed)

    def wash(t, t1, x=540, expr="effort", y=G):
        prop("tanque", t, x, y, run=t1)
        p = put("mae_beto", t, x, y=y - 10, expr=expr, armL=45, elbL=30, armR=45, elbR=30)
        for k in range(int((t1 - t) / 0.24)):
            p.at(t + 0.24 * k, 0.12, armL=60 if k % 2 else 30, armR=30 if k % 2 else 60, lean=4 if k % 2 else -4)
        return p

    # 0. hook: here, on Mother's Day, every lie your mum ever told shows up written on the wall
    t, a, b = 0.0, at(0, "toda"), at(0, "aparece")
    st.scene(t)
    prop("esc", t, 540, G - 100, n=0.0, a=0.9).at(0.05, 2.4, "lin", n=60.0)
    put("e6", t, 300, expr="shock", looky=-0.8)
    put("e4", t, 720, expr="worried", flip=-1, s=1.1)
    st.f.shake(0.1, 0.5, 12)
    sh(t, a, WALL, two(530, G - 220, 0.95), two(530, G - 220, 1.05))
    st.scene(a)
    write("f_hook", a + 0.1, 1.1, y=G - 830)
    put("e4", a, 380, expr="worried", s=1.1, armR=150, elbR=150)
    put("e6", a, 760, expr="smug", flip=-1, armL=40, elbL=-110, armR=40, elbR=-110)
    sh(a, b, WALL, two(540, G - 140, 1.08))
    st.scene(b)
    prop("esc", b, 540, G - 100, n=10.0, a=1.0).at(b, 1.4, "lin", n=60.0)
    for n, x in (("e1", 140), ("e3", 400), ("e5", 680), ("e7", 930)):
        put(n, b, x, expr="shock", looky=-0.8, flip=-1 if x > 540 else 1, s=0.95)
    sh(b, B1[0], WALL, two(540, G - 260, 0.92))
    st.rule(0.05, B1[0], "DIA DAS MÃES: AS MENTIRAS DELA APARECEM NA PAREDE!")
    sfx((0.05, "ui_scratch", 0.8), (0.6, "ui_scratch", 0.7), (a + 0.1, "ui_scratch", 0.8), (b, "sparkle", 0.6))

    # 1. the baker's mum had said his dog went to live on a farm; he cried until Monday
    t, a = at(1), at(1, "ele")
    st.scene(t)
    write("f_rex", t + 0.2, 1.8)
    put("chef", t, 330, expr="smile", lookx=0.4, looky=-0.8).at(w(1, "fazenda"), 0.2, expr="shock")
    prop("rex", t, 780, G, 0.9).at(t, 3.0, "lin", wag=9.0)
    fx(w(1, "fazenda"), "puf", 0.6, x=780, y=G - 130, s=0.9)
    st.f.props["rex"].at(w(1, "fazenda") + 0.1, 0, x=-3000)
    sh(t, a, WALL, two(540, G - 200, 1.0))
    st.scene(a)
    prop("f_rex", a, 540, G - 850)
    put("chef", a, 540, y=G + 60, expr="cry", legL=70, legR=70, **PRAY)
    sh(a, B1[1], WALL, two(540, G - 90, 1.15))
    st.tag(w(1, "segunda-feira"), B1[1], "ATÉ SEGUNDA-FEIRA!")
    sfx((t + 0.2, "ui_scratch", 0.7), (w(1, "fazenda"), "puf", 0.6), (a, "laugh_crowd", 0.5))

    # 2. and the mayor's mum always told him he was handsome; they ran out of wall
    t, a = at(2), at(2, "faltou")
    st.scene(t)
    write("f_lindo", t + 0.2, 1.4)
    put("prefeito", t, 540, expr="smug", armL=40, elbL=-110, armR=40, elbR=-110).at(w(2, "lindo"), 0.2, expr="shock")
    sh(t, a, WALL, two(540, G - 170, 1.05))
    st.tag(w(2, "prefeito"), a, "A MÃE DO PREFEITO")
    st.scene(a)
    prop("esc", a, 540, G - 100, n=15.0, lindo=1.0).at(a, 0.8, "lin", n=60.0)
    put("prefeito", a, 540, expr="cry")
    sh(a, B1[2], WALL, two(540, G - 240, 0.95))
    st.pow(a + 0.1, B1[2], "FALTOU PAREDE!")
    sfx((t + 0.2, "ui_scratch", 0.7), (a, "ui_scratch", 0.8), (a + 0.2, "laugh_crowd", 0.7))

    # 3. I'm Beto; my mum raised me on her own, washing other people's clothes day and night
    t, a, b = at(3), at(3, "a"), at(3, "noite")
    st.scene(t)
    put("beto", t, 540, expr="sad")
    sh(t, a, WALL, cl(540, "beto", 1.5))
    st.lab(w(3, "beto"), a, "BETO", 540)
    st.scene(a)
    prop("varal", a, 540, G - 900, run=b)
    wash(a, b, 560)
    put("beto_crianca", a, 190, expr="smile", z=60)
    sh(a, b, "garden", two(500, G - 170, 1.0))
    st.tag(w(3, "lavando"), b, "LAVAVA ROUPA PROS OUTROS")
    st.scene(b)
    prop("varal", b, 540, G - 900, run=B1[3])
    wash(b, B1[3], 540, expr="teary")
    sh(b, B1[3], NIGHT, two(540, G - 60, 1.2))
    sfx((w(3, "beto"), "ui_pop", 0.4), (a, "cloth", 0.7), (a + 0.8, "cloth", 0.7), (a + 1.6, "cloth", 0.7), (b, "crickets", 0.6))

    # 4. and I was ashamed of her; I asked her to wait far from school, across the street
    t, a, b = at(4), at(4, 5), at(4, "do")
    st.scene(t)
    put("beto", t, 540, expr="worried", armR=150, elbR=150)
    sh(t, a, "escola", cl(540, "beto", 1.4))
    st.tag(w(4, "vergonha"), a, "EU TINHA VERGONHA DELA")
    st.scene(a)
    put("beto", a, 380, expr="angry", **GIVE)
    put("mae_beto", a, 780, expr="sad", flip=-1)
    sh(a, b, "escola", two(560, z=1.12))
    st.scene(b)
    put("mae_beto", b, 540, y=G + 20, expr="sad", armR=140, elbR=10, s=0.8)
    sh(b, B1[4], "avenida", two(540, G + 40, 1.0), two(540, G + 40, 1.15))
    st.pow(b, B1[4], "DO OUTRO LADO")
    sfx((t, "sad", 0.5), (b, "amb_street", 0.5))

    # 5. because Alfredo laughed at the hole in her shoe
    t, a, b = at(5), at(5, "ria"), at(5, "sapato")
    st.scene(t)
    put("alfredo", t, 540, expr="smug", armL=40, elbL=-110, armR=40, elbR=-110)
    sh(t, a, "escola", cl(540, "alfredo", 1.35))
    st.lab(w(5, "alfredo"), a, "ALFREDO", 540, n="alfredo")
    st.tag(w(5, "metido"), a, "O MAIS METIDO DA ESCOLA")
    st.scene(a)
    prop("sapato", a, 540, G - 180, 1.15, run=B1[5])
    sh(a, B1[5], "escola", (540, G - 260, 1.0), (560, G - 260, 1.25))
    st.pow(b, B1[5], "HAHAHA!")
    sfx((a, "whoosh", 0.4), (b, "laugh_crowd", 0.9))

    # 6. one day I shouted: "I wish I had another mum!" She only lowered her head and went on washing
    t, a, b = at(6), at(6, "ela"), at(6, "e")
    st.scene(t)
    put("beto", t, 540, expr="angry", armL=60, elbL=60, armR=60, elbR=60)
    k = at(6, 4)
    sh(t, a, WALL, two(540, z=1.35))
    st.bub("EU QUERIA TER|OUTRA MÃE!", k, a, 540, 440, who="beto")
    st.f.shake(k, 0.5, 16)
    st.scene(a)
    put("mae_beto", a, 540, expr="shock").at(w(6, "abaixou"), 0.4, "ease", expr="teary", looky=0.9, nod=14)
    sh(a, b, WALL, cl(540, "mae_beto", 1.4))
    st.scene(b)
    wash(b, B1[6], 540, expr="cry")
    prop("varal", b, 540, G - 900, run=B1[6])
    sh(b, B1[6], NIGHT, two(540, G - 40, 1.2))
    sfx((k, "boom", 0.6), (a, "sad", 0.8), (b, "cloth", 0.6))

    # 7. then Mother's Day came; I woke up and our wall was covered in writing, floor to ceiling
    t, a, b = at(7), at(7, "e"), at(7, "do")
    st.scene(t)
    prop("cama", t, 540)
    put("beto", t, 760, y=G - 100, z=300, expr="sad", **LYING).at(w(7, "acordei"), 0.25, "back", lean=0, y=G - 180, x=560, squash=1.0, expr="shock")
    sh(t, a, WALL, two(560, G - 80, 1.08))
    st.pow(w(7, "dia"), w(7, "eu"), "DIA DAS MÃES")
    st.scene(a)
    prop("esc", a, 540, G - 100, n=0.0).at(a, b - a, "lin", n=60.0)
    put("beto", a, 540, expr="shock", looky=-0.9)
    sh(a, b, WALL, two(540, G - 160, 1.1))
    st.scene(b)
    wall(b, 1.0)
    put("beto", b, 540, y=G + 30, expr="shock", looky=-0.9, s=0.8)
    sh(b, B1[7], WALL, (540, G - 250, 1.0), (540, G - 720, 0.92))
    st.tag(b, B1[7], "DO CHÃO ATÉ O TETO")
    sfx((w(7, "acordei"), "rise", 0.5), (a, "ui_scratch", 0.8), (a + 0.6, "ui_scratch", 0.8), (a + 1.2, "ui_scratch", 0.8), (b, "sparkle", 0.4))

    # 8. the first lie: "I've already eaten, son." And I remembered the nights with only one plate
    t, a = at(8), at(8, "e")
    st.scene(t)
    write("f1", w(8, 4) - 0.1, 0.9, s=1.1)
    put("beto", t, 540, expr="worried", looky=-0.9)
    sh(t, a, WALL, two(540, G - 190, 1.05))
    st.scene(a)
    prop("mesa", a, 500, s=1.0)
    p = put("beto", a, 300, expr="happy", hold=None, armR=60, elbR=110)
    for k in range(6):
        p.at(a + 0.25 * k, 0.12, nod=9 if k % 2 else -4)
    put("mae_beto", a, 800, expr="teary", flip=-1, looky=0.7, lookx=0.5)
    sh(a, B1[8], "kitchen_night", two(540, G - 10, 1.12))
    st.tag(w(8, "só"), B1[8], "SÓ TINHA UM PRATO")
    sfx((w(8, 4) - 0.1, "ui_scratch", 0.8), (a, "whoosh", 0.4), (a + 0.4, "plate", 0.5), (w(8, "um"), "sad", 0.6))

    # 9. the second: "I'm not cold." And I slept under the only blanket in the house
    t, a = at(9), at(9, "e")
    st.scene(t)
    write("f2", w(9, 2) - 0.1, 0.8, s=1.1)
    put("beto", t, 540, expr="sad", looky=-0.9)
    sh(t, a, WALL, two(540, G - 190, 1.05))
    st.scene(a)
    prop("cama", a, 450, s=0.95)
    put("beto", a, 640, y=G - 95, z=300, expr="smile", blink=1.0, s=0.95, **LYING)
    prop("manta", a, 560, G - 40)
    put("mae_beto", a, 900, expr="teary", flip=-1, shake=1.0, armL=35, elbL=110, armR=35, elbR=110, z=50)
    sh(a, B1[9], "parede_noite", two(560, G - 30, 1.02))
    st.tag(w(9, "único"), B1[9], "O ÚNICO COBERTOR")
    sfx((w(9, 2) - 0.1, "ui_scratch", 0.8), (a, "whoosh", 0.4), (a + 0.2, "crickets", 0.5), (w(9, "único"), "sad", 0.6))

    # 10. the third: "I'm crying because of the onion." We didn't even have an onion
    t, a = at(10), at(10, 8)
    st.scene(t)
    write("f3", w(10, 2) - 0.1, 1.3, s=0.95)
    put("beto", t, 540, expr="teary", looky=-0.9)
    sh(t, a, WALL, two(540, G - 190, 1.05))
    st.scene(a)
    prop("gel", a, 760)
    put("mae_beto", a, 340, expr="cry", armR=60, elbR=100)
    sh(a, B1[10], "kitchen_night", two(560, z=1.08), two(500, z=1.25))
    st.pow(w(10, "nem"), B1[10], "NEM TINHA CEBOLA.")
    sfx((w(10, 2) - 0.1, "ui_scratch", 0.8), (a, "whoosh", 0.4), (w(10, "nem"), "sad", 0.8))

    # 11. I read and cried; every lie of hers was to protect me
    t, a = at(11), at(11, "todas")
    st.scene(t)
    wall(t, 0.8, 4.0)
    put("beto", t, 540, expr="cry")
    sh(t, a, WALL, cl(540, "beto", 1.45), cl(540, "beto", 1.7))
    st.scene(a)
    wall(a, 0.9)
    prop("luz", a, 540, G - 520, 1.0, run=B1[11], a=0.8, z=-1000)
    put("beto", a, 540, expr="moved", looky=-0.7, **PRAY)
    fx(w(11, "proteger"), "hearts", B1[11] - w(11, "proteger"), x=540, y=G - 750, s=1.2)
    sh(a, B1[11], WALL, two(540, G - 220, 1.0), two(540, G - 220, 1.08))
    st.tag(w(11, "proteger"), B1[11], "ERA PRA ME PROTEGER")
    sfx((t, "sad", 0.6), (w(11, "proteger"), "sparkle", 0.6))

    # 12. then I saw the last one, tiny, behind the curtain; mum ran to cover it with her hand
    t, a = at(12), at(12, 10)
    b = at(12, "atrás")
    st.scene(t)
    wall(t, 0.5)
    prop("cort", t, 700, G - 900, run=b)
    put("beto", t, 270, expr="worried", lookx=0.9)
    sh(t, b, WALL, two(520, G - 140, 1.08))
    st.scene(b)
    prop("cort", b, 540, G - 900, 1.1, run=a).at(b + 0.15, 0.5, "ease", open=0.55)
    prop("f4", b, 390, G - 560, 0.26)
    sh(b, a, WALL, (500, G - 580, 1.35), (430, G - 570, 1.9))
    st.scene(a)
    prop("cort", a, 640, G - 900, run=B1[12], open=0.55)
    prop("f4", a, 495, G - 520, 0.26)
    put("beto", a, 190, expr="shock", lookx=0.8)
    p = put("mae_beto", a, 1150, expr="shock", flip=-1, z=50)
    p.walk(a, w(12, "tampar") - 0.05, 590, kind="run")
    p.at(w(12, "tampar") - 0.05, 0.2, armL=95, elbL=10, armR=95, elbR=10, expr="worried")
    sh(a, B1[12], WALL, two(520, G - 60, 1.12))
    st.pow(w(12, "tampar"), B1[12], "NÃO LÊ ESSA!")
    sfx((t, "rise", 0.5), (b + 0.15, "cloth", 0.8), (a, "step_wood", 0.7), (a + 0.3, "step_wood", 0.7), (a + 0.6, "step_wood", 0.7), (w(12, "tampar"), "thud", 0.6))

    # 13. but I read it: "you were born from my belly"
    t, a = at(13), at(13, "tava")
    k = w(13, 5) - 0.1
    st.scene(t)
    put("beto", t, 540, expr="shock")
    sh(t, a, WALL, cl(540, "beto", 1.6), cl(540, "beto", 2.0))
    st.scene(a)
    write("f4", k, 1.3, y=G - 700, s=1.12)
    st.f.props["f4"].at(k + 1.35, 0.3, under=1.0)
    st.f.shake(w(13, "barriga"), 0.5, 16)
    sh(a, B1[13], "parede_noite", (540, G - 620, 1.0), (540, G - 680, 1.12))
    sfx((t, "tick", 0.9), (t + 0.5, "tick", 0.9), (k, "ui_scratch", 0.9), (k + 0.6, "ui_scratch", 0.9), (w(13, "barriga"), "boom", 0.8))

    # 14. she told me everything: one rainy night she found a baby in a box at her door
    t, a, b = at(14), at(14, "numa"), at(14, "um")
    st.scene(t)
    put("mae_beto", t, 700, expr="cry", flip=-1).talk(t, a)
    put("beto", t, 350, expr="shock")
    sh(t, a, WALL, two(530, z=1.2))
    st.scene(a)
    prop("porta", a, 700, s=0.95, open=1.0)
    put("mae_beto", a, 700, expr="shock", looky=0.8, flip=-1)
    prop("bebe", a, 330, G + 40, 0.75, run=b)
    fx(a, "rain", b - a)
    sh(a, b, NIGHT, two(540, G - 40, 1.05))
    st.tag(a, b, "NUMA NOITE DE CHUVA")
    st.scene(b)
    prop("bebe", b, 540, G - 60, 1.6, run=B1[14])
    prop("luz", b, 540, G - 300, 0.7, run=B1[14])
    fx(b, "rain", B1[14] - b)
    sh(b, B1[14], NIGHT, (540, G - 260, 1.0), (530, G - 330, 1.35))
    st.pow(b + 0.3, B1[14], "ERA EU.")
    sfx((t, "sad", 0.6), (a, "whoosh", 0.7), (a + 0.1, "door_open", 0.6), (b + 0.3, "sparkle", 0.7))

    # 15. she had no money even for herself; everyone said: "don't keep him"
    t, a = at(15), at(15, "todo")
    st.scene(t)
    put("mae_beto", t, 540, expr="worried", hold=D.bebe_colo, armR=45, elbR=95)
    sh(t, a, "barraco", two(560, z=1.3))
    st.tag(w(15, "dinheiro"), a, "NEM PRA ELA TINHA")
    st.scene(a)
    for n, x in (("homem", 110), ("senhora", 330), ("diretora", 880)):
        put(n, a, x, expr="angry", flip=-1 if x > 540 else 1, armR=95, elbR=0, z=-40)
    put("mae_beto", a, 610, expr="teary", hold=D.bebe_colo, armR=45, elbR=95, z=40)
    sh(a, B1[15], "bairro", two(520, G - 60, 1.0))
    st.bub("NÃO FICA|COM ELE!", at(15, 10), B1[15], 480, 430, who="senhora")
    sfx((a, "whoosh", 0.4), (at(15, 10), "boom", 0.4))

    # 16. she could have chosen any life; and she chose to be my mum
    t, a = at(16), at(16, "e")
    st.scene(t)
    put("mae_beto", t, 540, expr="sad", hold=D.bebe_colo, armR=45, elbR=95, lookx=0.7, looky=-0.5)
    sh(t, a, "largo_tarde", two(560, G - 80, 1.1))
    st.tag(w(16, "qualquer"), a, "QUALQUER VIDA")
    st.scene(a)
    prop("luz", a, 560, G - 420, 1.0, run=B1[16])
    put("mae_beto", a, 540, expr="moved", hold=D.bebe_colo, armR=45, elbR=95)
    fx(a + 0.2, "hearts", B1[16] - a - 0.2, x=560, y=G - 720, s=1.4)
    fx(a, "sparkle", 1.4, x=560, y=G - 420, s=2.2)
    sh(a, B1[16], "luz", two(560, z=1.2), two(560, z=1.5))
    st.pow(w(16, "minha"), B1[16], "SER A MINHA MÃE")
    sfx((a, "sparkle", 0.8))

    # 17. I took a pencil and wrote my own biggest lie on the wall: "I wish I had another mum"
    t, a, b = at(17), at(17, "a"), at(17, 12)
    st.scene(t)
    put("beto", t, 540, expr="moved", hold=lapis, armR=100, elbR=45)
    sh(t, a, WALL, two(560, G - 30, 1.35))
    st.tag(t + 0.1, a, "PEGUEI UM LÁPIS")
    st.scene(a)
    write("f5", b, 1.3, y=G - 850, s=1.15)
    put("beto", a, 250, expr="teary", hold=lapis, armR=140, elbR=10, looky=-0.8)
    put("mae_beto", a, 820, expr="worried", flip=-1, looky=-0.8).at(b + 1.0, 0.3, expr="moved")
    sh(a, b, WALL, two(540, G - 200, 1.0))
    st.pow(w(17, "maior"), b, "A MINHA MAIOR MENTIRA")
    sh(b, B1[17], WALL, two(540, G - 200, 1.04), two(540, G - 220, 1.1))
    st.f.props["f5"].at(b + 1.35, 0.25, under=1.0)
    sfx((t, "pop", 0.4), (b, "ui_scratch", 0.9), (b + 0.6, "ui_scratch", 0.9), (b + 1.35, "ding", 0.7))

    # 18. the next day I walked into school holding her hand; and Alfredo ran to hug his own mum
    t, a = at(18), at(18, 12)
    st.scene(t)
    put("beto", t, 330, expr="joy", armR=42, elbR=0, z=50).walk(t, a, 420)
    put("mae_beto", t, 590, expr="joy", armL=30, elbL=0, z=50).walk(t, a, 680)
    for n, x in (("e1", 60), ("e2", 960)):
        put(n, t, x, expr="joy", s=0.85, z=-90, flip=-1 if x > 540 else 1, **UP)
    sh(t, a, "escola", two(550, G - 10, 1.08))
    st.tag(w(18, "mãos"), a, "DE MÃOS DADAS")
    st.scene(a)
    put("mae_alf", a, 790, expr="joy", flip=-1, **HUG)
    p = put("alfredo", a, -60, expr="cry", z=30)
    p.walk(a, w(18, "abraçar"), 520, kind="run")
    p.at(w(18, "abraçar"), 0.2, **HUG)
    fx(w(18, "abraçar"), "hearts", B1[18] - w(18, "abraçar"), x=670, y=G - 800, s=1.3)
    sh(a, B1[18], "escola", two(540, G - 20, 1.02))
    st.tag(w(18, "abraçar"), B1[18], "ATÉ O ALFREDO")
    sfx((t + 0.2, "applause", 0.5), (a, "step_concrete", 0.7), (a + 0.35, "step_concrete", 0.7), (w(18, "abraçar"), "sparkle", 0.7))

    # 19. and you, which lie did your mum tell you?
    t, a = at(19), at(19, "comenta")
    st.scene(t)
    wall(t, 0.8)
    put("beto", t, 400, expr="smile", **GIVE)
    put("mae_beto", t, 760, expr="worried", flip=-1, armR=150, elbR=150)
    sh(t, a, WALL, two(550, G - 100, 1.08))
    st.scene(a)
    wall(a, 0.9)
    prop("luz", a, 540, G - 450, 1.0, run=st.end, a=0.7, z=-1000)
    put("mae_beto", a, 660, expr="joy", flip=-1, z=-10, **HUG)
    put("beto", a, 430, expr="joy", z=20, **HUG)
    fx(a, "hearts", 2.0, x=540, y=G - 750, s=1.4)
    fx(a + 2.0, "hearts", 2.0, x=540, y=G - 750, s=1.4)
    sh(a, st.end, WALL, two(540, G - 60, 1.1))
    sfx((t, "ui_question", 0.6), (a, "applause", 0.5))
    st.ending("QUE MENTIRA ELA CONTOU?")
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((3,), "soft"), ((12,), "dark"), ((14,), "soft"), ((18,), "light")])
