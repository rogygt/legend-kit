"""The turtle that carries an island, and the morning around her. Same rules as kit/cast.py: a pose goes in, a finished paper drawing (SVG text) comes out.
bust(...)  head and neck for close-ups     turtle(...)  the whole animal with the island on her back, (0, 0) is the middle of the island at the water line     both look left"""
from kit.pen import *
from kit.cast import person, hull, PERSON_BOX

# ================================================================ colors: honey green skin, amber shell, moss, golden morning
SKIN, SHAD, LITE, CREAM = '#9cbf52', '#4c7a3a', '#d3e486', '#f8e6ae'
SHELL, SHELLD, SHELLL = '#c57f3e', '#74402a', '#f0bd68'
MOSS, MOSSD, MOSSL = '#4f9149', '#256040', '#a5d160'
SAND, SANDD = '#f9dda0', '#d9a765'
CORAL = '#ff7d5c'
rd = lambda x, n=2: round(x, n)


# ================================================================ the head. (0, 0) is its middle, about 540 wide and 460 high
def _outline(m):
    j = 58 * m; return curve([(44, -262), (-84, -262), (-190, -222), (-252, -146), (-280, -50), (-300, 36), (-282, 100 + j * .5), (-206, 160 + j), (-72, 194 + j), (62, 184 + j * .85), (174, 126 + j * .45), (236, 36), (250, -72), (212, -176), (138, -242)], True)
def _plate(x, y, a, b, w, n=6, seed=0):
    rnd = random.Random(seed + int(x * 3 + y)); return curve([(x + a * math.cos(q) * math.cos(w) * k - b * math.sin(q) * math.sin(w) * k, y + a * math.cos(q) * math.sin(w) * k + b * math.sin(q) * math.cos(w) * k) for q, k in [(math.tau * i / n, rnd.uniform(.88, 1.1)) for i in range(n)]], True, .34)
def _plates(L, o=.55): return ''.join(f'<path d="{_plate(*p)}" fill="{SHAD}" opacity="{o}"/>' + line(_plate(p[0] - 3, p[1] - 4, p[2] * .72, p[3] * .66, *p[4:]), LITE, 3.4, .42) for p in L)
def _ell(x, y, a, b): return f'M{f1(x - a)},{f1(y)}a{f1(a)},{f1(b)} 0 1,0 {f1(2 * a)},0a{f1(a)},{f1(b)} 0 1,0 {f1(-2 * a)},0Z'          # a true ellipse, oval() has only 30 corners
def _eye(X, Y, A, B, inner, lid, low, brow, soft, gaze, happy):
    """inner: -1 the nose is on the left of this eye, 1 on the right"""
    e = _ell(X, Y, A, B); gx, gy = X + .34 * A * gaze[0], Y + .30 * B * gaze[1]; R = .70 * A; p = lerp(.34, .52, soft) * A
    o = shape(e, '#fffaf0') + f'<ellipse cx="{f1(gx)}" cy="{f1(gy)}" rx="{f1(R)}" ry="{f1(R * B / A * .94)}" fill="url(#honey)" stroke="{INK}" stroke-width="4.5"/><ellipse cx="{f1(gx)}" cy="{f1(gy)}" rx="{f1(p)}" ry="{f1(p * B / A)}" fill="{INK}"/>'
    o += f'<ellipse cx="{f1(gx - .30 * A)}" cy="{f1(gy - .34 * B)}" rx="{f1((.17 + .06 * soft) * A)}" ry="{f1((.18 + .06 * soft) * B)}" fill="#fffdf2"/><circle cx="{f1(gx + .26 * A)}" cy="{f1(gy + .32 * B)}" r="{f1((.07 + .05 * soft) * A)}" fill="#fffdf2" opacity=".9"/>' + line(oval(X, Y - 4, A + 3, B + 3), '#7a4a2a', 16, .34, 'filter="url(#b8)"')
    if lid > .93: return f'<ellipse cx="{X}" cy="{Y}" rx="{A}" ry="{B}" fill="{LITE}" opacity=".50" filter="url(#b8)"/>' + (line(f'M{X - A},{Y + 14}Q{X},{f1(Y - B * .86)} {X + A},{Y + 14}', INK, 11) if happy > .5 else line(f'M{X - A},{Y + 6}Q{X},{f1(Y + B * .72)} {X + A},{Y + 6}', INK, 11) + ''.join(line(f'M{f1(X + k * A)},{f1(Y + B * (.40 - .30 * k * k))}l{f1(k * 16)},18', INK, 6) for k in (-.6, 0, .6))) + line(f'M{f1(X - A * .7)},{f1(Y - B * .5)}Q{X},{f1(Y - B * .86)} {f1(X + A * .7)},{f1(Y - B * .5)}', INK, 4, .35)
    y = lerp(Y - B - 12, Y + B * .42, lid); s = -.44 * B * brow * inner; l, r = y - s, y + s                       # sad: the outer end hangs down
    if lid > .02: d = f'M{X - A * 1.4:.1f},{Y - 2 * B:.1f}L{X + A * 1.4:.1f},{Y - 2 * B:.1f}L{X + A * 1.4:.1f},{f1(r + 8)}Q{X},{f1(y - 22 + 40 * lid)} {X - A * 1.4:.1f},{f1(l + 8)}Z'; o += shape(d, 'url(#lid)', 6.5)
    if low > .02: z = lerp(Y + B + 10, Y + .18 * B, low); o += shape(f'M{X - A * 1.4:.1f},{Y + 2 * B:.1f}L{X + A * 1.4:.1f},{Y + 2 * B:.1f}L{X + A * 1.4:.1f},{f1(z + 12)}Q{X},{f1(z - 34 * low)} {X - A * 1.4:.1f},{f1(z + 12)}Z', SKIN, 6)
    return f'<ellipse cx="{X}" cy="{Y}" rx="{A + 20}" ry="{B + 20}" fill="{SHAD}" opacity=".40" filter="url(#b8)"/>' + inside(e, o) + shape(e, 'none', 7)
def _tuft(X, Y, w, turn, seed):
    """a brow made of moss"""
    rnd = random.Random(seed); n = 6; P = [(-w, 10, 1)] + [(-w + 2 * w * (i + .5) / n, -(20 + 17 * math.sin(math.pi * (i + .5) / n)) - rnd.uniform(0, 9)) for i in range(n)] + [(w, 12, 1), (w * .45, 15), (0, 7), (-w * .5, 13)]; d = curve(P, True, 1.)
    return group(shape(d, MOSS, 5.5) + inside(d, f'<path d="M{-w - 9},24L{w + 9},24L{w + 9},0Q0,-9 {-w - 9},2Z" fill="{MOSSD}" opacity=".65"/>' + ''.join(line(f'M{f1(-w * .8 + 1.6 * w * i / 7)},{-6 - 5 * (i % 2)}q3,-9 9,-10', MOSSL, 4, .9) for i in range(8))), X, Y, turn)
def _sprout(up, sway):
    """one little flower on her head. up -1: hangs down, 1: stands and blooms"""
    k = (up + 1) / 2; a = math.radians(lerp(128, 4, k)); x, y = 22., -236.; P = [(x, y)]; H = []
    for i in range(9): h = -.25 + (a + .25) * ((i + 1) / 9) ** (1.1 - .3 * k) + sway * .02 * i; x += 14.5 * math.sin(h); y -= 14.5 * math.cos(h); P.append((x, y)); H.append(h)
    o = line(curve(P), INK, 15) + line(curve(P), '#5fa04a', 7.5)
    for i, q in ((3, -1), (5, 1)):
        h = math.degrees(H[i]) + q * lerp(98, 58, k); L = curve([(0, 0, 1), (-13, -24), (0, -56, 1), (13, -24)], True); o += group(shape(L, MOSSL, 5) + line('M0,-4V-44', MOSSD, 3, .8), *P[i], h)
    b = clamp((up + .25) / 1.05); f = ''.join(group(shape(oval(0, -14 - 18 * b, 7 + 8.5 * b, 14 + 11 * b), CORAL if i % 2 else '#ff936c', 5), turn=q) for i, q in enumerate([lerp(8, 72, b) * (j - 2) for j in range(5)])) + (shape(oval(0, 0, 13.5, 13), '#ffd45c', 4.6) if b > .3 else shape(oval(0, 2, 11, 10), MOSS, 4.6)); return o + group(f, x, y, math.degrees(H[-1]))
INKW = 6.8
def _head(mouth=0., smile=0., brow=0., up=0., lid=.22, low=0., soft=.5, gaze=(0, 0), happy=0., tear=0., sprout=-.4, sway=0.):
    """mouth 0 to 1   smile -1 to 1   brow -1 angry, 1 sad   up: brows raised   lid / low: upper and lower eyelid 0 to 1   soft: size of the pupils   happy 1: closed eyes bend up   tear 0 to 1   sprout: her flower, -1 hangs, 1 blooms"""
    m = mouth; s = 24 * smile; d = _outline(m); U = [(-288, 98 - 1.1 * s, 1), (-236, 112 - .1 * s), (-186, 122), (-156, 142, 1), (-122, 118), (-34, 112 + .7 * s), (62, 102 + .1 * s), (142, 92 - 2.4 * s, 1)]; D = [(*U[0][:2], 1)] + [(p[0] * .96, p[1] + 84 * m * w) for p, w in zip(U[1:-1], (.62, .9, 1., 1.06, 1.06, .72))] + [U[-1]]
    o = shape(d, 'url(#skin)')
    o += _plates(((-52, -152, 24, 40, .05, 6), (-46, -236, 62, 28, .05, 6), (82, -240, 56, 27, .25, 6), (176, -186, 40, 34, .9, 6), (216, -98, 26, 44, 0, 6), (200, 0, 36, 40, .3, 6), (152, 60, 22, 18, -.3, 6), (-262, -44, 14, 28, .1, 5), (-222, -188, 34, 20, -.8, 6)), .62)
    o += line(d, SHAD, 74, .50, 'filter="url(#b16)"') + line('M-236,-150C-196,-226 -90,-252 40,-246', '#fff3a8', 24, .55, 'filter="url(#b8)"')
    # jaw and lips in cream
    cr = curve(U) + f'L330,{f1(96 - 1.6 * s)}L330,420L-420,420L-420,84Z'; o += shape(cr, CREAM) + line(curve([(-300, 170 + 58 * m), (-150, 196 + 58 * m), (30, 196 + 52 * m), (180, 120 + 26 * m), (250, 10)]), '#c98f58', 44, .50, 'filter="url(#b16)"') + ''.join(line(f'M{x},{y + 58 * m:.0f}q{a},{b} {a * 2 + 4},{b * .5:.0f}', '#a8743f', 3.4, .5) for x, y, a, b in ((-196, 156, 16, 10), (-66, 176, 20, 8), (44, 162, 17, 5)))
    o += line(curve([(p[0], p[1] - 13) for p in U[:-1]] + [(134, 80 - 2.3 * s)]), LITE, 11, .75, 'filter="url(#b3)"')
    bk = curve([(-320, 62 - .5 * s, 1), (-262, 66), (-206, 56), (-160, 64), (-112, 58), (-66, 74), (-34, 112 + .7 * s, 1)]) + curve(U[5::-1], start=False).replace('M', 'L', 1) + 'L-330,96Z'; o += f'<path d="{bk}" fill="url(#beak)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>' + line('M-270,82Q-214,70 -168,84 M-150,84Q-112,74 -60,94', '#fff6cf', 6, .7) + line('M-157,78V122', '#a8743f', 4, .55)
    o = inside(d, o)
    if m > .05: h = curve(U) + curve(D[::-1], start=False).replace('M', 'L', 1) + 'Z'; o += shape(h, '#6a1c30', 6.5) + inside(h, f'<ellipse cx="-70" cy="{f1(150 + 74 * m)}" rx="112" ry="{f1(16 + 26 * m)}" fill="#ee7f78"/>' + line(f'M-120,{f1(146 + 62 * m)}Q-70,{f1(156 + 66 * m)} -20,{f1(146 + 60 * m)}', '#b94a58', 4.5, .7) + line(curve(U), INK, 26, .28))
    o += inside(d, line(curve(U), INK, 7.5)) + line(curve([(124, 70 - 2.3 * s), (147, 88 - 2.4 * s), (152, 116 - 2.2 * s)]), INK, 5.5, .8) + (f'<ellipse cx="172" cy="16" rx="40" ry="26" fill="{CORAL}" opacity="{.42 * max(smile, 0):.2f}" filter="url(#b8)"/><ellipse cx="-256" cy="34" rx="22" ry="20" fill="{CORAL}" opacity="{.42 * max(smile, 0):.2f}" filter="url(#b8)"/>' if smile > .05 else '')
    o += shape(oval(-194, 30, 9.5, 6.5, 24), INK) + shape(oval(-130, 30, 10, 6.5, -20), INK) + line('M-212,20q18,-16 34,-2 M-148,18q18,-13 34,4', INK, 4, .5)
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SHAD}" opacity=".55"/>' for x, y, r in ((-30, 62, 5), (-8, 78, 4), (14, 60, 5.5), (-262, 30, 4), (34, 82, 3.6)))
    # outline, then eyes, bags, brows
    o += shape(d, 'none', INKW) + line('M-20,34Q62,66 146,18 M8,58Q66,78 120,54', INK, 4.4, .34) + line('M-222,6Q-164,26 -110,4', INK, 4.2, .34)
    o += _eye(-160, -88, 62, 84, 1, lid, low, brow, soft, gaze, happy) + _eye(62, -80, 90, 98, -1, lid, low, brow, soft, gaze, happy)
    if tear > 0: ty = 34 + 66 * tear; q = min(1, .45 + tear); o += group(shape('M0,-34C-22,-2 -24,24 0,26C24,24 22,-2 0,-34Z', '#d3f3ff', 5) + line('M-8,6q0,10 8,11', '#ffffff', 4.5), 108, ty, 0, q)
    o += _tuft(-166, f_(-196 - 20 * up + 6 * abs(brow)), 58, 3 - 17 * brow, 3) + _tuft(74, f_(-198 - 22 * up + 6 * abs(brow)), 84, 4 + 17 * brow, 7)
    # three old barnacles
    o += ''.join(shape(f'M{x - r},{y + r * .6:.1f}Q{x - r * .7:.1f},{y - r * .7:.1f} {x - r * .4:.1f},{y - r * .7:.1f}H{x + r * .4:.1f}Q{x + r * .7:.1f},{y - r * .7:.1f} {x + r},{y + r * .6:.1f}Q{x},{y + r} {x - r},{y + r * .6:.1f}Z', '#fff0d6', 4.4) + shape(oval(x, y - r * .66, r * .38, r * .2), SHELLD, 2.5) for x, y, r in ((206, -28, 19), (228, 6, 13), (196, 24, 11)))
    return d, o, _sprout(sprout, sway)
f_ = lambda x: round(x, 1)
DEFS = '<defs>' + down('skin', (0, '#bcd766'), (.55, SKIN), (1, '#7da345')) + down('lid', (0, SKIN), (1, '#86ab49')) + round_('honey', (0, '#ffe08a'), (.55, '#e79a35'), (1, '#8a4420')) + down('shell', (0, SHELLL), (.45, SHELL), (1, SHELLD)) + down('throat2', (0, '#fff1c4'), (1, '#e3b878'), x2=1, y2=0) + down('sand', (0, '#fff0c0'), (1, SANDD)) + down('hill2', (0, '#b9dc6c'), (1, '#6cab50')) + down('beak', (0, '#f6dc94'), (1, '#d9a050')) + down('hill', (0, '#a8d45e'), (.6, '#5fa04a'), (1, '#357a48')) + '</defs>'


# ================================================================ close-up: head, neck, and the front of her shell
BUST_BOX = (-420, -480, 1620, 1560)
SIDE, UP = ((110, 70), (300, 236), (620, 330)), ((120, 60), (214, 300), (260, 1100))         # two ways to hold the neck: swimming, and out of the water
def bust(neck=SIDE, width=(116, 176), tilt=0., shell=True, near=0, **pose):
    """head, neck and the edge of the shell. neck: middle line, width: half of it at the head and at the far end   tilt: nod in degrees   near: how much closer the shell is"""
    fresh(); neck = [(p[0] - near * (p[0] - 110) / 510, p[1]) for p in neck]; d, inner, flower = _head(**pose); l, r, R = ribbon(neck, lambda t: lerp(width[0], width[1], t), 40); n = poly(l + r[::-1]); o = f'<path d="{n}" fill="{SKIN}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    o = group(flower + f'<path d="{d}" fill="{SKIN}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>', turn=tilt) + o
    front, back = (l, r) if l[20][1] - l[20][0] > r[20][1] - r[20][0] else (r, l); F = [(lerp(a[0], b[0], .40), lerp(a[1], b[1], .40)) for a, b in zip(front, back)]; fold = lambda i, u, v, h: 'M' + f'{f1(lerp(F[i][0], back[i][0], u))},{f1(lerp(F[i][1], back[i][1], u))}Q{f1(lerp(F[min(i + 2, 39)][0], back[min(i + 2, 39)][0], (u + v) / 2))},{f1(lerp(F[min(i + 2, 39)][1], back[min(i + 2, 39)][1], (u + v) / 2) + h)} {f1(lerp(F[i][0], back[i][0], v))},{f1(lerp(F[i][1], back[i][1], v))}'
    o += shape(n, 'url(#skin)') + inside(n, _plates([(lerp(F[i][0], back[i][0], q), lerp(F[i][1], back[i][1], q), a, b, w, 6, i) for i, q, a, b, w in ((13, .36, 34, 27, .2), (15, .84, 34, 27, -.2), (20, .40, 39, 31, .1), (22, .88, 36, 33, 0), (27, .44, 42, 33, -.2), (30, .86, 42, 36, .1), (35, .42, 42, 34, .1))], .62) + ''.join(line(fold(i, .06, .94, 10), SHAD, 5, .55) for i in (10, 17, 24, 32)) + shape(poly(front + F[::-1]), 'url(#throat2)') + ''.join(line(f'M{f1(front[i][0])},{f1(front[i][1])}Q{f1((front[i][0] + F[i][0]) / 2)},{f1((front[i][1] + F[i][1]) / 2 + 16)} {f1(F[i][0])},{f1(F[i][1])}', '#a8743f', 4.4, .6) for i in range(6, 40, 3)) + line(poly(F, False), INK, 4.2, .5) + line(poly(back, False), SHAD, 70, .5, 'filter="url(#b16)"') + line(poly(front, False), '#b57a46', 40, .35, 'filter="url(#b16)"') + group(line(d, '#3d2a20', 60, .45, 'filter="url(#b16)"'), turn=tilt, x=12, y=30))
    return DEFS + sheet(o + (group(shell_front(), -near) if shell else '') + group(inner, turn=tilt))
def shell_front():
    """the front edge of the shell, seen close. The neck comes out from under it"""
    E = [(440, 1160), (404, 800), (396, 560), (420, 330), (486, 130), (606, -40), (790, -170), (1010, -246), (1240, -280)]; Q = even(E, 73); d = curve(E) + 'L1300,1160L440,1160Z'; o = shape(d, 'url(#shell)', 6.8); q = ''
    for P in ([(600, 420), (640, 214), (800, 70), (960, 200), (930, 420), (760, 520)], [(836, 40), (1010, -64), (1220, -110), (1260, 90), (1130, 230), (984, 176)], [(964, 434), (1006, 254), (1160, 254), (1330, 200), (1330, 540), (1100, 570)], [(580, 640), (640, 566), (880, 562), (962, 640), (940, 860), (620, 870)], [(990, 640), (1090, 600), (1300, 580), (1300, 880), (970, 870)], [(630, 930), (930, 910), (960, 1220), (650, 1220)]):
        m = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)); c = lambda z: curve([(m[0] + (p[0] - m[0]) * z, m[1] + (p[1] - m[1]) * z) for p in P], True, .16); q += shape(c(.97), '#d08a45', 6) + ''.join(line(c(z), SHELLD, 4.4, .42) for z in (.80, .62, .44, .26)) + line(c(.90), '#ffe2a0', 6, .4, 'filter="url(#b3)"')
    o += inside(d, q + line(curve(E), SHELLD, 210, .30, 'filter="url(#b16)"'))
    for i in range(0, 72, 6): a, b = Q[i], Q[i + 6]; u, v = side(Q, i), side(Q, i + 6); w = 92; P = [(a[0] - u[0] * 14, a[1] - u[1] * 14), (b[0] - v[0] * 14, b[1] - v[1] * 14), (b[0] + v[0] * w, b[1] + v[1] * w), (a[0] + u[0] * w, a[1] + u[1] * w)]; o += shape(curve(P, True, .14), ('#cf8c48', '#b87639')[i // 6 % 2], 6.4) + line(poly([(lerp(P[0][0], P[3][0], .24), lerp(P[0][1], P[3][1], .24)), (lerp(P[1][0], P[2][0], .24), lerp(P[1][1], P[2][1], .24))], False), '#ffdf98', 7, .6) + line(poly([(lerp(P[0][0], P[3][0], .6), lerp(P[0][1], P[3][1], .6)), (lerp(P[1][0], P[2][0], .6), lerp(P[1][1], P[2][1], .6))], False), SHELLD, 4, .4)
    M = [(640, -96, 1), (720, -164), (860, -240), (1040, -300), (1250, -330, 1), (1250, -160), (1190, -120), (1130, -168), (1060, -128), (1000, -60), (940, -130), (860, -96), (812, -20), (760, -80), (700, -60)]; m = curve(M, True, .8); return o + shape(m, 'url(#hill)', 6.5) + inside(m, line(curve(M[5:]), MOSSD, 26, .6, 'filter="url(#b8)"') + ''.join(line(f'M{x},{y}q4,-14 15,-16', MOSSL, 5, .8) for x, y in ((740, -110), (800, -140), (850, -176), (910, -160), (970, -200), (1040, -210), (1100, -240), (1010, -130), (1160, -210), (890, -216))))


# ================================================================ the whole animal
TURTLE_BOX = (-1290, -760, 2160, 1560)
R_ = 660
def dome(x, base=236, h=440): return base - h * max(0., 1 - (x / R_) ** 2) ** .62
def _flipper(x, y, a, l, w, dark=False, bend=22):
    P = [(x, y)]
    for i in range(3): q = math.radians(a - bend * i); P.append((P[-1][0] + l * math.cos(q), P[-1][1] + l * math.sin(q)))
    L, R, M = ribbon(P, lambda t: w * math.sin(math.pi * (.24 + .745 * t)) ** .85 + 3, 40); d = poly(L + R[::-1]); g = SHAD if dark else SKIN; o = f'<path d="{d}" fill="{g}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>' + shape(d, '#76a048' if dark else 'url(#skin)')
    return o + inside(d, _plates([(lerp(L[i][0], R[i][0], k), lerp(L[i][1], R[i][1], k), w * .30 * z, w * .25 * z, math.radians(a - bend * i / 13), 6, i) for i, k, z in ((6, .3, 1.), (9, .68, 1.05), (13, .32, 1.05), (17, .68, .98), (21, .34, .9), (25, .66, .78), (29, .4, .62), (33, .55, .42))], .5) + line(poly(R, False), SHAD, 30, .5, 'filter="url(#b8)"') + line(poly(L, False), '#fff3a8', 12, .5, 'filter="url(#b8)"'))
def turtle(flap=0., head=(-890, 96), tilt=0., hs=.66, wave=0., **pose):
    """flap -1 to 1: her flippers go down and up   head: where the middle of the head is   hs: size of the head"""
    fresh(); o = _flipper(-300, 214, 74 - 30 * flap, 160, 66, True) + _flipper(400, 226, 62 - 12 * flap, 84, 46, True, 16)
    o += shape(curve([(600, 214, 1), (700, 238), (764, 292, 1), (684, 292), (590, 276, 1)], True), SKIN, 6)
    # neck and head share one outline
    hx, hy = head; N = [(-430, 176), (lerp(-430, hx + 80, .62), lerp(196, hy + 60, .40)), (hx + 74, hy + 34)]; l, r, R = ribbon(N, lambda t: lerp(118, 84, t), 40); n = poly(l + r[::-1]); d, inner, flower = _head(**pose); g = lambda q: group(q, hx, hy, tilt, hs)
    o += g(flower + f'<path d="{d}" fill="{SKIN}" stroke="{INK}" stroke-width="18" stroke-linejoin="round"/>') + f'<path d="{n}" fill="{SKIN}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>' + shape(n, 'url(#skin)')
    lo, hi = (l, r) if sum(p[1] - p[0] * .2 for p in l) > sum(p[1] - p[0] * .2 for p in r) else (r, l); F = [(lerp(a[0], b[0], .38), lerp(a[1], b[1], .38)) for a, b in zip(lo, hi)]
    o += inside(n, _plates([(lerp(F[i][0], hi[i][0], q), lerp(F[i][1], hi[i][1], q), 26, 20, .2, 6, i) for i, q in ((10, .3), (14, .75), (18, .34), (22, .78), (26, .36), (30, .8))]) + shape(poly(lo + F[::-1]), CREAM) + ''.join(line(f'M{f1(lo[i][0])},{f1(lo[i][1])}L{f1(F[i][0])},{f1(F[i][1])}', '#a8743f', 3.6, .6) for i in range(3, 40, 3)) + line(poly(F, False), INK, 3.6, .5) + line(poly(lo, False), '#b57a46', 26, .4, 'filter="url(#b8)"') + g(line(d, '#3d2a20', 60, .40, 'filter="url(#b16)"')))
    o += g(inner)
    # belly, shell, rim
    b = curve([(-590, 250, 1), (-500, 326), (-240, 378), (120, 384), (440, 336), (610, 250, 1)], True); o += shape(b, CREAM, 6.5) + inside(b, line('M-600,380Q0,470 620,370', '#b57a46', 70, .6, 'filter="url(#b16)"') + ''.join(line(f'M{x},240q{(x - 0) * .03:.0f},70 {-x * .06:.0f},160', '#a8743f', 4.5, .6) for x in (-420, -260, -90, 90, 270, 430)))
    o += _flipper(-392, 226, 84 - 40 * flap, 196, 86) + _flipper(500, 236, 58 - 16 * flap, 102, 58, False, 16)
    X = [-R_ + 2 * R_ * i / 60 for i in range(61)]; s = poly([(x, dome(x)) for x in X] + [(R_, 262), (-R_, 262)]); o += shape(s, 'url(#shell)', 6.5); q = ''
    for j, (y0, y1, n_, sh) in enumerate(((232, 74, 7, 0), (80, -60, 7, .5), (-54, -210, 6, 0))):
        for i in range(-1, n_ + 1):
            w = 2 * R_ / n_; k = (1., .93, .80)[j]; c = lambda u, v: ((-R_ + w * (i + sh + u)) * lerp(k, k * .90, v), lerp(y0, y1, v)); P = [c(.07, .12), c(.5, .02), c(.93, .12), c(.93, .86), c(.5, .97), c(.07, .86)]; e = curve(P, True, .22); m = c(.5, .5)
            q += shape(e, ('#d9934a', '#cc8542', '#e0a052')[(i + j * 2) % 3], 5.5) + ''.join(line(curve([(m[0] + (p[0] - m[0]) * z, m[1] + (p[1] - m[1]) * z) for p in P], True, .3), SHELLD, 3.6, .42) for z in (.76, .54, .32)) + line(curve([c(.16, .80), c(.5, .90), c(.84, .80)]), '#ffe2a0', 8, .6, 'filter="url(#b3)"')
    o += inside(s, q + line(poly([(x, dome(x)) for x in X], False), '#fff0b0', 26, .35, 'filter="url(#b8)"') + f'<path d="M-700,262V90Q0,220 700,90V262Z" fill="{SHELLD}" opacity=".42" filter="url(#b16)"/>') + shape(s, 'none', 6.5)
    for i in range(13): x0, x1 = -R_ - 26 + (2 * R_ + 52) * i / 13, -R_ - 26 + (2 * R_ + 52) * (i + 1) / 13; y = lambda x: 232 + 26 * (1 - (x / 690) ** 2); o += shape(f'M{f1(x0)},{f1(y(x0) - 20)}L{f1(x1)},{f1(y(x1) - 20)}L{f1(x1 - 3)},{f1(y(x1) + 34)}Q{f1((x0 + x1) / 2)},{f1(y((x0 + x1) / 2) + 56)} {f1(x0 + 3)},{f1(y(x0) + 34)}Z', '#b06f38' if i % 2 else '#c4823f', 5.5) + line(f'M{f1(x0 + 14)},{f1(y(x0) - 8)}L{f1(x1 - 14)},{f1(y(x1) - 8)}', '#ffd98a', 6, .55)
    o += island()
    return DEFS + sheet(o)
def island():
    """sand, moss that drips over the shell, a green hill. Everything people ever saw"""
    n = 28; X = [-598 + 1196 * i / n for i in range(n + 1)]; low = [(x, 74 - 26 * (x / 598) ** 2 + 16 * math.sin(i * 1.9) + (44 if i % 5 == 2 else 0)) for i, x in enumerate(X)]; low[0] = (-604, 78, 1); low[-1] = (604, 78, 1); m = curve(low + [(x, dome(x) - 14) for x in X[::-1][1:-1]], True, .7)
    o = shape(m, 'url(#hill)', 6) + inside(m, line(curve(low), '#1e5a3c', 26, .55, 'filter="url(#b8)"') + ''.join(line(f'M{f1(x)},{f1(y - 16)}q5,-12 14,-12', MOSSL, 5, .8) for x, y in low[1:-1]))
    T = [(-582, 50, 1), (-520, -26), (-420, -84), (-290, -122), (-120, -148), (80, -152), (270, -130), (420, -86), (520, -26), (582, 50, 1)]; s = curve(T + [(470, 34), (330, 52), (180, 36), (20, 50), (-150, 34), (-310, 52), (-450, 34)], True); o += shape(s, 'url(#sand)', 6) + inside(s, ''.join(line(f'M{x},{f1(y + 9 * math.sin(x))}q14,-7 30,0', '#c08a4c', 4, .5) for y in (-52, -14, 18) for x in range(-500 + (y % 3) * 24, 500, 74)) + line(curve(T), '#fffbe0', 16, .7, 'filter="url(#b3)"'))
    for k, P, c in ((0, [(-150, -110, 1), (-60, -218), (70, -276), (210, -246), (320, -170), (384, -78, 1)], 'url(#hill2)'), (1, [(-398, -58, 1), (-330, -148), (-214, -204), (-84, -196), (20, -146), (90, -100, 1)], 'url(#hill)')):
        h = curve(P + [(P[-1][0] * .5, -72), (P[0][0] * .5, -66)], True); o += shape(h, c, 6) + inside(h, line(curve(P), '#e8f59a', 18, .6, 'filter="url(#b3)"') + ''.join(line(f'M{f1(P[0][0] + (P[-1][0] - P[0][0]) * u)},{f1(-92 - 78 * v)}q5,-15 0,-23 M{f1(P[0][0] + (P[-1][0] - P[0][0]) * u + 9)},{f1(-92 - 78 * v)}q4,-10 11,-15', '#2f6e44', 4, .55) for u, v in ((.2, .2), (.34, .9), (.45, .3), (.56, 1.1), (.63, .5), (.74, .9), (.84, .2))))
    for x, y, r, c in ((-470, -34, 27, '#c9b7a0'), (-426, -36, 17, '#dccbb2'), (424, -58, 28, '#c9b7a0'), (466, -34, 17, '#dccbb2')): o += shape(curve([(x - r, y + r * .5), (x - r * .7, y - r * .5), (x, y - r * .8), (x + r * .8, y - r * .3), (x + r, y + r * .5)], True), c, 5)
    return o + ''.join(shape(oval(x, y, 7, 7), c, 3) for x, y, c in ((-250, -120, CORAL), (-226, -108, '#fff3d0'), (-60, -112, '#fff3d0'), (-40, -122, CORAL), (270, -110, CORAL)))


# ================================================================ the girl
NIA = dict(cloth='#f2604f', shade='#b03a48', hair='#3a1d2c', style='tails', kid=1)
SKIFF_BOX = (-210, -300, 440, 400)
def _bare(svg):
    """a finished drawing without its own cut edge, so it can become part of a bigger one (two edges inside each other make a thick halo)"""
    a = '<g filter="url(#sheetN)">'; return svg[len(a):-len('</g>')] if svg.startswith(a) else svg
def skiff(look, **pose):
    """somebody else in the rowing boat"""
    p = _bare(person(look, legs=False, **pose)); rim = 'M-170,-16 Q-60,-34 20,-32 Q130,-34 198,-24 Q120,4 10,6 Q-100,6 -170,-16Z'; return sheet(shape(rim, '#4c2434', 5) + line('M-160,-19 Q-60,-34 20,-32 Q130,-34 190,-25', '#d99a4e', 4.5) + group(p, 12, 4) + hull())
def sitting(look, swing=0., snack=0, **pose):
    """sits on an edge at (0, 0) and lets the legs hang. snack 1: a slice of melon in the right hand"""
    p = _bare(person(look, legs=False, **pose)); C, S = look['cloth'], look['shade']; o = group(p, 0, -6)
    for q in (-1, 1): e = 9 * math.sin(swing + q); L = [(q * 21, 6), (q * 25 + e * .3, 24), (q * 24 + e, 46)]; o += cast([limb(L, 12, 9, 12)], '#e0a274', 3.4) + shape(oval(q * 27 + e, 53, 16, 9.5), '#e0a274', 3.4)
    lap = curve([(-40, -16), (0, -20), (40, -16), (46, 12), (24, 24), (0, 17), (-24, 24), (-46, 12)], True); return sheet(o + shape(lap, C, 3.4) + f'<path d="{oval(0, -13, 36, 9)}" fill="{C}"/>' + inside(lap, f'<path d="M-60,8Q0,22 60,6L60,40L-60,40Z" fill="{S}" opacity=".6"/>') + (melon(*pose['right'][1]) if snack else ''))
def melon(x, y): return group(shape('M-34,-6Q0,-14 34,-6Q28,30 0,32Q-28,30 -34,-6Z', '#4f9a4a', 4) + shape('M-29,-7Q0,-14 29,-7Q23,22 0,24Q-23,22 -29,-7Z', '#fff0cf') + shape('M-26,-8Q0,-14 26,-8Q20,18 0,20Q-20,18 -26,-8Z', '#ff6f61') + ''.join(shape(oval(a, b, 2.2, 3.4), INK) for a, b in ((-12, 1), (0, 7), (12, 1))) + cast([limb([(-13 + 7.4 * i, 33), (-13 + 7.4 * i, 21)], 4.2, 4, 8) for i in range(4)], '#e0a274', 2.4), x, y - 12, -8)


# ================================================================ the morning
SKY_BOX = (0, 0, 2400, 1350)
def dawn(top='#2f93a8', a='#7cc6bd', b='#ffe6a6', c='#ffc072', low='#ff9c66'): return f'<defs>{down("dw", (0, top), (.36, a), (.60, b), (.74, c), (.88, low), (1, low))}</defs><rect width="2400" height="1350" fill="url(#dw)"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{h}" fill="#fff6d8" opacity=".22" filter="url(#b16)"/>' for x, y, r, h in ((400, 620, 420, 14), (1500, 560, 520, 12), (2000, 700, 380, 16), (900, 740, 460, 12)))
SUN_BOX = (-760, -760, 1520, 1520)
def sun(): return f'<defs>{round_("su", (0, "#fffdee"), (.6, "#fff0a8"), (1, "#ffcf5e"))}</defs>' + ''.join(f'<circle r="{r}" fill="#fff2b8" opacity="{o}"/>' for r, o in ((740, .13), (590, .16), (450, .22))) + sheet('<circle r="300" fill="url(#su)"/>', False)
SEA_DAY = [('#ffdca0', '#8fd0bd', '#fffbe0', 9, 13), ('#a5dcc0', '#4fb6a9', '#fff3c4', 13, 11), ('#62c6b4', '#2c9d9b', '#fff0c0', 18, 9), ('#3fb0a8', '#1b8389', '#ffedb8', 24, 7), ('#2a9a9b', '#106874', '#ffe6a8', 31, 5), ('#188089', '#0a4c5c', '#ffd98e', 40, 4)]
_wave = lambda x, amp, n, ph: -amp * (math.sin(math.tau * n * x / 1600 + ph) + .42 * math.sin(math.tau * (2 * n - 1) * x / 1600 + 1 + ph) + .5 * math.sin(math.tau * 2 * x / 1600 + ph * 2))
WATER_BOX = (-20, -60, 1640, 1560)
def water(front=False):
    """the sea cut open. front: the thin sheet of water in front of her, otherwise the deep behind her. A tile, 1600 wide"""
    ph = 2.2 if front else 5.1; X = [-60 + 1720 * i / 110 for i in range(111)]; t = poly([(x, _wave(x, 13, 6, ph)) for x in X], False); S = ((0, '#d8fbe0', .55), (.03, '#6fd6c2', .20), (.10, '#3fb3ac', .10), (.30, '#1c8a96', .09), (1, '#0a4560', .40)) if front else ((0, '#9df0cf'), (.06, '#55cdb9'), (.26, '#1f9aa2'), (.55, '#0f6a82'), (1, '#0a3f5e'))
    o = f'<defs>{down("wt", *S)}</defs><path d="{t}L1700,1520L-60,1520Z" fill="url(#wt)"/>'; rnd = random.Random(9)
    if not front: o += ''.join(line(poly([(x, _wave(x, 13, 6, ph) + 40 + 34 * j) for x in X], False), '#e6ffe4', 4 - j * .6, .4 - .09 * j, f'stroke-dasharray="{90 - 14 * j} {70 + 60 * j}"') for j in range(4))
    return o + line(t, '#fff6cc', 7, .95)
FOAM_BOX = (-260, -150, 520, 240)
def foam(seed=0, n=8):
    rnd = random.Random(seed); K = [(-210 + 420 * (i + .5) / n, 74 * (.45 + .6 * math.sin(math.pi * (i + .5) / n)) * (.8 + .3 * math.sin(i * 2.4 + seed)), 34) for i in range(n)]; P = [(-240, 60, 1)]
    for x, h, g in K: P += [(x - g * .72, -h * .72), (x, -h - g * .35), (x + g * .72, -h * .72, 1)]
    return f'<defs>{down("fm", (0, "#fffdf0"), (.45, "#e4f8ea"), (.92, "#bfeee0", 0))}</defs>' + (shape(curve(P + [(240, 60, 1)], True), 'url(#fm)') + line(curve(P[1:]), '#fffdf0', 4.5) + ''.join(line(spiral(x, -h + 14, g * .5, 1.5, 1 if x > 0 else -1), '#4fa8a4', 3.4, .75) for x, h, g in K)) + ''.join(f'<circle cx="{f1(x + rnd.uniform(-40, 40))}" cy="{f1(-h - rnd.uniform(16, 60))}" r="{f1(rnd.uniform(2, 7))}" fill="#fffdf0"/>' for x, h, g in K for _ in range(3))
SHIP_BOX = (-230, -400, 460, 460)
def ship(sail='#fff1d0', stripe='#f0775c', hullc='#8a4a34'):
    h = curve([(-190, -34, 1), (-60, -14), (90, -16), (176, -52, 1), (140, 30), (-120, 34)], True, .6); o = line('M-10,-20V-360', INK, 13) + line('M-10,-20V-360', '#a8683c', 6) + shape('M-10,-366q-34,-14 -64,4q30,6 64,18Z', stripe, 4)
    for P in ([(8, -336, 1), (92, -226), (128, -76, 1), (8, -66, 1)], [(-26, -300, 1), (-96, -196), (-136, -74, 1), (-26, -66, 1)]): s = curve(P, True, .7); o += shape(s, sail, 5) + inside(s, f'<path d="M-160,-150H160V-116H-160Z" fill="{stripe}" opacity=".9"/><path d="M-160,-110Q0,-60 160,-110V-40H-160Z" fill="{SANDD}" opacity=".35"/>')
    return sheet(o + shape(h, hullc, 5.5) + inside(h, line('M-190,-18Q0,8 180,-32', '#ffcf8a', 7, .8)), False)
GULL_BOX = (-90, -80, 180, 150)
def gull(f=0.):
    y = -44 * f; d = curve([(-80, y * 1.1 + 6, 1), (-42, y * .9 - 14), (0, -6), (42, y * .9 - 14), (80, y * 1.1 + 6, 1), (40, y * .55 + 6), (0, 14), (-40, y * .55 + 6)], True); return sheet(shape(d, '#fffaf0', 4.5) + shape(oval(0, 3, 13, 11), '#fffaf0', 4) + line('M0,6l-4,8', '#f0903c', 5), False)
FISH_BOX = (-80, -60, 170, 120)
def fish(col='#ffb347', dark='#e06a3c', wag=0.):
    b = curve([(-62, 0), (-30, -26), (14, -24), (46, -5), (46, 5), (14, 24), (-30, 26)], True); return sheet(shape(curve([(38, 0, 1), (74, -30 + 12 * wag, 1), (64, 4 * wag), (76, 28 + 12 * wag, 1)], True), dark, 4.5) + shape(curve([(-8, -22, 1), (8, -44), (28, -20, 1)], True), dark, 4.5) + shape(b, col, 4.8) + inside(b, f'<path d="M-14,-40q14,40 0,80h18q14,-40 0,-80Z M18,-40q12,40 0,80h12q12,-40 0,-80Z" fill="{dark}" opacity=".75"/><path d="M-70,8Q0,30 60,4V40H-70Z" fill="#fff0c0" opacity=".5"/>') + shape(oval(-38, -5, 9, 10), '#fffaf0', 3.4) + shape(oval(-40, -4, 4.6, 5.4), INK) + line('M-60,8q8,5 14,2', INK, 3), False)
KELP_BOX = (-260, -940, 520, 980)
def kelp(seed=0, col='#0f5a62', light='#2c8f82'):
    rnd = random.Random(seed); o = ''
    for i in range(5):
        x = -150 + 74 * i + rnd.uniform(-14, 14); h = rnd.uniform(420, 860); w = rnd.uniform(18, 30); P = [(x + 40 * math.sin(u * 4.2 + i * 1.7 + seed) * u, 30 - h * u) for u in [k / 6 for k in range(7)]]; l, r, R = ribbon(P, lambda t: w * (1 - t) ** .6 + 2 + 7 * math.sin(t * 34), 60); o += shape(poly(l + r[::-1]), col, 5) + line(poly(R, False), light, 4, .6)
    return sheet(o, False)
REEF_BOX = (-20, -330, 2440, 1700)
def reef(col='#0e5b70', edge='#4fb3ae', seed=2):
    """the bottom of the sea far away, a tile 2400 wide"""
    rnd = random.Random(seed); Y = [rnd.uniform(-250, -90) if i % 2 else rnd.uniform(-60, 20) for i in range(10)]; P = [(240 * i, Y[i % 10]) for i in range(-2, 13)]; d = curve(P, False, .6); o = shape(d + 'L2700,1500L-500,1500Z', col) + line(d, edge, 5, .7)
    for i in range(10): x, y = P[i + 2]; o += ''.join(line(f'M{f1(x + e)},{f1(y + 20)}q{q * 20},-50 {q * 34},-{70 + 20 * abs(q)}', col, 15) + line(f'M{f1(x + e)},{f1(y + 20)}q{q * 20},-50 {q * 34},-{70 + 20 * abs(q)}', edge, 3, .5) for q in (-1.2, -.3, .5, 1.3) for e in ((0, 2400) if i == 0 else (0,))) if i % 2 else ''
    return sheet(o, False)
BUBBLE_BOX = (-40, -40, 80, 80)
def bubble(): return '<circle r="30" fill="#d8fff0" opacity=".28"/><circle r="30" fill="none" stroke="#f2fff4" stroke-width="5" opacity=".9"/><path d="M-17,-8A19,19 0 0 1 -4,-19" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
ISLES_BOX = (-20, -260, 2440, 420)
def isles(col='#8fbfae', edge='#fff0c4', seed=5):
    """low land far away in the haze, a tile 2400 wide"""
    rnd = random.Random(seed); o = ''
    for x, w, h in ((400, 330, 170), (720, 260, 110), (1500, 420, 200), (1880, 300, 120)): d = curve([(x - w, 60, 1), (x - w * .55, -h * .42), (x - w * .1, -h), (x + w * .3, -h * .62), (x + w * .62, -h * .5), (x + w, 60, 1)], True); o += shape(d, col) + line(curve([(x - w, 60), (x - w * .55, -h * .42), (x - w * .1, -h), (x + w * .3, -h * .62), (x + w * .62, -h * .5), (x + w, 60)]), edge, 4, .8)
    return sheet(o, False)
