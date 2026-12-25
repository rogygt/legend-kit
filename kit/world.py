"""The world: every piece of scenery is one function that returns a finished paper drawing. BOX says how big its frame is, DOTS how fine it is printed.
100 units are 1 meter in the scene. Tiles (waves, hills, far village) repeat without a seam."""
from kit.pen import *
BOX, DOTS, TILE = {}, {}, {}
def _reg(name, box, dots=1., tile=None): BOX[name] = box; DOTS[name] = dots; TILE[name] = tile

# ---------------------------------------------------------------- sky
_reg('sky', (0, 0, 2400, 1350), 1.)
def sky(top='#0b0f36', mid='#2b2468', low='#7a4478', glow='#d9705f', edge='#ffb27a', stars=260, seed=4):
    rnd = random.Random(seed); o = '<defs>' + down('sk', (0, top), (.42, mid), (.70, low), (.86, glow), (1, edge)) + '</defs><rect width="2400" height="1350" fill="url(#sk)"/>'
    for i in range(stars): x, y, r = rnd.random() * 2400, rnd.random() ** 1.4 * 900, .8 + 2.6 * rnd.random() ** 3; o += f'<circle cx="{f1(x)}" cy="{f1(y)}" r="{f1(r)}" fill="#ffe9c2" opacity="{.3 + .65 * rnd.random():.2f}"/>'
    for i in range(7 if stars else 0): x, y, r = rnd.random() * 2400, rnd.random() * 560, 9 + 8 * rnd.random(); o += f'<path d="M{f1(x)},{f1(y - r)}Q{f1(x)},{f1(y)} {f1(x + r)},{f1(y)}Q{f1(x)},{f1(y)} {f1(x)},{f1(y + r)}Q{f1(x)},{f1(y)} {f1(x - r)},{f1(y)}Q{f1(x)},{f1(y)} {f1(x)},{f1(y - r)}Z" fill="#fff3d0" opacity=".9"/>'
    return o
_reg('moon', (-340, -340, 680, 680), 1.5)
def moon():
    R = 300; o = f'<defs>{round_("mo", (0, "#fff4c4"), (.55, "#ffdc82"), (1, "#f7ad49"))}</defs><circle r="{R}" fill="url(#mo)"/>'; c = ''
    for x, y, a, b, q in ((-180, -110, 74, 56, .30), (-85, -203, 44, 30, .25), (142, -180, 56, 42, .28), (203, -38, 47, 62, .26), (-217, 57, 38, 53, .24), (85, 85, 66, 47, .16), (-57, 38, 32, 25, .18), (28, -76, 26, 21, .15), (-60, 190, 60, 36, .2), (150, 190, 40, 30, .2)): c += f'<path d="{curve([(x + a * math.cos(t) * (1 + .12 * math.sin(3 * t + x)), y + b * math.sin(t) * (1 + .12 * math.cos(2 * t + y))) for t in [math.tau * i / 9 for i in range(9)]], True, 1.)}" fill="#e79a3a" opacity="{q}"/>'
    return sheet(o + inside(oval(0, 0, R, R), c + f'<circle cx="60" cy="54" r="{R + 40}" fill="none" stroke="#c96a2c" stroke-width="80" opacity=".20" filter="url(#b16)"/>'), False)
def cloud(kind=0, color='#3a2f74', light='#e09a90'):
    rnd = random.Random(20 + kind); b, h = ((620, 120), (440, 96), (820, 110), (320, 74))[kind]; n = int(b / 74); P = [(0, 0, 1)]
    for i in range(n): u = (i + .5) / n; P.append((b * u, -h * (.42 + .58 * math.sin(math.pi * u)) * (.8 + .32 * math.sin(i * 2.1 + kind))))
    P += [(b, 0, 1), (b * .72, h * .2), (b * .4, h * .1), (b * .15, h * .18)]; o = shape(curve(P, True, 1.1), color) + line(curve(P[:n + 2], False, 1.1), light, 4, .85)
    for q in ((.3, .62) if b > 400 else (.45,)): x = b * (q + .05 * rnd.random()); o += line(spiral(x, -h * .36, h * .25, 1.7, 1), light, 3.8, .7) + line(f'M{f1(x + h * .4)},{f1(-h * .2)} q{h * .5:.0f},-12 {h * .9:.0f},0', light, 3, .45)
    return sheet(o, False)
for _k, _b in enumerate(((620, 120), (440, 96), (820, 110), (320, 74))): _reg(f'cloud{_k}', (-30, -_b[1] - 40, _b[0] + 60, _b[1] + 90), 1.)
_reg('hills0', (-20, 0, 2440, 620), .9, 2400); _reg('hills1', (-20, 0, 2440, 620), .9, 2400)
def hills(kind=0):
    a, b, edge, n = (('#54407f', '#2f2a66', '#e9a088', 9), ('#3b3373', '#221f54', '#c88096', 7))[kind]; rnd = random.Random(31 + kind); Y = [rnd.uniform(110, 330) if i % 2 else rnd.uniform(330, 420) for i in range(n - n % 2 + 0)]; m = len(Y); P = [(2400 * i / m, Y[i % m]) for i in range(-2, m + 3)]; d = curve(P, False, .55); o = f'<defs>{down("hi", (0, a), (1, b))}</defs>' + shape(d + 'L3200,700L-800,700Z', 'url(#hi)')
    for (x, y), (x2, y2) in zip(P, P[1:]):
        if y2 > y: o += f'<path d="M{f1(x)},{f1(y + 5)}Q{f1((x + x2) / 2 - 26)},{f1((y + y2) / 2 + 14)} {f1(x2 - 40)},{f1(y2 + 60)}L{f1(x - (x2 - x) * .25)},{f1(y2 + 80)}Z" fill="{edge}" opacity=".13"/>' + line(f'M{f1(x + 30)},{f1(y + 44)} q26,50 20,96 M{f1(x + 70)},{f1(y + 92)} q20,34 18,70', edge, 3, .22)
    return sheet(o + line(d, edge, 3.6, .8), False)

# ---------------------------------------------------------------- sea: six rows from far (0) to near (5)
SEA = [('#8a5488', '#43357a', '#ffc09a', 9, 13), ('#5a4488', '#2f2f78', '#ffb090', 13, 11), ('#40418e', '#222a70', '#ffa88e', 18, 9), ('#313c94', '#192468', '#ffb08e', 24, 7), ('#28347f', '#121b56', '#f0a08c', 31, 5), ('#1c2666', '#0c1242', '#c88a94', 40, 4)]
for _k in range(6): _reg(f'wave{_k}', (-20, -120, 1640, 700), 1.1, 1600)
def wave(k=3, seed=0):
    a, b, edge, amp, n = SEA[k]; T = 1600; rnd = random.Random(50 + k + seed); ph = rnd.random() * 9
    y = lambda x: -amp * (math.sin(math.tau * n * x / T + ph) + .42 * math.sin(math.tau * (n * 2 - 1) * x / T + 1 + ph) + .5 * math.sin(math.tau * 2 * x / T + ph * 2)); X = [-60 + i * T / (n * 12) for i in range(int((T + 140) * n * 12 / T) + 2)]; d = poly([(x, y(x)) for x in X], False)
    o = f'<defs>{down("wa", (0, a), (.35, b), (1, b))}</defs>' + shape(d + 'L1700,640L-60,640Z', 'url(#wa)')
    for j in range(3): o += line(poly([(x, y(x) * (1 - .22 * (j + 1)) + (16 + 8 * k) * (j + 1) * (.75 + .1 * j)) for x in X], False), edge, 2.6, (.34, .2, .12)[j], f'stroke-dasharray="{60 + 30 * j} {34 + 40 * j}"')
    for i in range(n):                                                            # a curl of foam on some crests
        x = (T * ((i + .25) / n) - ph * T / (math.tau * n)) % T; r = amp * (.62 + .2 * math.sin(i * 2.7))
        if (i * 7 + k) % 3 and k > 0: o += ''.join(line(spiral(x + e, y(x) + r * 1.5, r, 1.5, 1 if i % 2 else -1), edge, 2.8 + .25 * k, .55) for e in ((0, T, -T) if x < 90 or x > T - 90 else (0,)))
    return sheet(o + line(d, edge, 3 + .5 * k, .95), k > 2)
_reg('glitter', (-460, 0, 920, 420), 1.)
def glitter(seed=1):
    rnd = random.Random(seed); return ''.join(f'<ellipse cx="{f1((rnd.random() - .5) * (260 + 560 * u))}" cy="{f1(12 + 390 * u)}" rx="{f1((12 + 60 * rnd.random()) * (.5 + u))}" ry="{f1(2 + 3.4 * u)}" fill="#ffd98a" opacity="{.35 + .6 * rnd.random():.2f}"/>' for u in [rnd.random() for _ in range(90)])
_reg('splash', (-260, -170, 520, 260), 1.2)
def splash(seed=0, n=8):
    rnd = random.Random(seed); K = [(-210 + 420 * (i + .5) / n, 90 * (.45 + .6 * math.sin(math.pi * (i + .5) / n)) * (.8 + .3 * math.sin(i * 2.4 + seed)), 34) for i in range(n)]; P = [(-240, 60, 1)]
    for x, h, g in K: P += [(x - g * .72, -h * .72), (x, -h - g * .35), (x + g * .72, -h * .72, 1)]
    o = shape(curve(P + [(240, 60, 1)], True), 'url(#foam)', 0, 'stroke="#fff0dc" stroke-width="3.5"') + ''.join(line(spiral(x, -h + 14, g * .5, 1.5, 1 if x > 0 else -1), '#8a6aa6', 3.4, .75) for x, h, g in K)
    return sheet(o, False) + ''.join(f'<circle cx="{f1(x + rnd.uniform(-40, 40))}" cy="{f1(-h - rnd.uniform(20, 70))}" r="{f1(rnd.uniform(2, 7))}" fill="#fff0dc"/>' for x, h, g in K for _ in range(3))

# ---------------------------------------------------------------- village
_reg('hut0', (-300, -520, 600, 640), 1.1); _reg('hut1', (-300, -520, 600, 640), 1.1)
def hut(kind=0, lit=1):
    """house on stilts, palm roof, warm window"""
    w, h, wall, dark = ((190, 150, '#a5673f', '#6b3a34'), (150, 170, '#8a5a48', '#58323a'))[kind]; o = ''.join(shape(limb([(x, -140), (x + 3, 110)], 9, 10, 4), '#5a3434', 4) for x in (-w + 24, -w * .35, w * .35, w - 24)) + line(f'M{-w + 20},10 L{-w * .35},-110 M{w * .35},-110 L{w - 24},20', '#5a3434', 8) + line(f'M{-w + 20},10 L{-w * .35},-110 M{w * .35},-110 L{w - 24},20', INK, 2, .4)
    o += shape(f'M{-w},-{h + 140}H{w}V-140H{-w}Z', wall, 5) + ''.join(line(f'M{x},{-h - 136}V-142', dark, 3.2, .6) for x in range(-w + 22, w, 24)) + f'<rect x="{-w}" y="{-h - 140}" width="{2 * w}" height="46" fill="{dark}" opacity=".55"/>'
    wx = -w * .42 if kind == 0 else w * .34; g = '#ffd873' if lit else '#3a3560'; o += shape(f'M{wx - 40:.0f},-240h80v66h-80Z', g, 5) + line(f'M{wx:.0f},-240v66 M{wx - 40:.0f},-207h80', INK, 4) + shape(f'M{-wx * .9 - 34:.0f},-256h68v114h-68Z', '#ffc65c' if lit else '#2a2450', 5) + f'<path d="M{-wx * .9 - 30:.0f},-252 q36,60 6,108 h-6Z" fill="#c4543a"/>'
    o += shape(f'M{-w - 34},-136H{w + 34}V-118H{-w - 34}Z', '#8a5640', 4.5)
    R = curve([(-w - 66, -h - 108, 1), (-w * .55, -h - 250), (-20, -h - 330), (20, -h - 330), (w * .55, -h - 250), (w + 66, -h - 108, 1), (w * .5, -h - 126), (0, -h - 120), (-w * .5, -h - 126)], True, .6); o += shape(R, '#b98a4a', 6) + inside(R, ''.join(line(f'M{x * .12:.0f},{-h - 336} Q{x * .55:.0f},{-h - 240} {x},{-h - 96}', '#6e4a30', 3.4, .6) for x in range(-w - 60, w + 70, 20)) + ''.join(line(f'M{-w - 60},{y} Q0,{y - 16} {w + 60},{y}', '#7a5232', 5, .5) for y in (-h - 170, -h - 224, -h - 276)))
    return sheet(o + line(f'M-26,{-h - 326} l-20,-26 M26,{-h - 326} l20,-26', INK, 9) + line(f'M-26,{-h - 326} l-20,-26 M26,{-h - 326} l20,-26', '#b98a4a', 4.5))
def _leaf(x, y, a, l, w, col, dark, sag=.5):
    """one palm leaf: a bent middle rib with cut-in edges"""
    M = [(x + l * u * math.cos(a), y + l * u * math.sin(a) + sag * l * u * u) for u in [i / 8 for i in range(9)]]; L, R, Q = ribbon(M, lambda t: w * math.sin(math.pi * (t * .92 + .05)) ** .7 + 1, 34); E = []
    for S in (L, R[::-1]):
        for i, p in enumerate(S): j = i if S is L else len(S) - 1 - i; c = Q[j]; k = .55 if i % 4 == 3 else 1.; E.append((c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k + (6 if k == 1 else 0)))
    return shape(poly(E), col, 4) + line(curve(M), dark, 3.4, .8)
_reg('palm', (-420, -900, 840, 1000), .9)
def palm(col='#2f7a63', dark='#174a4a', trunk='#8a5a42'):
    P = [(40, 90), (20, -140), (-30, -380), (-20, -600)]; l, r, R = ribbon(P, lambda t: 24 - 9 * t, 40); o = ''.join(_leaf(-20, -610, math.radians(a), q, 40, dark, '#0f3238', s) for a, q, s in ((-160, 330, .5), (-20, 340, .5), (-90, 250, .1), (190, 300, .7), (-8, 300, .85))) + shape(poly(l + r[::-1]), trunk, 5) + ''.join(line(f'M{f1(l[i][0])},{f1(l[i][1])}Q{f1(R[i][0])},{f1(R[i][1] + 12)} {f1(r[i][0])},{f1(r[i][1])}', INK, 3, .45) for i in range(2, 39, 3))
    return sheet(o + ''.join(_leaf(-20, -612, math.radians(a), q, 42, col, dark, s) for a, q, s in ((-135, 330, .5), (-48, 340, .5), (175, 340, .55), (2, 350, .6), (-108, 270, .25))) + ''.join(shape(oval(x, y, 19, 21), '#7a4a34', 4) for x, y in ((-36, -590), (-4, -584), (-20, -566))))
_reg('leaves', (-60, -60, 900, 620), 1.)
def leaves(): return sheet(''.join(_leaf(0, 0, math.radians(a), l, 46, c, '#0b1d33', s) for a, l, s, c in ((8, 760, .22, '#152a4c'), (28, 700, .12, '#1a335a'), (52, 560, .02, '#12264a'), (78, 420, 0, '#1a335a'))))
_reg('jetty', (-700, -40, 1400, 420), 1.)
def jetty():
    o = ''.join(shape(limb([(x, 20), (x + 4, 380)], 19, 21, 4), '#5a3a3a', 5) + ''.join(line(f'M{x - 16},{y} q16,8 34,0', INK, 3, .4) for y in (110, 190, 270)) for x in (-560, -230, 230, 560)); o += line('M-560,120 L-230,240 M230,240 L560,120', INK, 18) + line('M-560,120 L-230,240 M230,240 L560,120', '#6e4640', 9)
    o += shape('M-680,-4 H680 V40 H-680Z', '#a5704a', 5.5) + shape('M-680,-16 H680 V2 H-680Z', '#c98f58', 5) + ''.join(line(f'M{x},-14V38', INK, 3.4, .55) for x in range(-620, 680, 62)) + ''.join(f'<circle cx="{x + 14}" cy="10" r="3.4" fill="{INK}" opacity=".6"/>' for x in range(-620, 680, 62)); return sheet(o)
_reg('far', (-20, -260, 1640, 340), 1., 1600)
def far():
    """the village seen from the sea: a strip of land, small huts, warm windows"""
    rnd = random.Random(5); o = shape(curve([(-60, 0), (100, -26), (400, -12), (760, -34), (1100, -14), (1500, -30), (1700, -26)], False) + 'L1700,70L-60,70Z', '#1f1f52') + line(curve([(-60, 0), (100, -26), (400, -12), (760, -34), (1100, -14), (1500, -30), (1700, -26)]), '#8a6a9a', 3, .7)
    for i in range(12):
        x = 70 + 128 * i + rnd.uniform(-20, 20); s = rnd.uniform(.8, 1.15); y = -20
        if i % 3 == 1: o += line(f'M{f1(x + 60)},{y} q-10,-60 6,-{int(120 * s)}', '#17194a', 7) + ''.join(line(f'M{f1(x + 66)},{y - int(120 * s)} q{q * 26},{-14 + 6 * abs(q)} {q * 52},{10 + 8 * abs(q)}', '#17194a', 8) for q in (-1.1, -.6, .6, 1.1, .1))
        o += shape(f'M{f1(x - 34 * s)},{y}V{f1(y - 46 * s)}H{f1(x + 34 * s)}V{y}Z', '#2c2660') + shape(f'M{f1(x - 48 * s)},{f1(y - 42 * s)}L{f1(x)},{f1(y - 88 * s)}L{f1(x + 48 * s)},{f1(y - 42 * s)}Z', '#3a2f6a') + f'<rect x="{f1(x - 9 * s)}" y="{f1(y - 36 * s)}" width="{f1(18 * s)}" height="{f1(18 * s)}" fill="#ffdf85"/>'
    return sheet(o, False)
_reg('beach', (-20, -60, 2440, 520), .9, 2400)
def beach():
    P = [(2400 * i / 8, (0, -16, 4, -10, 8, -14, 2, -6)[i % 8]) for i in range(-1, 11)]; d = curve(P); o = f'<defs>{down("be", (0, "#a8707a"), (.3, "#5f4a7c"), (1, "#2c2a5c"))}</defs>' + shape(d + 'L2800,500L-400,500Z', 'url(#be)'); rnd = random.Random(8)
    for i in range(70): x, y = rnd.random() * 2400, 30 + rnd.random() * 380; o += line(f'M{f1(x)},{f1(y)} q{f1(18 + y * .06)},-7 {f1(36 + y * .12)},0', '#ffc9a0', 3, .25)
    return sheet(o + line(d, '#ffd0a4', 4, .9), False)
_reg('lamps', (-20, -30, 1240, 260), 1.)
def lamps(lit=1):
    """a string of paper lanterns"""
    y = lambda x: 90 * (1 - ((x - 600) / 600) ** 2); o = line(poly([(x, y(x)) for x in range(0, 1201, 40)], False), INK, 5); s = ''
    for i in range(7):
        x = 90 + 170 * i; c = ('#ff9d4a', '#ffd25e', '#f2705c')[i % 3]; z = y(x) + 44; o += line(f'M{x},{f1(y(x))}V{f1(z - 26)}', INK, 4) + shape(oval(x, z, 32, 28), c if lit else '#54447e', 4.5) + (f'<ellipse cx="{x}" cy="{f1(z + 3)}" rx="17" ry="16" fill="#fff3b8" opacity=".85" filter="url(#b3)"/>' if lit else '') + line(f'M{x - 16},{f1(z - 23)}Q{x - 24},{f1(z)} {x - 16},{f1(z + 23)} M{x + 16},{f1(z - 23)}Q{x + 24},{f1(z)} {x + 16},{f1(z + 23)} M{x},{f1(z - 27)}V{f1(z + 27)}', INK, 2.4, .5) + line(f'M{x},{f1(z + 28)}v18', '#ffd25e', 4); s += f'<circle cx="{x}" cy="{f1(z)}" r="58" fill="{c}" opacity=".42" filter="url(#b16)"/>' if lit else ''
    return s + sheet(o, False)

# ---------------------------------------------------------------- light and letters
_reg('glow', (-256, -256, 512, 512), .5); _reg('spark', (-32, -32, 64, 64), 1.); _reg('ray', (-128, 0, 256, 512), .5); _reg('fog', (0, 0, 512, 256), .5); _reg('plain', (0, 0, 64, 64), .5)
def glow(color='#ffc15a'): return f'<defs>{round_("gl", (0, color, .95), (.25, color, .5), (.6, color, .13), (1, color, 0))}</defs><circle r="256" fill="url(#gl)"/>'
def spark(): return f'<defs>{round_("sp", (0, "#fff6d0", 1), (.16, "#ffdf8c", .95), (.3, "#ffb347", .4), (1, "#ffb347", 0))}</defs><circle r="32" fill="url(#sp)"/>'
def ray(): return '<defs><linearGradient id="ry" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdf95" stop-opacity=".8"/><stop offset="1" stop-color="#ffdf95" stop-opacity="0"/></linearGradient></defs><path d="M-14,0H14L120,512H-120Z" fill="url(#ry)" filter="url(#b8)"/>'
def fog(color='#ff9f80'): return f'<defs>{down("fo", (0, color, 0), (.5, color, .5), (1, color, 0))}</defs><rect width="512" height="256" fill="url(#fo)"/>'
def plain(color='#fff'): return f'<rect width="64" height="64" fill="{color}"/>'
_reg('letter', (-110, -190, 220, 240), 1.6)
def letter(ch, size=200, color='#fff1d6'):
    a = f'font-family="Futura, Avenir Next, Century Gothic, Trebuchet MS, sans-serif" font-weight="bold" font-size="{size}" text-anchor="middle"'; return sheet(f'<text {a} fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round">{ch}</text><text {a} fill="{color}">{ch}</text>')
_reg('paper', (0, 0, 1024, 1024), 1.)
def paper():
    """the empty back of every sheet: bare paper with a few pencil lines. It repeats"""
    rnd = random.Random(2); o = '<rect width="1024" height="1024" fill="#ecd9b0"/>' + ''.join(f'<path d="M{f1(rnd.random() * 1024)},{f1(rnd.random() * 1024)} l{f1(rnd.uniform(-16, 16))},{f1(rnd.uniform(4, 24))}" stroke="#a88a5c" stroke-width="1.7" opacity=".34"/>' for _ in range(260))
    return o + ''.join(line(f'M0,{y}H1024', '#6b5f52', 2.6, .5, 'stroke-dasharray="16 16"') for y in (128, 384, 640, 896)) + line('M512,0V1024', '#6b5f52', 3.4, .6, 'stroke-dasharray="32 16"') + ''.join(line(f'M{x},{y} q32,46 64,0', '#6b5f52', 3.6, .55) for j, y in enumerate(range(170, 380, 54)) for x in range(90 + 32 * (j % 2), 420 - 32 * (j % 2), 64)) + ''.join(line(f'M{x},{y} q32,46 64,0', '#6b5f52', 3.6, .42) for j, y in enumerate(range(660, 780, 54)) for x in range(600 + 32 * (j % 2), 860, 64))
