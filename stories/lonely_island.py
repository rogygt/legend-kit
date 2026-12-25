"""THE LONELY ISLAND. A giant turtle carries an island, and everybody thinks it is land.
Old: sailors who land on a sea animal and take it for an island. The Zaratan of Arabic sea tales is a turtle like that, the Aspidochelone of the old Greek animal book is a relative.
New: that she is lonely, the girl, the hello and the breakfast. Works wide and upright: every shot has a camera for both (S.tall)."""
import math
from kit.stage import *
from kit.rig import *
from kit.turtle import *
from kit import world
world.SEA[:] = SEA_DAY                                                            # the same six rows of waves, in morning teal instead of night blue
LENGTH, SHOTS = 22.6, []
VOICES = {'Nia': 'Samantha', 'Turtle': 'Moira'}                                   # computer voices, only used on a Mac
LINES = [
    ('Nia', 'All the sailors called it an island.', 0.5),
    ('Nia', 'Nobody ever looked underneath.', 3.3),
    ('Turtle', 'They come. They rest. They go.', 6.9),
    ('Turtle', 'Nobody says hello.', 10.5),
    ('Nia', 'Hello, turtle!', 13.6),
    ('Turtle', 'You can see me?', 15.9),
    ('Nia', 'So I stayed for breakfast.', 18.6),
]
def shot(a, b):
    def keep(f): SHOTS.append((a, b, f)); return f
    return keep
def frame(S, t):
    a, b, f = next((q for q in SHOTS if q[0] <= t < q[1]), SHOTS[-1]); S.fade(1); S.glowing, S.corners = .14, .20; f(S, t, (t - a) / (b - a))
mix = lambda A, B, u: tuple(lerp(a, b, u) for a, b in zip(A, B))
def cam(S, wide, tall):
    """one camera for each format: (at, look, lens, roll)"""
    S.camera(*(tall if S.tall else wide))
blink = lambda b, *T: any(q < b < q + .12 for q in T)
q1 = lambda x: round(x, 1)
q2 = lambda x: round(x * 20) / 20                                                 # poses in small steps, so fewer different drawings have to be printed


# ---------------------------------------------------------------- the places
def morning(S, t, sunat, size=3.2, at=0., birds=(0, 0), isle=True):
    """sky, sun with rays, clouds, land in the haze, gulls"""
    S.draw('sky', (dawn(), SKY_BOX, 1.), (at, 92, -10), size=9.4, anchor=(1200, 1350), stretch=(1., .92 if S.tall else .60)); x, z = sunat
    S.glow('sunglow', (x, 70, z), 15 * size, .55, color='#ffd98a'); S.rays('sunray', (x, 69, z), 17 * size, .20, 12, t); S.draw('sun', (sun(), SUN_BOX, 1.), (x, 66, z), size=size * (1 + .012 * math.sin(1.4 * t)))
    for i, (k, X, Z, y, q, c, l) in enumerate(((0, -36, 21, 64, 3.0, '#ffe9c8', '#ffffff'), (2, 14, 27, 66, 2.8, '#ffdfb4', '#fffbe8'), (1, -30, 8.4, 54, 2.5, '#ffc79a', '#fff2cc'), (3, 24, 12.5, 56, 3.4, '#ffd2a4', '#fff6d6'), (2, -56, 6.0, 58, 2.4, '#ffb48c', '#ffe9bc'), (1, 34, 5.2, 52, 2.6, '#ffbb90', '#ffeec2'), (0, -12, 40, 68, 3.0, '#d9efdf', '#ffffff'), (3, 12, 49, 70, 3.4, '#cbe8de', '#ffffff'))): S.draw(f'cloud_{i}', art(f'cloud{k}', color=c, light=l), (at + X + .25 * t * (1 + i % 3) * (1 if i % 2 else -1), y, Z), size=q)
    if isle: S.draw('isles', (isles(), ISLES_BOX, .9, 2400), (at + 4, 44, .1), size=1.5, repeat=4)
    if birds:
        for i, (X, y, Z, v, ph) in enumerate(((-7 + birds[0], 14, 7.6 + birds[1], .9, 0), (-4.6 + birds[0], 16, 8.7 + birds[1], .8, 1.3), (6.5 + birds[0] * .5, 20, 10.2 + birds[1], -.7, 2.4))): f = math.sin(5.2 * beat(t) + ph); S.draw(f'gull{i}', (gull(q1(f)), GULL_BOX, 2.), (at + X + v * t * .5, y, Z + .25 * math.sin(.9 * t + ph)), size=.9, roll=6 * math.sin(.8 * t + ph))
ROWS = {0: (34, .15, 2., 8), 1: (24, .06, 1.6, 7), 2: (15, 0, 1.3, 6), 3: (3.4, .24, 1., 5), 4: (.3, -.2, .9, 5), 5: (-3.4, -.95, .9, 4)}
def sea(S, t, rows=(0, 1, 2, 3, 4, 5), at=0., drop=lambda k: 0.):
    for k in rows: y, z, q, n = ROWS[k]; S.draw(f'wave{k}', f'wave{k}', (at * (1 - .8 * (k < 2)) + (.9 - .1 * k) * math.sin(.45 * t + 1.7 * k) * (1 if k % 2 else -1), y, z + .07 * math.sin(.9 * t + 1.3 * k) - drop(k)), size=q, repeat=n)
def cut_sea(S, t, at=0.):
    """the sea cut open: deep water behind her, a thin sheet of water in front of her"""
    S.draw('deep', (water(), WATER_BOX, 1.4, 1600), (at + .5 * math.sin(.4 * t), 9.5, .02), size=2.2, repeat=5); S.draw('veil', (water(True), WATER_BOX, 1.4, 1600), (at - .5 * math.sin(.5 * t), 5., .02 + .06 * math.sin(.9 * t)), size=1.9, repeat=5)
PALM = dict(col='#58a548', dark='#2a6b41', trunk='#b0764c')
def isle(S, t, x, y, z=0., size=1., dots=1.5, name='turtle', bob=1., box=TURTLE_BOX, pin=0, **pose):
    """the turtle with everything that grows on her. Returns a function that turns a point of her drawing into a place on the stage"""
    zz = z + .10 * bob * wobble(t, 1.) * size; r = .9 * bob * wobble(t, 2.6, .8); a = math.radians(r); at = lambda u, v, dy=0.: (x + .01 * size * (u * math.cos(a) - v * math.sin(a)), y + dy, zz + .01 * size * (-v * math.cos(a) - u * math.sin(a)))
    S.draw(name, (turtle(**pose), box, dots), at(pin, 0), size=size, roll=r, anchor=(pin, 0))
    for i, (u, v, dy, q, fl, w) in enumerate(((-250, -160, .95, .48, 0, -7), (-150, -178, 1.15, .38, 1, 4), (330, -140, .95, .52, 1, 7), (236, -190, 1.2, .40, 0, -3))): S.draw(f'palm{i}', art('palm', **PALM), at(u, v, dy), size=q * size, roll=r + w + 1.6 * math.sin(.8 * t + i * 1.7), flip=bool(fl))
    return at
def bubbles(S, t, at, n=9, h=7., w=1.6, size=.35, seed=0):
    for i in range(n): k = (t * (.16 + .05 * ((i * 7) % 5) / 5) + i * .37 + seed) % 1.; S.draw(f'bub{seed}_{i}', (bubble(), BUBBLE_BOX, 1.5), (at[0] + w * math.sin(i * 2.4) + .15 * math.sin(3 * t + i), at[1] - .1 * (i % 3), at[2] + h * k), size=size * (.4 + .6 * ((i * 3) % 7) / 7) * min(1, 6 * k, 5 * (1 - k)) + .001)
def school(S, t, x, y, z, v=.8, n=6, size=.5, seed=0):
    for i in range(n): c = (('#ffb347', '#e0653c'), ('#ff8f7a', '#c9465a'), ('#ffe07a', '#e8953c'))[i % 3]; S.draw(f'fish{seed}_{i}', (fish(*c, wag=q1(math.sin(9 * beat(t) + i * 2))), FISH_BOX, 2.), (x - v * t + 1.25 * (i % 3) + .5 * (i // 3), y + .15 * i, z - .75 * (i // 3) + .4 * math.sin(i * 2.2) + .12 * math.sin(2 * t + i)), size=size * (.8 + .1 * (i % 4)), flip=v < 0)
SAD = dict(brow=.9, smile=-.8, soft=.7, sprout=-.8)


# ---------------------------------------------------------------- the shots
@shot(0, 6.5)
def underneath(S, t, u):
    """one long shot: an island in the sunrise. Then the paper waves in front fall away, one after the other, and there she is"""
    k = ramp(t, 3.15, 5.0); kt = ramp(t, 2.6, 4.3); b = beat(t); push = ramp(t, 4.6, 7.2); c1, c2 = .9 * math.sin(.35 * t - .6), .25 * math.sin(.8 * t)
    cam(S, ((lerp(-3.0 + .75 * t, -2.9, k) + c1 * .3, lerp(-12.2 + .35 * t, -17.4, k) + 1.6 * push, lerp(2.8, .1, k)), (lerp(.3, -2.3, k), 6, lerp(2.75, -.55, k)), 30, lerp(.8, -.5, u) + c2 * .3),
           ((lerp(-2.4 + .6 * t, -4.0, kt) + c1 * .2, lerp(-15.6 + .4 * t, -17.6, kt) + 2.4 * push, lerp(3.4, .2, k)), (lerp(.2, -4.9, kt), 6, lerp(3.6, -.2, k)), 30, lerp(.8, -.5, u)))
    S.light(mix((1.05, 1.0, .95), (1.0, 1.0, .98), k), ((3, 3, 8), '#ffc36b', .22, 7)); morning(S, t, (9.5, 21.5) if S.tall else (13.5, 15.5), 3.0, at=-1); far = 26 if S.tall else 11
    sea(S, t, drop=lambda q: 0 if q < 3 else far * ease((t - 3.15 - .24 * (q - 3)) / 1.15) ** 1.4); cut_sea(S, t, -2)
    S.draw('ship0', (ship(), SHIP_BOX, 1.6), ((-7.4 if S.tall else -9.2) + .30 * t, 19, .15 + .10 * math.sin(1.1 * t)), size=.92, roll=2.5 * math.sin(.9 * t)); S.draw('ship1', (ship('#ffdcc0', '#3f98a0', '#6a3c46'), SHIP_BOX, 1.6), (19.6 - .22 * t, 20.5, .15 + .10 * math.sin(1.1 * t + 2)), size=.8, roll=2.5 * math.sin(.9 * t + 1), flip=True)
    x = 1.5 - .26 * t; f = q2(math.sin(math.tau * b / 2.4) * ramp(b, 3.0, 3.6)); isle(S, t, x, 6, dots=1.7, head=(-880, 262), flap=f, **SAD, lid=q1(.42 + (.6 if blink(b, 5.6) else 0)), gaze=(-.2, q1(.5 - .9 * ramp(b, 4.9, 5.4) + .9 * ramp(b, 6.0, 6.4))), sway=q1(math.sin(1.6 * b)))
    sx = x + (4.6 if S.tall else 6.9) - .10 * t; row = 4.2 * b; S.draw('nia', (skiff(NIA, back=False, gaze=(-.7, -.1), turn=-.8, smile=.3, blink=blink(b, 2.2, 4.9), right=((66, -44), (q1(30 + 12 * math.cos(row)), q1(-40 + 8 * math.sin(row))), 'fist'), left=((-66, -46), (q1(-34 + 12 * math.cos(row)), q1(-44 + 8 * math.sin(row))), 'fist')), SKIFF_BOX, 2.4), (sx, 5.4, .36 + .06 * wobble(t, 5)), size=.68, roll=2.2 * wobble(t, 3))
    for i, (X, q) in enumerate(((-5.6, .62), (5.9, .5), (-2.4, .42), (2.6, .42))): S.draw(f'foam{i}', (foam(i), FOAM_BOX, 1.6), (x + X, 4.9 - .02 * i, -.05 + .06 * math.sin(1.7 * t + i)), size=q, stretch=(1.25, .5), alpha=.92)
    if t > 3.0:
        S.draw('reef', (reef(), REEF_BOX, .9, 2400), (-3, 9.0, lerp(-17, -8.6 if not S.tall else -12.2, k)), size=1.15, repeat=3); S.rays('shaft', (x - 3, 8.4, .4), 13, .34 * k, 8, t, spread=100, start=-44); school(S, t, 3.6 if not S.tall else .4, 7.2, -6.4 if not S.tall else -8.2, .55, 6, .62); bubbles(S, t, (x - 10.6, 5.2, -3.4), 7, 3., .7, .5)
        for i, (X, Z, q, s_) in enumerate(((-10.8, -9.4, 1.0, 1), (6.4, -9.6, .92, 2)) if not S.tall else ((-10.2, -14.5, 1.15, 1), (1.2, -14.8, 1.2, 2), (-4.6, -15.6, .8, 3))): S.draw(f'kelp{i}', (kelp(s_, '#0b4a58', '#2a8a86'), KELP_BOX, 1.3), (X, -2.5, Z - 9 * (1 - k)), size=q, roll=3 * math.sin(.9 * t + i * 2))
    S.motes('motes', t, 60, ((-11, 9), (-6, 12), (-7 * k + .4, 9)), .045, strength=.8)


@shot(6.5, 12.2)
def nobody(S, t, u):
    """close, under water. A small fish comes by. It does not stay either"""
    b = beat(t); m = S.talk('Turtle', b); X, Z = 0., (-14.5 if S.tall else -9.2); e = ease(u)
    cam(S, ((.4 + .3 * e, -12.6 + 1.7 * e, Z + .1), (.75 - .15 * e, 0, Z + .62), 34, .9 - 1.6 * u), ((.40 + .15 * e, -14.6 + 1.7 * e, Z + .2), (.72 - .1 * e, 0, Z + .0), 34, .9 - 1.6 * u)); tall = S.tall
    S.light((.98, 1.0, 1.0), ((-3.5, -3, Z + 5), '#ffd890', .30, 5)); S.draw('sky', (dawn(), SKY_BOX, 1.), (0, 92, -10), size=9.4, anchor=(1200, 1350)); S.draw('deep', (water(), WATER_BOX, 1.4, 1600), (.5 * math.sin(.4 * t), 16, 0), size=2.2, repeat=4)
    S.rays('shaft', (3.5, 13, 1.), 22 if not tall else 34, .42, 9, t, spread=110, start=-62); S.draw('reef0', (reef('#1b7f90', '#7fd6c8', 6), REEF_BOX, .9, 2400), (3, 13.5, Z - 3.9 - 2.2 * tall), size=1.0, repeat=3); S.draw('reef', (reef(), REEF_BOX, .9, 2400), (-4, 8.5, Z - 4.4 - 2.0 * tall), size=1.0, repeat=3); school(S, t - 6.5, 6.5, 9.5, Z + (2.9 if not tall else 5.4), .75, 6, .62); school(S, t - 6.5, -6., 11, Z - 1.6, -.5, 5, .5, 3)
    # the fish: comes to her nose, looks, is gone
    come, go = 1 - (1 - ramp(t, 8.3, 9.4)) ** 1.6, ease((t - 10.0) / .42) ** 1.5; nx, nz = (-4.05, -.35) if not tall else (-1.75, -2.95); fx, fz = lerp(-9.5, nx, come), nz + lerp(-1.6, 0, come) + .08 * math.sin(3 * t); hope = ramp(b, 9.0, 9.5) * (1 - ramp(b, 10.15, 10.6)); near = ramp(b, 8.6, 9.0) * (1 - ramp(b, 10.3, 10.7))
    S.draw('friend', (fish('#ffb347', '#e0653c', q1(math.sin((9 + 14 * (go > 0)) * b))), FISH_BOX, 3.5), (fx - 9 * go, -.5, Z + fz + 2.2 * go), size=1.0 if not tall else .95, flip=go < .02, roll=-10 * go)
    lid = .42 - .26 * hope + .14 * ramp(b, 10.6, 11.4) + (.6 if blink(b, 7.9, 9.75, 11.75) else 0)
    S.draw('bust', (bust(mouth=q1(.62 * m), brow=q1(.9 - .25 * hope), smile=q1(-.8 + 1.0 * hope), soft=q1(.6 + .35 * hope), up=q1(.6 * hope), lid=round(min(lid, 1), 2), gaze=(q1(-.15 - .7 * near + .25 * ramp(b, 11, 11.5)), q1(-.35 + .75 * ramp(b, 7.6, 8.2) - .1 * near + .25 * ramp(b, 10.6, 11.2) + .4 * near * tall)), near=170 * tall, sprout=q1(-.8 + .6 * hope), sway=q1(math.sin(1.6 * b)), tilt=q1(-2 * hope + 3 * ramp(b, 10.6, 11.6) + 1.2 * math.sin(1.1 * b))), BUST_BOX, 2.1), (X, 0, Z + .10 * wobble(t, 1)), size=1., roll=.8 * wobble(t, 2))
    bubbles(S, t, (-2.6, -.3, Z - .4), 8, 5.5, .5, .42); bubbles(S, t, (5.5, 4, Z - 4), 9, 9, 2.5, .5, 5)
    for i, (x, z, q, s_) in enumerate(((-5.0, -7.6, .80, 1),) if not tall else ((-2.9, -8.9, .62, 1), (.4, -9.7, .55, 3))): S.draw(f'kelp{i}', (kelp(s_, '#0b4a58', '#2a8a86'), KELP_BOX, 1.6), (x, -2.4, Z + z), size=q, roll=3 * math.sin(.9 * t + i * 2))
    S.motes('motes', t, 50, ((-7, 8), (-3, 10), (Z - 6, Z + 7)), .035, drift=(.05, 0, .12), strength=.7)


@shot(12.2, 15.2)
def hello(S, t, u):
    """she lifts her head out of the water. In front of it sits a very small girl"""
    b = beat(t); w = 1 - (1 - ramp(t, 12.25, 13.35)) ** 1.4; wb = 1 - (1 - ramp(b, 12.25, 13.35)) ** 1.4; tall = S.tall; m = S.talk('Nia', b); size = 1.35; X = 11.6 if not tall else 11.0
    cam(S, ((-.9 + .7 * u, -10.4 + .9 * u, 1.9), (.1, 6, 3.25), 30, -.7 + 1.2 * u), ((-.7 + .5 * u, -11.8 + .9 * u, 2.3), (.05, 6, 3.7), 29, -.7 + 1.2 * u))
    S.light((1.05, 1.0, .95), ((-6, 2, 6), '#ffc36b', .30, 7)); morning(S, t, (-7.5, 15.5) if not tall else (-9.5, 25.), 3.0, at=0, birds=(-3.2, 2.0) if not tall else (3.4, 5.)); sea(S, t); cut_sea(S, t); hv = lerp(205, -300 - 45 * tall, wb)
    at = isle(S, t, X, 6, size=size, dots=1.85, box=(-1290, -760, 1500, 1000), pin=-760, flap=0, head=(-800, round(hv)), hs=.70, brow=q1(1 - .3 * ramp(b, 13.6, 14)), mouth=q1(.22 * ramp(b, 13.75, 14.1)), smile=q1(-.6 + .4 * ramp(b, 14.0, 14.5)), soft=q1(.6 + .4 * ramp(b, 13.7, 14.2)), up=q1(.9 * ramp(b, 13.7, 14.0)), lid=round(.40 - .32 * ramp(b, 13.65, 13.9) + (.6 if blink(b, 13.2, 14.75) else 0), 2), gaze=(q1(-.75 * ramp(b, 12.6, 13.1)), q1(.1 + .7 * ramp(b, 12.6, 13.1))), sprout=q1(-.7 + .5 * ramp(b, 13.7, 14.4)), sway=q1(math.sin(1.6 * b) + 2 * (1 - wb)), tilt=q1(-4 * wb))
    n = at(-600, 0)
    if tall: S.draw('wavex', 'wave4', (.6 * math.sin(.5 * t + 1), -3.0, -1.18 + .06 * math.sin(.9 * t)), size=.8, repeat=5)
    for i, (dx, q) in enumerate(((-.9, .62), (.6, .5))): S.draw(f'foam{i}', (foam(i + 3), FOAM_BOX, 1.8), (n[0] + dx, 3.6 - .02 * i, -.05 + .06 * math.sin(2 * t + i)), size=q * (1 + .5 * math.exp(-2.5 * max(t - 12.75, 0))), stretch=(1.2, .55 + .6 * math.exp(-2.2 * max(t - 12.75, 0))))
    for i in range(12): d = (t - 12.75 - .09 * i); p = at(-1010 + 38 * i, hv + 150); (S.draw(f'drop{i}', (bubble(), BUBBLE_BOX, 1.5), (p[0], 5.8, p[2] - 4.4 * d * d), size=.20 + .06 * (i % 3)) if 0 < d < .95 else None)
    gx, gy, gs = (-4.2, .9, .82) if not tall else (-1.62, -2.6, .86); wv = ramp(b, 13.4, 13.7); a = math.sin(9 * b) * wv; S.draw('nia', (skiff(NIA, gaze=(.8, q1(-.1 - .7 * wb)), turn=.8, up=q1(.9 * wb), smile=q1(.2 + .7 * wv), mouth=q1(max(m, .35 * wb * (1 - ramp(b, 13.2, 13.5)))), blink=blink(b, 13.3), tilt=q1(-7 * wb), right=((q1(lerp(66, 86, wv)), q1(lerp(-44, -92, wv))), (q1(lerp(60, 106 + 16 * a, wv)), q1(lerp(-6, -152, wv))), 'open' if wv > .3 else 'fist'), left=((-62, -44), (-66, -6), 'fist')), SKIFF_BOX, 3.2), (gx, gy, (.12 if not tall else -.86) + .10 * wobble(t, 5) + .25 * ramp(t, 12.4, 12.8) * math.exp(-1.8 * max(t - 12.8, 0)) * math.sin(7 * t)), size=gs, roll=2.6 * wobble(t, 3))
    S.motes('motes', t, 60, ((-10, 9), (-5, 12), (.4, 9)), .045, strength=.8)


@shot(15.2, 18.3)
def seen(S, t, u):
    """somebody sees her. The flower on her head opens"""
    b = beat(t); m = S.talk('Turtle', b); j = ramp(b, 17.0, 17.5); Z = 3.1; e = ease(u); tall = S.tall; bloom = ramp(b, 16.9, 17.7)
    cam(S, ((-.8 + .7 * u, -13.6 + 1.7 * e, 3.2), (-.45, 0, Z + 1.02), 35, .7 - 1.3 * u), ((-.5 + .5 * u, -14.6 + 1.9 * e, 3.1), (-.05, 0, Z + .35), 34, .7 - 1.3 * u))
    g = ramp(t, 16.8, 18.0); S.light(mix((1.0, .97, .96), (1.10, 1.03, .92), g), ((-4, -2, Z + 2), '#ffc36b', .24 + .22 * g, 5)); morning(S, t, (-19.5, 14.5) if not tall else (-9.5, 24.), 3.4, at=-2, birds=(9, 2.) if not tall else (3, 9)); sea(S, t, rows=(0, 1, 2), at=0); S.draw('wave3', 'wave3', (.4 * math.sin(.5 * t), 6.5, -.1), size=1., repeat=5)
    for k, y, z in ((4, -.9, -.12), (5, -3.8, -.80)): S.draw(f'wave{k}', f'wave{k}', (.5 * math.sin(.45 * t + k), y, z + .07 * math.sin(.9 * t + k)), size=.8, repeat=5)
    S.draw('bust', (bust(UP, shell=False, mouth=q1(max(.72 * m, .22 * ramp(b, 15.2, 15.5) * (1 - ramp(b, 16.9, 17.1)))), brow=q1(.75 - .35 * j), up=q1(1 - .5 * j), smile=q1(-.2 + 1.15 * j), soft=q1(.8 + .2 * ramp(b, 15.6, 16.6)), lid=round(.06 + .08 * j + (.9 if blink(b, 15.55, 17.15) else 0), 2), low=q1(.45 * j), gaze=(-.5, q1(.55 - .1 * j)), tear=q2(ramp(b, 17.2, 18.3)) if b > 17.2 else 0, sprout=q2(-.5 + 1.5 * bloom), sway=q1(math.sin(1.8 * b) * .8 + 2.4 * math.sin(11 * (b - 17.3)) * math.exp(-3 * abs(b - 17.5))), tilt=q1(3 - 6 * j + 1.2 * math.sin(1.3 * b))), BUST_BOX, 2.2), (0, 0, Z + .07 * wobble(t, 1)), size=1.)
    S.draw('foam0', (foam(4), FOAM_BOX, 1.8), (2.35, -.45, (-.20 if tall else .05) + .05 * math.sin(2 * t)), size=.72, stretch=(1.15, .6))
    for i in range(9): d = (t - 17.35 - .03 * i); a = math.tau * i / 9 + .3; (S.draw(f'pollen{i}', art('spark'), (.25 + 1.5 * (1 - math.exp(-3 * d)) * math.cos(a), -.2, Z + 3.45 + 1.3 * (1 - math.exp(-3 * d)) * math.sin(a) - .25 * d * d), size=.9 * max(0, 1 - d / .95), add=1) if 0 < d < .95 else None)
    S.motes('motes', t, 60, ((-7, 7), (-4, 10), (.4, 8)), .04, strength=.7 + .3 * g)


@shot(18.3, 22.6)
def breakfast(S, t, u):
    """the smallest breakfast table of the world. Then the paper waves fall away once more: the same picture as in the beginning, only that nobody is alone in it"""
    b = beat(t); m = S.talk('Nia', b); n = t - 18.3; k = ease((t - 19.6) / 2.1); open_ = ramp(t, 20.3, 21.6); tall = S.tall; x = .35 - .18 * n
    cam(S, ((lerp(-6.5, -2.9, k) + .10 * n, lerp(-4.0 + .35 * n, -17.6, k), lerp(4.5, 1.0, k)), (lerp(-6.7, -2.4, k), 6, lerp(4.25, .55, k)), lerp(32, 30, k), .8 - 1.2 * u), ((lerp(-7.0, -4.2, k) + .1 * n, lerp(-7.2 + .35 * n, -17.2, k), lerp(4.6, 1.2, k)), (lerp(-7.1, -4.3, k), 6, lerp(4.2, .9, k)), 31, .8 - 1.2 * u))
    S.light((1.08, 1.02, .93), ((-9, 3, 7), '#ffc36b', .28, 7)); morning(S, t, (lerp(-18.2, -23, k), 13.4) if not tall else (lerp(-13, -20.5, k), lerp(13.2, 15.4, k)), 4.0, at=-3); far = 28 if tall else 11; sea(S, t, at=-3, drop=lambda q: 0 if q < 3 else far * ease((t - 20.25 - .20 * (q - 3)) / 1.05) ** 1.4); cut_sea(S, t, -3)
    S.draw('ship0', (ship(), SHIP_BOX, 1.6), (-22.6 + .32 * t, 19, .15 + .10 * math.sin(1.1 * t)), size=.92, roll=2.5 * math.sin(.9 * t)); S.draw('ship1', (ship('#ffdcc0', '#3f98a0', '#6a3c46'), SHIP_BOX, 1.6), (16.6 - .25 * t, 20.5, .15 + .10 * math.sin(1.1 * t + 2)), size=.8, roll=2.5 * math.sin(.9 * t + 1), flip=True)
    look = ramp(b, 20.5, 20.8); hx, hy = -760, -300; nod = q1(1.6 * math.sin(2.1 * b)); f = q2(math.sin(math.tau * b / 2.) * ramp(b, 20.0, 20.6)); at = isle(S, t, x, 6, dots=1.85, box=(-1290, -760, 2160, 1100) if t < 20.2 else TURTLE_BOX, pin=-700, flap=f, head=(hx, hy), hs=.70, tilt=nod, smile=1, happy=1 if look < .3 else 0, lid=1 if look < .3 or blink(b, 21.7) else round(.5 - .32 * look, 1), low=.4 if look >= .3 else 0, soft=1, brow=.2, up=q1(.5 * look), gaze=(0, -.8), sprout=1, sway=q1(1.4 * math.sin(2.1 * b)))
    a = math.radians(nod); s = at(hx - 62 + 160 * math.sin(a), hy - 166); bite = ramp(b, 20.6, 20.85) * (1 - ramp(b, 21.5, 21.8)); S.draw('nia', (sitting(NIA, q1(3.2 * b % math.tau), snack=1, smile=1, mouth=q1(max(m, .6 * bite * (.5 + .5 * math.sin(14 * b)))), blink=blink(b, 19.4) or bite > .6, gaze=(q1(-.3 + .3 * k), .1), up=.4, tilt=q1(3 * math.sin(2.1 * b)), right=((74, -44), (q1(lerp(58, 26, bite)), q1(lerp(-62, -104, bite))), 'fist'), left=((-64, -40), (-50, -6), 'flat')), PERSON_BOX, 3.4), (s[0], 5.4, s[2]), size=.60, roll=nod)
    for i, (X, q) in enumerate(((-6.9, .56), (-5.7, .62), (5.9, .5), (-1.4, .42), (2.6, .42))): S.draw(f'foam{i}', (foam(i), FOAM_BOX, 1.6), (x + X, 4.9 - .02 * i, -.05 + .06 * math.sin(1.7 * t + i)), size=q, stretch=(1.25, .5))
    if t > 20.2:
        S.draw('reef', (reef(), REEF_BOX, .9, 2400), (-3, 9.0, lerp(-17, -8.6 if not tall else -11.6, open_)), size=1.15, repeat=3); S.rays('shaft', (x - 3, 8.4, .4), 13, .34 * open_, 8, t, spread=100, start=-44); bubbles(S, t, (x - 4.5, 5.2, -6.), 7, 5., .8, .5)
        school(S, t - 20.2, 1.2, 5.3, -4.6, .5, 6, .72); school(S, t - 20.2, -7.4, 7.2, -3.0, .5, 6, .72, 3); S.draw('friend', (fish('#ffb347', '#e0653c', q1(math.sin(9 * b))), FISH_BOX, 3.), (x - 9.6 + .15 * math.sin(2 * t), 5.2, -1.7 + .15 * math.sin(2.6 * t)), size=.95)
        if tall: school(S, t - 20.2, -3.5, 7.4, -8.2, .5, 6, .72, 5)
        for i, (X, Z, q, s_) in enumerate(((-10.6, -9.6, .95, 1), (6.2, -9.8, .9, 2)) if not tall else ((-10.4, -14.0, 1.0, 1), (1.4, -14.4, 1.05, 2))): S.draw(f'kelp{i}', (kelp(s_, '#0b4a58', '#2a8a86'), KELP_BOX, 1.3), (X, -2.5, Z - 9 * (1 - open_)), size=q, roll=3 * math.sin(.9 * t + i * 2))
    S.motes('motes', t, 80, ((-12, 9), (-8, 12), (.4 - 7 * open_, 10)), .045, strength=.9); S.fade(1 - ramp(t, 22.15, 22.58))
