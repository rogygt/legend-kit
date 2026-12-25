"""Ready-made players: the boat with the fisherman and the serpent with its neck. Both only need a position and a pose."""
import math
from kit.cast import *; from kit.stage import art
beat = lambda t, n=15: int(t * n + 1e-6) / n                                      # characters are redrawn 15 times a second, the camera moves on every picture
def wobble(t, seed=0., speed=1.): return math.sin(1.1 * speed * t + seed) * .6 + math.sin(1.73 * speed * t + 2.1 * seed) * .4


def boat(S, t, x=0., y=0., z=.26, size=1., name='boat', dots=2.4, frame=None, flip=False, still=False, turn=0., glow=1., **pose):
    """the fisherman in his boat, bobbing. frame: smaller box for close-ups (sharper). Returns the world position of his lantern"""
    k = 0 if still else 1; zz = z + .06 * k * wobble(t, x); r = 1.8 * k * wobble(t, x + 1.7, .8); S.draw(name, (fisher(swing=3 * wobble(t, 4), **pose), frame or FISHER_BOX, dots), (x, y, zz), size=size, roll=r, flip=flip, turn=turn); f = -1 if flip else 1
    if pose.get('light', 1): h = pose.get('right', ((82, -66), (112, -98)))[1]; u, v = h[0] + 2, -(h[1] + 60)
    elif pose.get('lamp'): u, v = pose['lamp'][0], -(pose['lamp'][1] + 46)
    else: return None
    v += pose.get('rise', 0) * bool(pose.get('light', 1)); a = math.radians(r); u, v = (u * math.cos(a) + v * math.sin(a)) * .01 * size, (v * math.cos(a) - u * math.sin(a)) * .01 * size; L = (x + f * u, y - .06, zz + v)
    if glow and not pose.get('back'): S.glow(name + '_glow', L, 3.4 * size, .55 * glow)
    return L


def face(S, t, name, at, size=.4, roll=0., turn=0., flip=False, shade=1., dots=1., food=None, **pose):
    """the serpent's head with its moving whiskers. at: where the neck meets the head   food: (drawing, (x, z), size, alpha), something between her jaws: before the throat and behind the teeth. in_mouth says where it fits"""
    K = dict(size=size, roll=roll, turn=turn, flip=flip, shade=shade, anchor=NECK); a = math.radians(turn); P = lambda k: (at[0] + k * math.sin(a), at[1] - k * math.cos(a), at[2])
    if food:
        w, (x, z), q, al = food; S.draw(name + '_back', (serpent(part='back', **pose), SERPENT_BOX, dots), at, **K); S.draw(name + '_food', w, P(.02), size=q, anchor=((at[0] - x) / (.01 * q), (z - at[2]) / (.01 * q)), alpha=al); S.draw(name, (serpent(part='front', **pose), SERPENT_BOX, dots), P(.04), **K)
    else: S.draw(name, (serpent(**pose), SERPENT_BOX, dots), at, **K)
    S.draw(name + '_whiskers', (whiskers(int(beat(t) * 1.8 / math.tau * 24 % 24) * math.tau / 24), (-20, 120, 660, 520), dots), P(.07), **K)
def in_mouth(size, roll, jaw, deep=430.):
    """where a round thing sits between the jaws: (dx, dz) from the neck point of the head, and the largest radius that fits, all in meters"""
    b, h = math.radians((20.1 - jaw) / 2), math.radians((.9 + jaw) / 2); x, z = (HINGE[0] - deep * math.cos(b) - NECK[0]) * .01 * size, (NECK[1] - HINGE[1] + deep * math.sin(b)) * .01 * size; a = math.radians(roll); return (x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)), max(deep * math.sin(h) - 40, 4) * .01 * size


LOCK = (-66, -4)                                                                 # where the oar lies on the rim of the boat
def rowing(c, s):
    """pose for one oar stroke, both hands on the oar, which turns on the rim. c, s: cosine and sine of the stroke. boat(S, t, light=0, **rowing(c, s))"""
    B = (-130 - 22 * c, 58 - 28 * max(s, -.35)); l = math.dist(B, LOCK); d = ((LOCK[0] - B[0]) / l, (LOCK[1] - B[1]) / l); q = lambda m: (LOCK[0] + d[0] * m, LOCK[1] + d[1] * m); T, R, L = q(103), q(89), q(46)
    return dict(oar=(T, (LOCK[0] - d[0] * 104, LOCK[1] - d[1] * 104)), right=((74 + 6 * c, -46 + 3 * s), R), left=((-74, -58 + 4 * s), L))
def neck_curve(H, B, roll, bend=1., reach=.5):
    """points from the head H down to the base B, both (x, z)"""
    a = math.radians(roll); d = (.80 * math.cos(a) - .60 * math.sin(a), -.60 * math.cos(a) - .80 * math.sin(a)); h = math.dist(H, B); P0 = (H[0] - d[0] * .3, H[1] - d[1] * .3); P1 = (H[0] + d[0] * h * reach, H[1] + d[1] * h * reach); P2 = (B[0] + bend * h * .18, B[1] + h * .42); Q = []
    for i in range(41): t = i / 40; k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3); Q.append(tuple(k[0] * P0[q] + k[1] * P1[q] + k[2] * P2[q] + k[3] * B[q] for q in (0, 1)))
    return Q
def flat(P, x0=0., y0=0., turn=0.):
    """lays flat points (x, z) onto an upright sheet that is turned around x0. Returns points and the directions to the fins"""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)); n = len(P); W = [(x0 + (p[0] - x0) * c, y0 + (p[0] - x0) * s, p[1]) for p in P]; D = []
    for i in range(n): a, b = P[max(i - 1, 0)], P[min(i + 1, n - 1)]; l = math.dist(a, b) or 1; u, v = -(b[1] - a[1]) / l, (b[0] - a[0]) / l; D.append((u * c, u * s, v))
    return W, D
def snake(S, t, head=(2., 4.), base=(4., -2.4), y=0., size=.4, roll=0., turn=0., pivot=None, width=None, bend=1., reach=.5, name='snake', dots=.9, phase=0., still=False, shade=1., neck=True, solid=True, **pose):
    """the serpent, looking left. head: where the neck meets the head (x, z)   roll: + lifts the snout   turn: the whole sheet turns around the upright line at x = pivot, 90 is only an edge, 180 shows the empty back"""
    k = 0 if still else 1; H = (head[0] + .10 * size * 5 * k * wobble(t, 2.), head[1] + .12 * size * 5 * k * wobble(t, .5)); r = roll + 1.6 * k * wobble(t, 3.3); px = head[0] if pivot is None else pivot; w = width or 2.9 * size
    if neck:
        P, D = flat(neck_curve(H, base, r, bend, reach), px, y, turn); n = len(P); S.strip(name + '_neck', (skin(), (-10, 0, 1460, 560), 1., 1440), P, D, [w * (.86 + .3 * (i / n)) for i in range(n)], tile=w * 3.43, phase=phase, shade=shade, solid=solid)
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)); off = .05; at = (px + (H[0] - px) * c + off * s, y + (H[0] - px) * s - off * c, H[1]); face(S, t, name, at, size, r, turn, False, shade, dots, **pose); return at
def mouthful(S, t, moon, y, size, start, base, opened, come, gulp, roll=20., wide=62, what='moon', big=300., glow=1., dots=1., name='snake', **pose):
    """she comes with an open mouth and takes the moon (or anything round) between her teeth.   moon: (x, z) where it hangs, in the plane y   start: how far away the head begins (dx, dz)
    opened: 0 to 1, how far her mouth is open (wide = the angle at 1)   come: 0 to 1, the open mouth moves around the moon   gulp: 0 to 1, the jaws close and the moon is gone   big: radius of the drawing `what` in units. Returns the radius of the moon in meters, so it is as large as her mouth allows"""
    (ax, az), R = in_mouth(size, roll, wide); jaw, r = wide * opened * (1 - gulp), roll - 13 * gulp; H = (moon[0] - ax + start[0] * (1 - come) - .45 * size * gulp, moon[1] - az + start[1] * (1 - come) + .2 * size * gulp); (dx, dz), fit = in_mouth(size, r, jaw, lerp(430, 320, gulp)); at = (H[0], H[1]); u = min(1, gulp * 1.6); c = (lerp(moon[0], at[0] + dx, u), lerp(moon[1], at[1] + dz, u)); q = lerp(R, max(fit, R * .25), u)
    snake(S, t, at, (at[0] + base[0], base[1]), y=y, size=size, roll=r, jaw=int(jaw), still=True, dots=dots, name=name, food=(art(what) if isinstance(what, str) else what, c, q * 100 / big, 1. if gulp < .97 else 0.), **pose)
    if glow > .01: S.glow(name + '_leak', (at[0] + dx, y - .3, at[1] + dz), 9 * size, glow)
    return R
def hump(S, t, x, w, h, y=0., width=1., name='hump', phase=0., shade=1.):
    """a piece of the body that arches out of the water"""
    P = [(x - w / 2 * math.cos(math.pi * i / 30), -width * .7 + (h + width * .7) * math.sin(math.pi * i / 30)) for i in range(31)]; W, D = flat(P, x, y); S.strip(name, (skin(), (-10, 0, 1460, 560), 1., 1440), W, D, width, tile=width * 3.43, phase=phase + .02 * math.sin(t), shade=shade)


# ---------------------------------------------------------------- rolled up: a paper lantern
R0, LAY, LONG = .78, .075, 26.
def body_width(g, long=LONG):
    """how wide her body is g meters from the tip of the tail, 0 to 1. One and the same serpent, thin at the tail, everywhere"""
    return .10 + .90 * clamp(g / (.86 * long)) ** .62
def coil_neck(S, t, name, head, base, size, out=1.0, shade=1., wet=0.):
    """the neck between a head and the roll it belongs to. head, base: (x, y, z). It leaves the head to the right in one round bow and goes behind the roll. out: how far the bow swings to the right, in meters
    wet: 1 as long as it still comes out of the water, then everything below the surface stays at the depth of the base and only the dry part comes forward to the head"""
    w = 2.5 * size; h = head[2] - base[2]; X = max(head[0], base[0]) + out; K = [(head[0] - .10 * w, head[2] + .05 * w), (lerp(head[0], X, .55), head[2] - .07 * h), (X, head[2] - .36 * h), (lerp(base[0], X, .80), head[2] - .72 * h), (base[0], base[2])]
    Q = even(K, 41); m = ease((base[2] + 2.4) / 1.6)
    if m > 0: X = max(head[0], base[0]) + 1.33 * out; K = [K[0], (X, head[2] + .02 * h), (X, base[2] + .05 * h), K[-1]]; Q = [tuple(lerp(o[j], sum(a * p[j] for a, p in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), K)), m) for j in (0, 1)) for o, u in zip(Q, [i / 40 for i in range(41)])]      # one round bow, so the paper never folds over itself
    P, D = flat(Q, 0, 0); n = len(P); Y = [lerp(head[1] + .05, base[1], lerp(ease((i / (n - 1) - .20) / .50), 1 - ease((p[2] - .6) / 1.9), wet)) for i, p in enumerate(P)]; S.strip(name, (skin(), (-10, 0, 1460, 560), 1., 1440), [(p[0], y, p[2]) for p, y in zip(P, Y)], D, [w * (.92 + .5 * i / n) for i in range(n)], tile=w * 3.43, shade=shade)
def spiral_band(S, t, s, turn, x=0., y=0., h=2.3, z=.86, name='roll', shade=1., r0=R0, lay=LAY, long=LONG, bow=0., dip=0., whole=LONG, loose=False, start=.5):
    """a band standing on its edge. s meters are already rolled up around x, y, the rest runs to the right   turn: where the outer end leaves the roll, 0 front, 90 right, 130 behind it   loose: show the loose end also when turn is not 0
    r0: radius of the hole   lay: distance between two layers   bow: the loose end bends away from us   dip: 0 to 1, the loose end goes down into the water, start: after how many meters   whole: length of the whole body, for its width"""
    rho = lambda g: math.sqrt(r0 ** 2 + lay * g / math.pi); phi = lambda g: math.tau * (rho(g) - r0) / lay; P, D = [], []; n = 420; W = lambda g: h * body_width(g, whole); th = math.radians(turn) - math.pi / 2; T = (-math.sin(th), math.cos(th)); R = rho(s)
    for i in range(n):
        g = long * i / (n - 1); low = .5 * (h - W(g))
        if g <= s: a = th - (phi(s) - phi(g)); q = rho(g); P.append((x + q * math.cos(a), y + q * math.sin(a), z - low)); D.append((0, 0, 1))
        elif turn and not loose: break
        else: d = g - s; k = dip * .60 * max(d - start, 0); P.append((x + R * math.cos(th) + T[0] * d, y + R * math.sin(th) + T[1] * d + bow * d ** 2, z - low - k * .5 * max(d - start, 0))); D.append((k * T[0], k * T[1], 1))
    S.strip(name, (skin(), (-10, 0, 1460, 560), 1., 1440), P, D, [W(long * i / (n - 1)) for i in range(len(P))], tile=h * 3.43, rim='#ffd27a', shade=shade); return P[-1]
def lantern_snake(S, t, x, y, lit, size=1., pose={}, dots=1.6, roll=-6, name='lan', z=.86, head=(1.0, 1.62), foam=True, end=40, front=True):
    """rolled up around the lantern, her head rests on the front. lit 0 to 1   end: where the outer end lies, 40 front, 90 right   front: False leaves the head out"""
    zz = z + .05 * wobble(t, 1); spiral_band(S, t, LONG, end, x, y, 2.3 * size, zz, name); S.glow(name + 'g1', (x, y + 2.1, zz + .1), 9 * size, .8 * lit); S.glow(name + 'g2', (x, y - 1.35, zz + .1), 3.2 * size, .38 * lit, color='#ffe9a0')
    if foam: S.draw(name + '_foam', art('splash', seed=2, n=6), (x, y - 1.3, zz - 1.2 * size), size=.5 * size, stretch=(1.05, .55))
    if front: H = (x + head[0] * size, y - 1.55, zz + head[1] * size + .02 * math.sin(1.5 * t)); coil_neck(S, t, name + '_neck', H, (x + .55 * size, y + 1.35 * size, zz - .35 * size), .30 * size, 1.12 * size); face(S, t, name + '_head', H, .30 * size, roll + wobble(t, 2), dots=dots, **pose)
