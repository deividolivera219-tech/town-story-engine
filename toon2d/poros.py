"""Why a pore can't open or close, and the 4-step kit that empties it. Drawn full screen, no characters: each scene is a
function of the clock, laid over an empty film. python -m toon2d.poros [--check]"""
import math

import skia

from . import poros_art as P
from .datas import S, Stage, run

S.SCENES["poros_vazio"] = lambda c: None
V, AM, VM, AZ, BR = P.VERDE, P.AMARELO, P.VERM, P.AZUL, 0xFFFFFF
LONGE = (540, 985, 1.16)                                                  # the nose, whole: first and last picture


def vai(t, t0, t1, a=0.0, b=1.0):
    return a + (b - a) * P.suave((t - t0) / (t1 - t0))


def build():
    st = Stage("poros", {})
    f, w = st.f, st.w
    st.end = f.duration = round(st.black * 30) / 30                       # no ending card: it loops into the first picture
    f.shot(0, st.end, "poros_vazio", (540, 960, 1))
    sfx = st.sfx

    def cena(t0, t1, cam0, cam1, fn, bolas=True):
        def d(c, t):
            u = P.suave((t - t0) / (t1 - t0))
            b = max(0.0, 1 - (t - t0) / 0.16) if t0 > 0 else 0.0          # blurred whip on every cut
            if b:
                c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(60 * b, 6 * b)))
            c.save()
            x, y, z = (p + (q - p) * u for p, q in zip(cam0, cam1))
            P.olha(c, x, y, z * (1 + 0.07 * b))
            fn(c, t)
            c.restore()
            if bolas:
                P.bolhas(c, t)
            if b:
                c.restore()
        f.overlay(t0, t1, d)
        n = int((t1 - t0) / 3.0) + 1
        st.cuts += [(t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n) for k in range(n)]

    tags = []

    def tag(t0, t1, txt, y=450, x=540, cor=V, som="ui_pop", **kw):
        tags.append((t0, t1, lambda c, t: P.etiqueta(c, txt, x, y, t - t0, cor, **kw)))
        sfx((t0, som, 0.6))

    def rosto(c, t, **kw):
        P.nariz(c, **kw)

    def card(t0, t1, arq, rot, lado=880, verde=False, y=1060):
        cena(t0, t1, (540, 960, 1.0), (540, 975, 1.07), lambda c, t: (P.vitrine(c, t, verde), P.foto(
            c, arq, 540, y + 7 * math.sin(2.2 * t), lado, rot * (1 - 0.6 * P.suave((t - t0) / 1.2)), 0.55 + 0.45 * P.solta((t - t0) / 0.35))), bolas=False)
        sfx((t0, "whoosh", 0.6), (t0 + 0.12, "pop", 0.7))

    # 0. the nose; an ice cube slides over it and nothing happens
    def parte0(ini):
        a, b = w(0, "abrem"), w(0, "eles")
        fim = w(1) - 0.1
        gx = lambda t: 150 + vai(t, 0, b, 0, 1150)
        cena(0, a - 0.05, LONGE, (540, 1020, 1.35), lambda c, t: (rosto(c, t), P.gelo(c, gx(t), 800 + 0.16 * gx(t), 0.95, 20 * t)))
        cena(a - 0.05, b, (560, 1030, 1.7), (540, 1040, 1.9), lambda c, t: (rosto(c, t), P.gelo(c, gx(t), 800 + 0.16 * gx(t), 0.95, 20 * t)))
        cena(b, fim, (540, 1040, 1.45), (540, 1040, 2.1), rosto)
        tag(a, fim, "abre?", x=340, cor=BR, marca="x", rot=-4)
        tag(w(0, "fecham"), fim, "fecha?", x=740, cor=BR, marca="x", rot=4)
        tag(w(0, "músculo"), fim, "sem músculo", y=580, cor=VM, marca="x", som="ui_error", s=1.15)
        sfx((0.1, "whoosh", 0.5), (b, "whoosh", 0.5))
        return fim

    # 1. the pore is a little tube: it fills up and stretches
    def parte1(ini):
        a, e, s, fim = ini, w(1, "enche"), w(1, "estica"), w(2) - 0.06
        cheio = lambda t: vai(t, e - 0.1, s, 0, 1)
        largo = lambda t: 0.72 + vai(t, s - 0.1, s + 0.5, 0, 0.5)
        tubo = lambda c, t: P.corte(c, t, cheio(t), largo(t))
        cena(a, w(1, "e") - 0.05, (540, 1150, 0.92), (540, 1080, 1.1), tubo)
        cena(w(1, "e") - 0.05, s - 0.1, (540, 1150, 1.3), (540, 1120, 1.22), tubo)
        cena(s - 0.1, fim, (540, 1080, 1.05), (540, 1080, 1.12), tubo)
        tag(w(1, "tubinho"), w(1, "e") - 0.05, "poro = tubinho")
        tag(w(1, "óleo"), s - 0.1, "enche de óleo", cor=AM)
        tag(s, fim, "estica!", s=1.2)
        sfx((a, "whoosh", 0.6), (e, "rise", 0.5), (s, "boing", 0.6))
        return fim

    # 2. the black dot is that same oil, darkened by the air
    def parte2(ini):
        a, e, s, fim = ini, w(2, "escureceu"), w(2, "isso"), w(3) - 0.06
        esc = lambda c, t, e=e: P.corte(c, t, 1, 1.22, vai(t, e, e + 1.1))
        cena(a, w(2, "não") - 0.05, (540, 1040, 2.2), (540, 1040, 2.5), rosto)
        cena(w(2, "não") - 0.05, e - 0.1, (540, 1060, 1.1), (540, 1020, 1.25), esc)
        cena(e - 0.1, s - 0.05, (540, 980, 1.5), (540, 960, 1.75), esc)
        cena(s - 0.05, fim, (540, 1000, 1.35), (540, 1080, 1.1), esc)
        tag(w(2, "sujeira"), e - 0.1, "sujeira?", cor=VM, marca="x", som="ui_error")
        tag(w(2, "ar"), s - 0.05, "óleo + ar = preto", cor=AM)
        tag(w(2, "cravo"), fim, "CRAVO", s=1.5, som="ding")
        sfx((a, "whoosh", 0.5), (e, "powerdown", 0.5))
        return fim

    # 3. "hot water opens it, cold water closes it"
    def parte3(ini):
        a, m, fim = ini, w(3, "e") - 0.03, w(4) - 0.06
        cena(a, m, (540, 1000, 1.3), (540, 1030, 1.5), lambda c, t: (rosto(c, t), P.vapor(c, 540, 1350, t)))
        cena(m, fim, (540, 1030, 1.5), (540, 1010, 1.35), rosto)
        f.overlay(m, fim, lambda c, t: P.chuva(c, t))
        tag(w(3, "quente"), fim, "quente abre?", x=330, cor=VM, rot=-4, s=0.92)
        tag(w(3, "gelada"), fim, "gelada fecha?", x=750, y=560, cor=AZ, rot=4, s=0.92)
        sfx((a, "puf", 0.6), (m, "whoosh", 0.5))
        return fim

    # 4. steam only softens the oil, ice only tightens the skin for minutes
    def parte4(ini):
        a, g, d, fim = ini, w(4, "e") - 0.05, w(4, "depois") - 0.05, w(5) - 0.05
        cena(a, g, (540, 1080, 1.0), (540, 1060, 1.2),
             lambda c, t: (P.corte(c, t, 1, 1.1, 1, vai(t, w(4, "vapor"), w(4, "óleo"))), P.vapor(c, 540, 830, t)))
        cena(g, d, (540, 990, 1.15), (540, 980, 1.05),
             lambda c, t: (P.corte(c, t, 1, 1.1 - vai(t, w(4, "gelo"), w(4, "estica"), 0, 0.16), 1, frio=vai(t, w(4, "gelo"), w(4, "estica"))),
                           P.gelo(c, 540 - vai(t, g, w(4, "gelo") + 0.3, 700, 215), 722, 0.75, 8)))
        cena(d, fim, (540, 1060, 1.05), (540, 1060, 1.12),
             lambda c, t: (P.corte(c, t, 1, vai(t, d, d + 0.5, 0.94, 1.1), 1, frio=vai(t, d, d + 0.5, 1, 0))))
        tag(w(4, "amolece"), g, "só amolece", cor=AM)
        tag(w(4, "estica"), d, "só uns minutos", cor=AZ)
        m = w(4, "minutos")
        f.overlay(m - 0.5, d, lambda c, t: P.relogio(c, 850, 610, vai(t, m - 0.4, d - 0.05, 1, 15), P.solta((t - m + 0.5) / 0.25)))
        tag(w(4, "tudo"), fim, "TUDO IGUAL", cor=VM, s=1.35, som="thud")
        sfx((a, "puf", 0.6), (w(4, "gelo"), "ding", 0.5), (d, "whoosh", 0.5))
        return fim

    # 5. like a backpack: stuffed = wide open, empty = flat
    def parte5(ini):
        a, k, v, fim = ini, w(5, "cheia"), w(5, "vazia"), w(6) - 0.1
        boca = lambda t: P.solta((t - k) / 0.45) if t < v else 1 - P.suave((t - v) / 0.35)
        bag = lambda c, t: P.mochila(c, t, max(0.0, boca(t)) if t > k else 0.0)
        cena(a, k, (540, 1180, 1.25), (540, 1150, 1.15), bag)
        cena(k, v, (540, 1020, 1.0), (540, 1020, 1.08), bag)
        cena(v, fim, (540, 1060, 1.1), (540, 1160, 1.2), bag)
        tag(w(5, "cima"), v, "cheia = aberta", cor=AM)
        tag(w(5, "quase"), fim, "vazia = some", cor=BR)
        sfx((a, "whoosh", 0.6), (k, "boing", 0.7), (v, "deflate", 0.7))
        return fim

    # 6. so: don't close it, empty it
    def parte6(ini):
        a, z, fim = ini, w(6, "esvaziar"), w(7) - 0.05
        i = z - 0.15
        cena(a, i, (540, 1080, 1.05), (540, 1060, 1.2), lambda c, t: P.corte(c, t, 1, 1.15, 1))
        cena(i, fim, (540, 940, 0.95), (540, 980, 1.0),
             lambda c, t: P.corte(c, t, vai(t, z, z + 0.7, 1, 0.04), vai(t, z, z + 0.8, 1.15, 0.72), 1 - vai(t, z, z + 0.3), saida=(t - z) / 1.0))
        tag(w(6, "fechar"), i, "fechar", cor=VM, marca="x", som="ui_error", s=1.15)
        tag(z, fim, "esvaziar", marca="v", s=1.3, som="ding")
        sfx((a, "whoosh", 0.5), (z, "pop", 0.9), (z + 0.1, "rise", 0.5))
        return fim

    # 7. salicylic acid mixes with the oil and takes it out
    def parte7(ini):
        a, e, n, l, fim = ini, w(7, "ele"), w(7, "então"), w(7, "limpa"), w(8) - 0.06
        gota = lambda t: vai(t, w(7, "ácido"), w(7, "salicílico") + 0.5)
        mist = lambda t: vai(t, w(7, "mistura"), n)
        ac = lambda c, t: P.corte(c, t, 1 - 0.97 * vai(t, w(7, "entra"), l + 0.5), 1.15 - vai(t, l, l + 0.7, 0, 0.43), 1 - vai(t, n, l), mist(t), gota(t))
        cena(a, e - 0.05, (540, 1020, 1.25), (540, 1080, 1.05), ac)
        cena(e - 0.05, n - 0.05, (540, 1080, 1.45), (540, 1120, 1.3), ac)
        cena(n - 0.05, l - 0.1, (540, 1020, 1.25), (540, 1080, 1.15), ac)
        cena(l - 0.1, fim, (540, 1080, 1.0), (540, 1080, 1.08), ac)
        tag(w(7, "ácido"), e - 0.05, "ácido salicílico", s=1.1)
        tag(w(7, "mistura"), n - 0.05, "mistura com o óleo", cor=AM)
        tag(w(7, "dentro"), fim, "limpinho", marca="v", s=1.3, som="sparkle")
        sfx((a, "whoosh", 0.5), (w(7, "entra"), "rise", 0.5))
        return fim

    # 8-9. the kit, then one photo per step
    def parte8(ini):
        a, fim = ini, w(9) - 0.05
        card(a, fim, "kit.png", -4)
        tag(w(8, "quatro"), fim, "4 PASSOS", s=1.3)
        ps = [fim, w(9, "esfoliante") - 0.15, w(9, "sérum") - 0.15, w(9, "gel") - 0.3, w(10) - 0.05]
        for k, (nome, key, cor) in enumerate((("limpa", "limpa", V), ("tira células mortas", "células", V), ("segura a oleosidade", "segurar", V), ("finaliza leve", "finaliza", V))):
            card(ps[k], ps[k + 1], "passo%d.png" % (k + 1), 4 if k % 2 else -4)
            tag(w(9, key), ps[k + 1], nome, y=440, cor=cor, marca="v")
        return ps[-1]

    # 10. by day, sunscreen
    def parte9(ini):
        a, m, fim = ini, w(10, "porque") - 0.05, w(11) - 0.05
        sl = lambda c, t: P.sol(c, 815, vai(t, a, a + 0.5, 300, 640), t, 0.95)
        for t0, t1, c0, c1 in ((a, m, LONGE, (540, 1000, 1.25)), (m, fim, (540, 1040, 1.5), (540, 1030, 1.4))):
            cena(t0, t1, c0, c1, lambda c, t: rosto(c, t, sujo=0.35))
        f.overlay(a, fim, sl)
        tag(w(10, "protetor"), m, "protetor solar", x=400, cor=AM)
        tag(w(10, "ácido"), fim, "ácido + sol", x=370, cor=VM, marca="x", som="ui_error")
        sfx((a, "sparkle", 0.6))
        return fim

    # 11. squeezing: never
    def parte10(ini):
        a, n, fim = ini, w(11, "você") - 0.05, w(12) - 0.03
        ap = lambda t: vai(t, a, a + 0.35) * (0.88 + 0.12 * math.sin(16 * t))
        cena(a, n, (540, 1040, 1.0), (540, 1040, 1.2), lambda c, t: rosto(c, t, aperta=ap(t), medo=1))
        cena(n, fim, (540, 1050, 1.22), (540, 1050, 1.1), lambda c, t: rosto(c, t, aperta=ap(t), medo=1))
        f.overlay(n, n + 0.35, lambda c, t: c.drawPaint(P.fill(VM, int(130 * (1 - (t - n) / 0.35)))))
        tag(w(11, "nunca"), n, "espremer", cor=VM, marca="x", som="ui_error", s=1.25)
        tag(w(11, "machuca"), fim, "machuca", x=320, cor=VM)
        tag(w(11, "marca"), fim, "deixa marca", x=720, cor=BR)
        sfx((a, "boing", 0.6), (n, "thud", 0.7))
        return fim

    # 12. the price, the orange cart
    def parte11(ini):
        a, m, fim = ini, w(12, "tá") - 0.05, w(13) - 0.05
        card(a, w(12, "que"), "kit.png", 4, verde=True)
        card(w(12, "que"), m, "kit.png", -4, 920, verde=True)
        card(m, fim, "kit.png", 3, 780, verde=True, y=980)
        tag(w(12, "quatro"), m, "4 produtos", cor=AM, s=1.2, som="coin")
        tag(w(12, "carrinho"), fim, "carrinho laranja", cor=0xFF922B, s=1.15, som="ding")
        f.overlay(m, fim, lambda c, t: P.seta(c, (t - m) / 0.45, t))
        return fim

    # 13. the nose again, ice coming back: ends exactly as it starts
    def parte12(ini):
        a, m, fim = ini, w(13, "porque") - 0.05, st.end
        cena(a, m, (540, 1040, 1.9), (540, 1020, 1.5), lambda c, t: rosto(c, t, sujo=vai(t, a, a + 0.9, 1, 0.1)))
        cena(m, fim, (540, 1020, 1.35), LONGE,
             lambda c, t: (rosto(c, t, sujo=vai(t, m, m + 0.8, 0.1, 1)), P.gelo(c, vai(t, m, fim, -200, 150), 824, 0.95, 20 * (t - fim))))
        tag(w(13, "esvazia"), w(13, "tenta"), "esvazia", marca="v", s=1.25, som="ding")
        tag(w(13, "fechar"), m, "fechar", cor=VM, marca="x", som="ui_error", s=1.15)
        sfx((a, "whoosh", 0.6), (m, "whoosh", 0.5))
        return fim

    t = 0.0                                                               # one function per scene: each keeps its own times
    for p in (parte0, parte1, parte2, parte3, parte4, parte5, parte6, parte7, parte8, parte9, parte10, parte11, parte12):
        t = p(t)

    for x in tags:                                                        # chips and captions go over every scene
        f.overlay(*x)
    st.captions, gs = (lambda: None), []
    for ln in st.ln:
        cur = []
        for x in ln["words"]:
            cur.append((x[0].strip(".,!?:").upper(), x[1]))
            if len(cur) == 3 or x[0][-1] in ".,!?:":
                gs.append(cur)
                cur = []
    gs[0][0] = (gs[0][0][0], 0.0)                                         # a caption from the very first picture
    for g, prox in zip(gs, gs[1:] + [[("", st.end)]]):
        f.overlay(g[0][1], prox[0][1], lambda c, t, g=g: P.legenda(
            c, [x[0] for x in g], max(k for k, x in enumerate(g) if x[1] <= t), t - max(x[1] for x in g if x[1] <= t)))
    return st


if __name__ == "__main__":
    run(build, [((0,), "light"), ((6,), "epic"), ((8,), "light")])
