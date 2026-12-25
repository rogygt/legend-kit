"""THE HUNGRY SERPENT. One shot is one function: camera first, then light, then everything that is there.
u runs from 0 to 1 inside the shot, t is the time of the story in seconds."""
import math
from kit.stage import *
from kit.rig import *
from kit.rig import rowing as rowing_pose
LENGTH, SHOTS = 97.4, []
# who speaks, what, and at which second. voices.py turns this into sound and mouth movement
LINES = [
    ('Fisher', 'When I was a boy, something used to eat the moon. One bite, and it was gone.', 3.1),
    ('Fisher', 'A few nights later, it was back.', 9.75),
    ('Fisher', 'Nobody asked why.', 13.75),
    ('Fisher', 'We banged our pots, and we waited.', 15.65),
    ('Fisher', 'Then I got old.', 20.0),
    ('Fisher', 'And one night, I rowed out to ask.', 22.45),
    ('Fisher', "That's enough now.", 30.9),
    ('Serpent', "I'm hungry.", 33.4),
    ('Fisher', "You've been eating the moon all my life!", 36.4),
    ('Serpent', 'I know.', 40.4),
    ('Serpent', "I still can't feel it.", 42.7),
    ('Fisher', 'Oh.', 51.3),
    ('Fisher', 'You poor thing.', 53.1),
    ('Fisher', "You don't have an inside.", 55.5),
    ('Serpent', 'Is that bad?', 60.3),
    ('Fisher', 'No. We can fix that.', 63.1),
    ('Serpent', "Oh. It's warm.", 77.9),
    ('Fisher', 'It never touched the moon again.', 82.3),
    ('Fisher', 'But some nights,', 86.0),
    ('Fisher', 'far out on the water, you can see a small light.', 87.6),
    ('Fisher', "That's not a boat.", 93.0),
]
def shot(a, b):
    def keep(f): SHOTS.append((a, b, f)); return f
    return keep
def frame(S, t):
    a, b, f = next((q for q in SHOTS if q[0] <= t < q[1]), SHOTS[-1]); S.fade(1); f(S, t, (t - a) / (b - a))
FISH = '#ffb45a'                                                                 # color of lantern light
MOONLIT, DARK, GOLD = (.95, .92, 1.0), (.26, .30, .52), (1.12, .98, .80)
mix = lambda A, B_, u: tuple(lerp(a, b, u) for a, b in zip(A, B_))
def lamp(L, k=1.7, r=2.6): return (L[0], L[1] - .7, L[2]), FISH, k, r
def closer(c, p, y):
    """the point in the plane y that the camera c sees exactly where p stands. Third value: how much smaller things have to be there"""
    k = (y - c[1]) / (p[1] - c[1]); return c[0] + (p[0] - c[0]) * k, c[2] + (p[2] - c[2]) * k, k
WIDE = dict(T=.60, H=.82, E=.60, U=.78, N=.88, G=.88, R=.66, Y=.66, S=.60, P=.62)      # how wide each letter of the title is


@shot(0, 5.0)
def title(S, t, u):
    d = ease((t - 1.75) / 2.5); e = ease((t - 3.2) / 2.2); S.camera((.5 * math.sin(.4 * t), -14 + 1.6 * t * (1 - d) + 3.6 * d, lerp(19.4, 2.15, d) + .1 * math.sin(t)), (.2, 30, lerp(20.6, 7.4, d) - .4 * e), lerp(33, 31, d), .6 * math.sin(.5 * t)); S.fade(ramp(t, 0, .5))
    S.light(MOONLIT, ((0, 20, 20), '#ffd9a0', .35, 30)); S.night(t, moon_at=(0, 24), moon_size=3.0, moon_y=62); S.sea(t)
    out = ramp(t, 1.7, 2.7)
    for j, (word, z, q) in enumerate((('THE HUNGRY', 20.75, .66), ('SERPENT', 18.75, .96))):
        B_ = [WIDE.get(c, .5) for c in word]; X = [0.]
        for a, b_ in zip(B_, B_[1:]): X.append(X[-1] + q * 2.12 * ((a + b_) / 2 + .055))
        for i, c in enumerate(word):
            if c == ' ': continue
            k = ease((t - .15 - .05 * i - .15 * j) / .5); r = 7 * math.sin(i * 2.3 + j); S.draw(f'L{j}{i}', art('letter', ch=c), (X[i] - X[-1] / 2 + (X[i] - X[-1] / 2) * 1.1 * out, -1 + .7 * math.sin(i * 1.7 + j) - 3 * out, z - 3.2 * (1 - k) + .09 * math.sin(1.6 * t + i) + (2.5 - 2 * j) * out), size=q * .98, roll=r + 1.6 * math.sin(1.3 * t + i), turn=16 * math.sin(.9 * t + i), alpha=k)
    for i, (x, y, z, k) in enumerate(((-9, 8, 13.5, 0), (8, 4, 11.4, 2), (-7, 0, 8.6, 1), (9, 12, 16.4, 1), (3, 14, 9.6, 3))): S.draw(f'near{i}', art(f'cloud{k}', color=('#4a3a86', '#3d3178', '#54407f')[i % 3]), (x + .3 * t * (-1) ** i, y, z), size=1.35, anchor=(300, 0))
    b = beat(t); S.draw('jetty', 'jetty', (0, -3.6, .82), size=.75, stretch=(1.2, .8)); S.draw('boy', (person(BOY, back=True, legs=False, tilt=-5 * ramp(b, 4., 4.8) + 1.5 * math.sin(b), left=((-54, -40), (-66, 4), 'flat'), right=((54, -40), (66, 4), 'flat')), PERSON_BOX, 2.), (.1, -3.7, 1.02), size=.62)
    S.draw('leavesL', 'leaves', (-4.7, -5.4, 5.35), size=.42, roll=10 + 2 * math.sin(.8 * t)); S.draw('leavesR', 'leaves', (5.0, -5.2, 5.5), size=.46, flip=True, roll=-12 + 2 * math.sin(.7 * t + 1)); S.motes('motes', t, 70, ((-9, 9), (-4, 14), (.3, 24)), .045)


@shot(5.0, 9.4)
def bite(S, t, u):
    """she takes the whole moon between her teeth: her mouth is open air, the moon hangs right inside it, then the jaws close"""
    snap = 8.22; n = t - snap; w = ramp(t, 5.0, 7.3); g = ramp(t, 6.6, 8.0); gulp = ease((n + .10) / .13); shake = .35 * math.exp(-7 * max(n, 0)) * math.sin(50 * n) * (n > 0); k = 0 if n < 0 else ramp(n, .02, .30)
    S.camera((-1.6 + 1.2 * u, -14 + 1.6 * u, 2.6 + shake), (-.6, 30, 11.2 + shake), 30 - 1.5 * ramp(t, 7.8, 8.2), -1.5 + 2 * u); S.light(mix(MOONLIT, DARK, k), ((-3, 18, 11), '#ffcf80', .5 * (1 - k), 14)); M = (-3.4, 11.6); S.night(t, moon=0, moon_at=(-8, 24), glitter=1 - k); S.sea(t); S.glow('moonshine', (M[0], 34, M[1] + 3.6), 26, .75 * (1 - ramp(n, -.04, .10))); S.rays('ray', (-3.9, 40, 16), 26, .22 * (1 - k), 10, t)
    mouthful(S, t, M, 20, 1.45, (15 * (1 - g) + .5 * math.sin(1.3 * t) * (1 - g), lerp(-19.5, 0, w)), (9.5, -6), lerp(.3, 1, ramp(t, 5.6, 7.2)), 0 if g < 1 else 1, gulp, roll=lerp(6, 22, w), glow=.9 * math.exp(-9 * abs(n)) * (n > -.12), dots=1.1, brow=-1, gaze=(-.6, -.1), lid=.05, width=4.2, bend=.9, phase=.12 * t, ear=-.3 + .5 * k)
    x = M[0] + 7 + 15 * (1 - g); hump(S, t, 21, 9, 5.6, 20.6, 3.3, 'h1', .1 * t); hump(S, t + 1, -13.5, 7, 2.6, 20.4, 2.3, 'h2', .1 * t)
    for i, X in enumerate((x + 9.2, 17, 25)): S.draw(f'splash{i}', art('splash', seed=i), (X, 19.2, -.1 + .3 * math.sin(2 * t + i)), size=1.7 * (1 if i else w + .01))
    S.motes('motes', t, 60, ((-12, 12), (-4, 18), (.3, 16)), .06); S.draw('far', 'far', (0, 27.5, .6), size=.8, repeat=5)


def beach_front(S, t, x=0.):
    S.night(t, moon=0, at=x); S.draw('palm0', 'palm', (x * .3 - 7.6, 9, 0), size=.95, roll=1.5 * math.sin(.7 * t)); S.draw('palm1', 'palm', (x * .3 + 9.4, 10, 0), size=1.1, flip=True, roll=1.5 * math.sin(.6 * t + 1)); S.draw('palm2', 'palm', (x * .3 + 1.6, 13, 0), size=1., roll=1.2 * math.sin(.65 * t + 2))
    for i, (X, y, k) in enumerate(((-11.5, 6.5, 1), (-3.6, 7.5, 0), (4.6, 6.8, 1), (12.8, 7.6, 0))): S.draw(f'hut{i}', f'hut{k}', (X, y, .9), size=.92); S.glow(f'hutglow{i}', (X, y - .2, 3.), 6, .35)
    S.draw('beach', 'beach', (0, 8.5, .55), size=1., repeat=2); S.draw('beach2', 'beach', (4, 3.2, .1), size=1., repeat=2)
    for i, X in enumerate((-9, 3)): S.draw(f'lamps{i}', 'lamps', (X - 1, 4.8, 5.3 + .05 * math.sin(t)), size=1.)


@shot(9.4, 12.0)
def back_again(S, t, u):
    r = ease((t - 9.6) / 1.9); S.camera((-1.2 + .9 * u, -9.4 + .9 * u, 2.4), (.2, 30, 6.4), 32, .4); S.light(mix(DARK, MOONLIT, r), ((0, 4, 5), '#ffcf80', .45 * r, 9)); S.night(t * 1.0 + 26 * r, moon=1, moon_at=(1.5, lerp(-9, 15, r)), moon_size=2.8, glitter=r); S.sea(t, front=()); S.rays('ray', (1.4, 45, lerp(-6, 12.6, r)), 24, .16 * r, 11, t); b = beat(t); S.draw('beach', 'beach', (0, -.6, .05), size=.7, repeat=2)
    for i, (L, x, y, q, a) in enumerate(((MAN, -3.5, -1.2, .86, -4), (WOMAN, -1.75, -1.5, .8, 5), (GRAN, 2.35, -1.3, .74, -5), (GIRL, 3.8, -1.7, .7, 4))): up = ramp(b, 10.2 + .22 * i, 10.8 + .22 * i); S.draw(f'v{i}', (person(L, back=True, tilt=a * up + math.sin(b + i), right=((60, -40), (lerp(52, 88, up * (i % 2 == 0)), lerp(-6, -118, up * (i % 2 == 0))), 'open' if i % 2 == 0 and up > .4 else 'flat'), left=((-60, -40), (-52, -6), 'flat')), PERSON_BOX, 1.7), (x, y, 1.15 + .03 * abs(math.sin(5 * b + i)) * up), size=q)
    S.draw('boy', (person(BOY, back=True, tilt=round(7 * ramp(b, 10.9, 11.3)), left=((-54, -40), (-52, -4), 'flat'), right=((54, -40), (52, -4), 'flat')), PERSON_BOX, 2.4), (.3, -2.3, 1.05), size=.74); S.motes('motes', t, 50, ((-7, 7), (-4, 12), (.3, 7)), .04)


@shot(12.0, 15.5)
def asking(S, t, u):
    """everybody looks at the moon. Only the boy looks at us: he would ask"""
    b = beat(t); h = ramp(b, 13.7, 14.1) * (1 - ramp(b, 15.0, 15.4)); S.camera((-.1 + .5 * u, -6.5 + .95 * u, 2.25), (.35, 30, 5.2), 34, -.8 + 1.2 * u); S.light(MOONLIT, ((0, 4, 5), '#ffcf80', .45, 9)); S.night(t + 26, moon=1, moon_at=(9.5, 15.5), moon_size=2.8); S.sea(t, front=()); S.draw('beach', 'beach', (0, -.6, .05), size=.7, repeat=2)
    for i, (L, x, y, q, a) in enumerate(((MAN, -2.15, -1.0, .86, -4), (WOMAN, 2.35, -1.1, .80, 5), (GRAN, 3.95, -.8, .74, -4), (GIRL, -3.7, -.8, .70, 3))): S.draw(f'v{i}', (person(L, back=True, tilt=a + math.sin(.8 * b + i), right=((60, -40), (52, -6), 'flat'), left=((-60, -40), (-52, -6), 'flat')), PERSON_BOX, 2.2), (x, y, 1.15), size=q)
    d = math.sin(2.1 * (b - 12.05)); S.draw('boy', (person(BOY, up=.8, brow=.7, gaze=(round(.8 * d, 1), -.2), turn=round(.6 * d, 1), tilt=round(3 * d + 5 * h - 6 * ramp(b, 15.0, 15.4)), blink=1 if 12.9 < b < 13.02 or 14.55 < b < 14.67 else 0, left=((-58, -40), (-50, -4), 'flat'), right=((lerp(58, 88, h), lerp(-40, -62, h)), (lerp(50, 104, h), lerp(-4, -122, h)), 'open' if h > .3 else 'flat')), PERSON_BOX, 3.2), (.15, -2.5, 1.12), size=.80); S.motes('motes', t, 50, ((-7, 7), (-4, 12), (.3, 7)), .04)


ROW = ((MAN, -5.3, .0, .92), (GIRL, -3.0, .5, .74), (WOMAN, -.7, .0, .86), (BOY, 1.75, .45, .78), (GRAN, 4.1, .0, .80), (MAN | dict(cloth='#3c6fb0', shade='#274a80', beard=0, wide=1.05), 6.5, .3, .9))
@shot(15.5, 17.6)
def pots(S, t, u):
    x = lerp(-2.6, 1.6, u); S.camera((x, -6.4, 2.15), (x + .35, 6, 1.95), 33, .8 * math.sin(6.5 * t) * .25); S.light((.52, .50, .74), ((x - 3, -.6, 3.6), FISH, .95, 5), ((x + 4, -.4, 3.6), FISH, .8, 4.5)); beach_front(S, t); b = beat(t)
    for i, (L, X, y, q) in enumerate(ROW):
        p = (b * 2.5 + .5 * (i % 2) + .07 * i) % 1.; a = 1 - ease(p / .55) if p < .55 else ease((p - .55) / .45) ** 2; hit = max(0, 1 - p * 3.2); S.draw(f'v{i}', (person(L, **bang(round(a, 1), round(hit, 1)), mouth=round(.3 + .6 * hit, 1), brow=-.3, up=.2, smile=.2, gaze=(0, -.5), tilt=round(5 * math.sin(math.pi * p) * (-1) ** i), turn=.2 * (-1) ** i), PERSON_BOX, 2.5), (X, y, 1.28 + .07 * math.sin(math.pi * p)), size=q)
    S.motes('motes', t, 40, ((-9, 9), (-3, 8), (.6, 6)), .04, drift=(.05, 0, .5))
@shot(17.6, 19.6)
def waiting(S, t, u):
    S.camera((-1.1 + .5 * u, -5.0 + .5 * u, 2.2), (.9, 6, 2.35), 34, -.5); S.light((.44, .44, .70), ((-2, -.5, 3.8), FISH, .8, 4.5), ((4, -.4, 3.8), FISH, .7, 4)); beach_front(S, t); b = beat(t)
    for i, (L, X, y, q) in enumerate(ROW): d = ease((b - 17.55 - .05 * i) / .42); bl = 1 if (b * 1.0 + i * .37) % 2.1 < .12 else 0; S.draw(f'v{i}', (person(L, left=((-92, lerp(-48, -40, d)), (-76, lerp(-18, -4, d)), 'grip'), pan=-3 + 9 * d, right=((lerp(98, 82, d), lerp(-58, -36, d)), (lerp(112, 88, d), lerp(-108, 6, d)), 'grip'), tool=lerp(14, 168, d), brow=.7, up=.6 * d, gaze=(.35 * math.sin(.8 * b + i), -.9), blink=bl, tilt=round(3 * math.sin(.9 * b + i * 2), 1)), PERSON_BOX, 2.8), (X, y, 1.28), size=q)
    S.motes('motes', t, 40, ((-9, 9), (-3, 8), (.6, 6)), .035)


YOUTH = BOY | dict(style='short', kid=0, wide=.95); GROWN = BOY | dict(style='short', kid=0, wide=1.1, beard=1)
@shot(19.6, 22.3)
def old(S, t, u):
    """three moons fly past. Every time one is behind his head, he is years older"""
    S.camera((-.25 + .4 * u, -4.35 + .5 * u, 2.62), (0, 0, 2.42), 40, .4); S.light(mix((.62, .58, .82), (.72, .68, .90), u), ((-2.2, -1.5, 3.2), FISH, .75, 3.4)); beach_front(S, t); b = beat(t, 30); s = beat(t); AGE = (20.27, 20.57, 20.87); i = sum(b >= a - 1e-4 for a in AGE); n = b - AGE[i - 1] if i else 9
    for k, a in enumerate(AGE):                                                # each moon needs a third of a second from left to right
        v = (t - a) / .16
        if abs(v) < 1: S.draw(f'moon{k}', 'moon', (24 * v + .6, 62, 3.5 + 6.5 * (1 - v * v)), size=1.9); S.glow(f'moonglow{k}', (24 * v + .6, 63, 3.5 + 6.5 * (1 - v * v)), 18, .6)
    p = .07 * math.exp(-14 * n) * math.cos(26 * n); st = (1 - p, 1 + p); K = dict(gaze=(.2 * ramp(s, 21.7, 22.0), -.75), up=.4)
    if i < 3: L = (BOY, YOUTH, GROWN)[i]; S.draw(f'young{i}', (person(L, tilt=round(2 * math.sin(s), 1), blink=1 if 19.95 < s < 20.07 else 0, left=((-56, -36), (-52, 0), 'flat'), right=((56, -36), (52, 0), 'flat'), **K), PERSON_BOX, 4.), (0, 0, (1.34, 1.24, 1.22)[i]), size=(.88, .90, .93)[i], stretch=st)
    else: S.draw('aged', (fisher(boat=False, light=0, mouth=round(S.talk('Fisher', s), 1), blink=1 if 21.75 < s < 21.87 else 0, tilt=round(1.5 * math.sin(s) - 5 * ramp(s, 21.8, 22.1), 1), left=((-62, -40), (-62, 0), 'flat'), right=((66, -40), (66, 0), 'flat'), **K), (-140, -262, 290, 330), 4.), (0, 0, 1.0), size=.92, stretch=st)
    S.motes('motes', t, 40, ((-4, 4), (-2, 5), (1, 5)), .03)


def rest(u):
    """the oar comes out of the water and lies down on the rim. u 0: last stroke, 1: at rest"""
    a, b = rowing_pose(1, 0)['oar']; return (lerp(a[0], 66, u), lerp(a[1], -3, u)), (lerp(b[0], -146, u), lerp(b[1], -15, u) - 30 * math.sin(math.pi * u))
@shot(22.3, 30.6)
def out_to_ask(S, t, u):
    """one long shot: he rows out, something swims along behind him, he stops, takes his lantern, and she comes up right there and eats the moon"""
    b = beat(t); snap = 29.25; n = t - snap; k = 0 if n < 0 else ramp(n, .02, .32); gulp = ease((n + .10) / .13); sh = .16 * math.exp(-7 * max(n, 0)) * math.sin(50 * n) * (n > 0); w = ramp(t, 26.8, 28.5); g = ramp(t, 28.0, 29.05); f = 1 - (1 - clamp((t - 22.3) / 4.1)) ** 1.7; x = -7.9 + 5.4 * f; q = ease((t - 24.6) / 2.6); v = (t - 26.2) / 4.4
    c = tuple(lerp(A, B_, q) for A, B_ in zip((x + 1.1, -10.2 - .4 * u, 2.05), (-1.5 + .7 * v, -9.9 + .5 * v, 1.65 + sh))); look = tuple(lerp(A, B_, q) for A, B_ in zip((x + .5, 10, 3.7), (-.5, 10, 3.0 + 1.5 * w + sh))); S.camera(c, look, lerp(32, 29, q), lerp(.5, -.3 + .8 * v, q))
    far = (7.4, 62, 21.8); m = closer(c, far, 8.5); S.night(t, moon=0, moon_at=(6, 0), moon_size=2.2, glitter=1 - k); S.sea(t); S.draw('far', 'far', (-9, 28, .7), size=.8, repeat=5); S.glow('moonshine', (far[0], 63, far[2]), 21, .75 * (1 - ramp(n, -.04, .10)))
    s = 1.55 * b * math.tau / 1.9; ro = 1 - ramp(b, 25.5, 26.0); co, si = lerp(1, math.cos(s), ro), math.sin(s) * ro; a = ramp(b, 26.0, 26.4); la = ramp(b, 26.45, 26.85); up = ramp(b, 26.9, 27.35); hi = ramp(b, 29.4, 29.9)      # last stroke, oar down, hand to the lantern, lantern up, higher
    P = dict(gaze=(.8, lerp(-.1, -.8, ramp(b, 27.9, 28.3))), turn=.75, mouth=round(S.talk('Fisher', b), 1), up=round(.5 * ramp(b, 24.9, 25.2) + .5 * ramp(b, 27.8, 28.1), 1), brow=round(.5 * ramp(b, 28, 28.3) - 1.1 * ramp(b, 29.6, 30), 1), tilt=round(-5 * ramp(b, 27.8, 28.3)), blink=1 if 24.6 < b < 24.7 or 27.2 < b < 27.3 or 29.5 < b < 29.62 else 0)
    if b < 26.4:
        O = rowing_pose(co, si); T, B_ = O['oar'] if a <= 0 else rest(a); at = lambda k_: (lerp(T[0], B_[0], k_), lerp(T[1], B_[1], k_)); L = boat(S, t, x, 0, .22, 1., dots=2.6, light=0, lamp=(118, -78), lean=round(5 * co * ro, 1), oar=(T, B_), right=(O['right'][0], at(.07)), left=(O['left'][0], at(.27)), **P)
    else:
        s0, s1 = (52, -4), (114, -82); h = (lerp(s0[0], s1[0], la), lerp(s0[1], s1[1], la) - 20 * math.sin(math.pi * la)); h = (lerp(h[0], 112, up), lerp(h[1], -98 - 34 * hi, up)); L = boat(S, t, x, 0, .22, 1., dots=2.6, laid=rest(1), light=1 if la >= 1 else 0, lamp=None if la >= 1 else (118, -78), right=((lerp(84, 82, up), lerp(-46, -66 - 14 * hi, max(up, .4 * la))), h, 'grip' if la >= 1 else 'open' if la > .2 else 'fist'), left=((-64, -42), (-72, -8), 'fist'), **P)
    S.light(mix(MOONLIT, DARK, k), lamp(L, .5 + 1.2 * k, 2.6 + k)); z = ramp(t, 23.2, 24.0); X = lerp(15.5, 8.9, 1 - (1 - clamp((t - 23.2) / 3.2)) ** 1.6); hump(S, t, X, 4.2, 2.0 * z - .4, 8.9, 1.75, 'h1', .35 * X)
    if t > 26.4: R = mouthful(S, t, m[:2], 8.5, .74, (7.5 * (1 - g), lerp(-13.5, 0, w)), (3.6, -3.4), lerp(.2, 1, ramp(t, 27.3, 28.5)), 0 if g < 1 else 1, gulp, roll=lerp(2, 21, w), glow=.9 * math.exp(-9 * abs(n)) * (n > -.12), dots=1.5, brow=-1, gaze=(-.6, -.1 + .5 * k), lid=.05, phase=.1 * t)
    else: R = in_mouth(.74, 21, 62)[1]; S.draw('snake_food', 'moon', (m[0], 8.5, m[1]), size=R / 3)
    if z > 0: S.draw('foam1', art('splash', seed=1), (X - 2.3, 8.2, -.15 + .08 * math.sin(5 * t)), size=.45 * z + .01)
    for i, d in enumerate((3.7, .6)): S.draw(f'splash{i}', art('splash', seed=i), (m[0] + 3.9 + 7.5 * (1 - g) + d - 1.2, 7.6, -.1 + .1 * math.sin(3 * t + i)), size=1.05 * ramp(t, 26.7, 27.3) * (1 - .45 * i) + .01)
    S.draw('wake', art('splash', seed=3), (x - 1.75, -.35, -.05), size=(.30 + .08 * si) * ro + .01); S.motes('motes', t, 60, ((-12, 8), (-5, 14), (.2, 8)), .045, strength=1 - .4 * k)


@shot(30.6, 33.0)
def enough(S, t, u):
    b = beat(t); S.camera((-.9 + .25 * u, -4.4 + .35 * u, 1.75), (.12, 0, 2.05), 36, -.8); S.night(t, moon=0, glitter=0); S.sea(t); m = S.talk('Fisher', b); L = boat(S, t, 0, 0, .22, 1., dots=4.6, frame=(-190, -300, 380, 330), rise=26, mouth=round(m, 1), brow=-.9, gaze=(.8, -.75), turn=.8, tilt=-5 + 2 * m, right=((88, -92), (104, -138), 'fist'), left=((-66, -44), (-66, -4), 'fist'), blink=1 if 32.6 < b < 32.7 else 0, glow=1.2); S.light(DARK, lamp(L, 1.7, 1.9)); S.motes('motes', t, 40, ((-4, 4), (-2, 8), (.2, 5)), .03, strength=.8)


@shot(33.0, 36.0)
def hungry(S, t, u):
    b = beat(t); w = ease((t - 32.8) / 1.3); m = S.talk('Serpent', b); S.camera((-1.9 + .3 * u, -6.6 + .4 * u, 1.75), (.9, 6, 3.0 - .4 * w), 30, 1. - .8 * u); S.night(t, moon=0, glitter=0); S.sea(t, extra=(2.3,)); L = boat(S, t, -2.75, -.2, .22, .8, dots=2.6, back=True, rise=24, right=((88, -98), (108, -146), 'fist'), left=((-66, -44), (-62, -4), 'fist'), lean=-3 - 5 * m, tilt=-4); S.light(DARK, lamp(L, 1.9, 3.4), ((1.4, 1.4, 3), '#ff9a50', .5, 3)); S.glow('hand', L, 3.4, .6)
    snake(S, t, (4.0 - .5 * w, 4.7 - .95 * w), (6.4, -3), y=3.2, size=.50, roll=-9 - 4 * w + 2 * m, jaw=int(3 + 25 * m), brow=-.75 + .5 * u, gaze=(-.75, .7), soft=.12 + .15 * u, lid=.12, ear=.15 + .3 * u, dots=1.7, phase=.05 * t); hump(S, t, 7.6, 3, 1.5, 4.4, 1.2, 'h1', .05 * t); S.draw('splash0', art('splash', seed=1), (5.9, 2.6, -.1 + .05 * math.sin(2 * t)), size=.7); S.motes('motes', t, 40, ((-6, 6), (-3, 10), (.2, 6)), .035, strength=.8)


@shot(36.0, 40.0)
def all_my_life(S, t, u):
    b = beat(t); m = S.talk('Fisher', b); g = ramp(b, 36.5, 36.9) * (1 - ramp(b, 39.4, 39.8)); S.camera((.35 - .3 * u, -4.9 + .75 * u, 1.9), (.18, 0, 2.02), 36, .8 - u); S.night(t, moon=0, glitter=0); S.sea(t)
    L = boat(S, t, 0, 0, .22, 1., dots=4.4, frame=(-200, -300, 400, 330), rise=26, mouth=round(m, 1), brow=round(-1 + .5 * ramp(b, 38.4, 39.6), 1), up=round(.7 * m, 1), gaze=(.75, -.6), turn=.7, tilt=round(-4 + 4 * math.sin(3.1 * b) * g), lean=round(2 * math.sin(2.3 * b) * g, 1), right=((86, -84), (112, -112), 'fist'), left=((lerp(-66, -92, g), lerp(-44, -84, g)), (lerp(-66, -124, g), lerp(-4, -138 - 12 * m, g)), 'open' if g > .3 else 'fist'), blink=1 if 38.2 < b < 38.3 or 39.6 < b < 39.7 else 0, glow=1.2); S.light(DARK, lamp(L, 1.7, 2.0)); S.motes('motes', t, 40, ((-4, 4), (-2, 8), (.2, 5)), .03, strength=.8)


@shot(40.0, 46.4)
def cant_feel(S, t, u):
    b = beat(t); m = S.talk('Serpent', b); q = ramp(t, 41.9, 45.6); a = ramp(b, 40.1, 41.2); S.camera((-.3 + .9 * q, -5.6 + 1.9 * q, 2.0 + .75 * q), (.05 + .95 * q, 0, 2.85 + .1 * q), 33 + 5 * q, -.8 + 1.4 * u); S.night(t, moon=0, glitter=0); S.sea(t); S.light(DARK, ((-2.4, -1.4, 1.3), FISH, 1.75, 3.0), ((1.5, -1.5, 3.4), '#8fa8ff', .22, 3)); S.glow('hand', (-3.2, -1.5, .9), 5, .5)
    away = ramp(b, 41.2, 41.8) * (1 - ramp(b, 44.6, 45.2)); snake(S, t, (2.35, 2.75 - .45 * a), (4.6, -3), y=0, size=.42, roll=-3 - 5 * a + 1.5 * m, jaw=int(2 + 21 * m), brow=round(-.2 + 1.2 * a, 1), soft=round(.2 + .75 * q, 2), gaze=(round(-.6 + .5 * away, 1), round(.6 + .2 * away, 1)), lid=round(.10 + .22 * a + (.9 if 42.15 < b < 42.28 or 45.75 < b < 45.88 else 0), 2), ear=round(.3 + .7 * a, 2), smile=-.7 * a, dots=2.7, phase=.02 * t); S.motes('motes', t, 40, ((-5, 5), (-2, 8), (.2, 5)), .03, strength=.8)


@shot(46.4, 52.6)
def around(S, t, u):
    """he rows around her and the camera goes with him: the whole night turns, a bank of mist drifts by, and when it is gone we stand beside her. From the side she is only a line, and behind her hangs the moon"""
    b = beat(t); e = ease((t - 46.9) / 2.5); hin = 48.55; a = 34 * ease((t - 46.9) / 2.1) if t < hin else 88.5 + 1.2 * math.sin(.8 * t) * ramp(t, 50, 50.6); sw = -1.25 * (1 - e); w = ramp(t, 46.5, 50.6); x = lerp(-4.0, 3.3, w); g = ease((t - 48.0) / 1.8); S.camera((lerp(-2.0, 1.1, w), -9.6 + .7 * u, 1.9), (lerp(-.6, .9, w), 10, 4.0 + .3 * g), 30, -.8 + 1.4 * u)
    S.night(t, moon=1, moon_at=(1.6, 17.0), moon_size=2.75, glitter=g, swing=sw); S.sea(t, extra=(4.2,), swing=sw); S.rays('ray', (.75 + sw * 25, 30, 9.6), 26, .34 * g, 13, t); c, s_ = math.cos(b * 5.2), math.sin(b * 5.2); ro = 1 - ramp(b, 50.2, 50.7)
    L = boat(S, t, x, -1.3, .16, .82, dots=2.8, light=0, lamp=(118, -78), lean=round(5 * c * ro, 1), gaze=(-.9, -.6) if b > 50.6 else (.6, -.2), turn=round(lerp(-.8, .7, ro), 1), tilt=round(5 * (1 - ro)), up=round(.9 * (1 - ro), 1), brow=round(.6 * (1 - ro), 1), mouth=round(max(S.talk('Fisher', b), .25 * (1 - ro)), 1), **rowing_pose(lerp(1, c, ro), s_ * ro))
    S.light(mix(DARK, GOLD, g), lamp(L, 1.7 - 1.3 * g, 2.6), ((.8, 6, 6), '#ffcf80', .5 * g, 10)); snake(S, t, (2.3, 4.6), (3.0, -5.5), y=5, size=.5, roll=-4, turn=a, pivot=1.0, jaw=2, brow=.8, soft=.8, ear=.9, smile=-.5, gaze=(-.3, .6), lid=.25, dots=1.3, phase=.02 * t, shade=lerp(1, .55, g), bend=.6)
    if a > 78: S.bar('edge', (1.0, 4.95, 3.2), (1.0, 4.95, 6.35), .035)
    cx = lerp(-1.7, 1.05, w); d = (t - hin) / .5                                   # the mist, close to the camera. At hin it fills the picture
    if abs(d) < 1.3:
        for i, (dx, z, q, c) in enumerate(((1.5, .55, 1.5, '#2c2a66'), (-1.5, 1.3, 1.45, '#3a3176'), (.6, 2.2, 1.5, '#33306e'), (-.9, 3.3, 1.4, '#2a2862'))): S.draw(f'mist{i}', (*art('cloud2', color=c, light='#8a6698')[:2], 2.4), (cx + dx - 10.5 * d * (1 + .10 * i), -4.6 + .15 * i, z), size=q, stretch=(1., 1.7), anchor=(410, -40))
    S.motes('motes', t, 90, ((-7, 7), (-4, 14), (.2, 9)), .05, strength=.7 + .4 * g)


@shot(52.6, 55.0)
def poor_thing(S, t, u):
    b = beat(t); m = S.talk('Fisher', b); S.camera((.35 - .25 * u, -3.55 + .35 * u, 1.62), (.08, 0, 1.74), 38, .6 - .8 * u); S.night(t, moon=1, moon_at=(-15, 13), moon_size=2.6); S.sea(t); L = boat(S, t, 0, 0, .2, 1., dots=5.4, frame=(-150, -256, 300, 250), light=0, mouth=round(m, 1), brow=1, up=.5, gaze=(-.8, -.6), turn=-.6, tilt=round(6 + 2 * math.sin(2 * b)), left=((-64, -44), (-24, -72), 'flat'), right=((66, -40), (62, 0), 'flat'), blink=1 if 54.75 < b < 54.86 else 0); S.light(GOLD, ((-1.8, -1.2, 2.3), '#ffd080', .35, 2.2)); S.motes('motes', t, 40, ((-4, 4), (-2, 8), (.2, 5)), .03)


def from_behind(S, t, glow=1., extra=()):
    """we are on the other side now: only bare paper, lit by the moon"""
    S.night(t, moon=0, glitter=0, at=3); S.sea(t, extra=extra); S.light((1.0, .90, .80), ((-1, -5, 4), '#ffd9a0', .28 * glow, 8))
@shot(55.0, 59.0)
def no_inside(S, t, u):
    b = beat(t); m = S.talk('Fisher', b); r = ramp(b, 55.7, 56.4); S.camera((-.7 + .8 * u, -8.4 - 1.0 * u, 2.0 + .3 * u), (.5, 8, 3.7), 30, .5 - u); from_behind(S, t, extra=(.75,)); snake(S, t, (-.6, 4.5), (.6, -5), y=1.4, size=.5, roll=-6, turn=180, pivot=.4, jaw=2, soft=.8, dots=1., still=False, bend=.6, shade=.7)
    L = boat(S, t, -1.9, -.3, .18, .80, dots=2.9, back=True, light=0, lamp=(-112, -72), rise=26, tilt=3 + 3 * math.sin(1.4 * b), lean=6 * r, right=((lerp(66, 98, r), lerp(-40, -92, r)), (lerp(62, 142, r), lerp(0, -118 + 5 * math.sin(2.2 * b), r)), 'open' if r > .4 else 'flat'), left=((-64, -44), (-60, -2), 'fist')); S.motes('motes', t, 50, ((-6, 6), (-3, 10), (.2, 7)), .04)
@shot(59.0, 62.6)
def is_that_bad(S, t, u):
    """she bends around to look at her own back"""
    b = beat(t); m = S.talk('Serpent', b); w = 1 - (1 - ease((t - 58.9) / 1.0)) ** 1.4; S.camera((.2 + .4 * u, -6.6 + .8 * u, 2.6), (.75, 6, 3.0), 32, -.8 + u); from_behind(S, t)
    P = [(3.35 + .12 * math.sin(.5 * i), 7.5 - .55 * i) for i in range(21)]; S.strip('back', (skin(), (-10, 0, 1460, 560), 1., 1440), [(x, 1.9, z) for x, z in P], (-1, 0, 0), 1.7, tile=5.8, shade=.72)
    hx, hz = lerp(-3.6, -1.75, w), lerp(5.6, 2.45, w) + .05 * wobble(t); A_ = ((hx - 1.6, 8.4), (hx - 3.2, hz + 2.6), (hx - 1.7, hz + .3), (hx + .25, hz - .12)); Q = [tuple(sum(k * p[q] for k, p in zip(((1 - i / 30) ** 3, 3 * i / 30 * (1 - i / 30) ** 2, 3 * (i / 30) ** 2 * (1 - i / 30), (i / 30) ** 3), A_)) for q in (0, 1)) for i in range(31)]; W, D = flat(Q, 0, 1.5); S.strip('fold', (skin(), (-10, 0, 1460, 560), 1., 1440), W, D, 1.2, tile=4.1)
    look = ramp(b, 61.75, 62.05); face(S, t, 'head', (hx, 1.35, hz), .42, lerp(20, 2, w) + 1.5 * math.sin(1.1 * t), flip=True, dots=2.1, jaw=int(1 + 15 * m), brow=1, soft=1, ear=round(.8 + .1 * math.sin(2 * b), 2), smile=-.6, gaze=(round(lerp(-.85, .45, look), 1), round(lerp(.1, .7, look), 1)), lid=round(.10 + (.88 if 60.0 < b < 60.12 or 61.62 < b < 61.75 else 0), 2)); S.motes('motes', t, 50, ((-6, 6), (-3, 10), (.2, 7)), .035)


@shot(62.6, 66.8)
def we_can_fix_that(S, t, u):
    b = beat(t); m = S.talk('Fisher', b); r = ramp(b, 65.0, 65.7); S.camera((-.35 + .35 * u, -5.3 + .6 * u, 1.8), (.55, 2, 2.15), 32, .5); S.night(t, moon=1, moon_at=(-13, 14), moon_size=2.4); S.sea(t); S.light((1.0, .93, .92), ((-1.2, -1.6, 1.5), FISH, .4, 2.6))
    L = boat(S, t, -1.45, -.2, .2, .92, dots=3.8, frame=(-200, -270, 420, 350), light=0, lamp=(-112, -72), smile=round(.5 + .5 * ramp(b, 64.6, 65.2), 1), happy=1 if b > 66.1 or 63.2 < b < 63.5 else 0, mouth=round(m, 1), brow=.5, up=.4, gaze=(.85, -.45), turn=.7, tilt=round(-5 + 2 * math.sin(2 * b)), right=((lerp(66, 92, r), lerp(-40, -78, r)), (lerp(62, 140, r), lerp(0, -108, r)), 'open' if r > .3 else 'flat'), left=((-64, -44), (-66, -4), 'fist'))
    snake(S, t, (3.75 - .45 * r, 2.35 - .15 * r), (5.2, -3), y=.6, size=.40, roll=-8 - 3 * r, jaw=2, brow=1, soft=1, ear=round(.8 - .35 * r, 2), smile=round(-.5 + .8 * r, 2), gaze=(-.8, .3), lid=round(.08 + .3 * r * ramp(b, 65.8, 66.3) + (.9 if 64.3 < b < 64.42 else 0), 2), low=round(.35 * r, 2), dots=2.2, bend=.9); S.motes('motes', t, 50, ((-5, 5), (-2, 9), (.2, 5)), .035)


def hand_over_hand(v):
    """two hands that pull a band to the left in turns. v: meters pulled so far. Returns for each hand (way 0 to 1, lifted 0 to 1)"""
    R = []
    for o in (0, .5): p = (v / .8 + o) % 1.; R.append((p / .5, 0.) if p < .5 else (1 - ease((p - .5) / .5), math.sin(math.pi * (p - .5) / .5)))
    return R
WHOLE, WIDE_AT, RIM = 14., 10.5, .075                                            # how long the part of her is that he rolls up, the length after which she stays equally wide, the distance between two layers
def coil(v):
    """radius of the roll and of its hole after v meters. It opens up while it grows, later the lantern has to fit in"""
    R = .14 + .968 * clamp(v / WHOLE) ** .75; return R, math.sqrt(max(R * R - RIM * v / math.pi, .0004))
def wound(t):
    """meters on the roll at second t. One movement from the first grip to the last, it gets faster and then runs out softly, it never stops on the way"""
    K = [(66.9, .35, 1.35), (68.75, 5.87, 3.7), (70.2, 10.7, 2.85), (72.15, WHOLE, 0.)]
    if t <= K[0][0]: return K[0][1]
    for (a, p, m), (c, q, n) in zip(K, K[1:]):
        if t < c: h = c - a; u = (t - a) / h; return p * (1 + 2 * u) * (1 - u) ** 2 + h * m * u * (1 - u) ** 2 + q * u * u * (3 - 2 * u) - h * n * u * u * (1 - u)
    return WHOLE
@shot(66.8, 72.9)
def roll_up(S, t, u):
    """one long shot: he starts with the thin tip of her tail, hand over hand. The farther he gets, the wider she is, the roll grows, he has to stand up and move back, and the camera with him. At the end she winds herself around it, and he takes his lantern"""
    b = beat(t); v = wound(t); um = clamp((v - 10.2) / (WHOLE - 10.2)) ** 1.5; turn = 130 * um; R, r0 = coil(v); m = (R - .14) / .968; q = ease((t - 67.2) / 3.9); ab = ramp(b, 71.95, 72.45); weg = ramp(t, 71.6, 72.5); hand = 1.75 * (t - 66.8 if t < 70 else 3.2 + min(t - 70, 1.8) - min(t - 70, 1.8) ** 2 / 3.6)
    cam = tuple(lerp(A, B_, q) for A, B_ in zip((.62, -4.46, 2.75), (-.6, -7.5, 2.75))); S.camera(cam, tuple(lerp(A, B_, q) for A, B_ in zip((.72, .94, 1.24), (.35, 0, 1.98))), lerp(34, 31, q), lerp(.8, -.6, q)); S.night(t, moon=1, moon_at=(-15, lerp(10, 13.5, q)), moon_size=lerp(2.2, 2.4, q)); S.sea(t, extra=(-.15, 3.3))
    cx, front, low = lerp(.16, .1, m), .19, lerp(.16, -.29, m ** .7); cy = front + R; spiral_band(S, t, v, turn, cx, cy, 2.3, low + 1.15, 'roll', r0=r0, lay=RIM, long=min(v + 6.5, WHOLE + 1.8), whole=WIDE_AT, dip=lerp(1., 1.08, um), start=lerp(.5, .1, ramp(um, 0, .5)), loose=True)
    k = ease(um); hx, hy, hz = lerp(lerp(3.35, 3.9, q), 2.85, k), lerp(lerp(3.34, 2.9, q), -.2, k), lerp(lerp(1.75, 3.15, ease(m)), 2.45, k) + .03 * math.sin(1.6 * t); hs = lerp(lerp(.30, .36, q), .30, k); B = tuple(lerp(A, C_, j) for A, C_, j in zip((hx + .9, lerp(3.94, 3.5, q), -2.4), (cx + .5, 3.5, .45), (ramp(um, 0, .55), ramp(um, 0, .55), ramp(um, .40, 1.))))
    coil_neck(S, t, 'lan_neck', (hx, hy, hz), B, hs, .95, wet=1 - ramp(um, .6, 1.)); face(S, t, 'lan_head', (hx, hy, hz), hs, lerp(-14, -13, k), dots=2.6, jaw=2, brow=round(lerp(1, .9, k), 1), soft=1, ear=round(lerp(.5, .7, k), 1), smile=round(lerp(.2, -.4, k), 1), gaze=(-.75, .75), lid=1 if 67.9 < b < 68.02 or 69.6 < b < 69.72 or 72.3 < b < 72.42 else .08)
    x, z, size, rise = lerp(lerp(-.35, -2.08, m), -2.526, weg), lerp(.2, -.139, m), lerp(1., .974, m), 26 * m; g = lambda p: (lambda a: ((a[0] - x) / .01 / size, -(a[1] - z) / .01 / size + rise))(closer(cam, p, .94)); H = []
    for (way, up), D0, D1 in zip(hand_over_hand(hand), (lerp(.84, -.06, m), lerp(.16, -.72, m)), (lerp(.42, -.46, m), lerp(-.22, -1.12, m))):
        d = lerp(D0, D1, way); e = d / R if d < 0 else 0; H.append((cx + (R + .05) * math.sin(e) if d < 0 else cx + d, cy - (R + .05) * math.cos(e), low + 2.3 * body_width(v + max(d, 0), WIDE_AT) - .02 - .30 * max(d - .5, 0) ** 2 + .14 * up))
    seite = ease((m - .30) / .32)                                                # the more there is, the lower his hands: in the end he turns the roll from the side, and nothing covers his face
    for i, (way, up) in enumerate(hand_over_hand(hand)): e = lerp(-.85, -1.32, way); H[i] = tuple(lerp(p, k, seite) for p, k in zip(H[i], (cx + (R + .05) * math.sin(e), cy - (R + .05) * math.cos(e) - .03, (1.52, 1.02)[i] + .06 * up)))
    (rx, ry), (lx, ly) = g(H[0]), g(H[1]); er, el = (lerp(lerp(100, rx, .25), (40 + rx) / 2 + 12, m), lerp(-72, (ry - 82) / 2 + 24, m)), (lerp(-66, (lx - 34) / 2 - 6, m), lerp(-38, (ly - 82) / 2 + 34, m)); hebt = ramp(b, 72.52, 72.9)      # hands off the roll, straight to the lantern, then up with it
    zr, zl = (113, -44), (-68, -4);      # at zr the lantern in his hand hangs exactly where it stood in the boat, so nothing jumps
    hr = (lerp(rx, zr[0], ab), lerp(ry - 3, zr[1], ab)); hl = (lerp(lx, zl[0], ab), lerp(ly - 3, zl[1], ab)); hat = b >= 72.46
    if hat: hr = (lerp(113, 96, hebt), lerp(-44, -78, hebt))
    L = boat(S, t, x, .94, z, size, dots=4., still=True, light=1 if hat else 0, lamp=None if hat else (118, -64), rise=rise, turn=lerp(.5, .6, m), tilt=round(lerp(5 + 2 * math.sin(2 * b), -3, ab)), gaze=(round(lerp(.5, .7, m), 1), round(lerp(.75, -.1, m), 1)) if ab < .5 else (.6, .15), smile=.7, brow=.5, up=.2, happy=1 if 71.95 < b < 72.25 else 0, blink=1 if 68.6 < b < 68.72 or 70.0 < b < 70.12 else 0, right=((lerp(er[0], lerp(82, 80, hebt), ab), lerp(er[1], lerp(-50, -58, hebt), ab)), hr, 'fist' if hat else 'palm' if ab < .05 else 'open'), left=((lerp(el[0], -66, ab), lerp(el[1], -44, ab)), hl, 'palm' if ab < .05 else 'flat' if ab < .5 else 'fist'))
    if ab < .05:
        for i, p in enumerate(H):                                                  # the fingers lie in front of the skin, also where the roll bulges towards us, so nothing cuts them off
            skin = cy - math.sqrt(max(R * R - min(p[0] + .26 - cx, 0) ** 2, 0)) - .03; near = min(p[1], skin); at = closer(cam, p, near); S.draw(f'fingers{i}', (sheet(over(0, 0, round(lerp(4 - 8 * i, -84, seite)), -1 if i or seite > .5 else 1)), (-34, -34, 68, 68), 5.), (at[0], near, at[1]), size=.86 * (near - cam[1]) / (p[1] - cam[1]))
    S.light(mix((.95, .90, .98), (.80, .77, .95), q), ((L[0], L[1] - .9, L[2]), FISH, lerp(.6, 1.2, q), 2.4)); S.motes('motes', t, 40, ((-6, 6), (-3, 9), (.2, 6)), .04, drift=(.05, 0, .3))


@shot(72.9, 77.4)
def lamp_inside(S, t, u):
    """the most important thing he does: he gives her his light. It sinks in, one dark breath, then she glows"""
    b = beat(t); up = ramp(b, 73.9, 74.7); los = 74.95; n = t - los; sink = ease(n / .95); dunkel = ramp(t, 75.35, 75.85); lit = ease((t - 76.05) / .55); p = lit * (1 + .12 * math.sin(9 * t) * math.exp(-1.6 * max(t - 76.3, 0))); S.camera((-.6 + .5 * u, -7.5 + .7 * u, 2.75), (.35, 0, 1.98 + .1 * u), 31, -.6 + 1.2 * u); S.night(t, moon=1, moon_at=(-15, 13.5), moon_size=2.4, glitter=1 - .6 * dunkel); S.sea(t, extra=(-.15, 3.3))
    rx, ry = .1, 1.3; spiral_band(S, t, WHOLE, 130, rx, ry, r0=coil(WHOLE)[1], lay=RIM, long=WHOLE, whole=WIDE_AT); H = (rx + 2.75, ry - 1.5, 2.45 + .03 * math.sin(1.6 * t)); coil_neck(S, t, 'lan_neck', H, (rx + .5, ry + 2.2, .45), .30, .95); face(S, t, 'lan_head', H, .30, -13 - 3 * ramp(t, 75, 75.6) + 5 * lit, dots=2.0, jaw=int(2 + 5 * ramp(b, 76.1, 76.4)), brow=round(.9 - .2 * lit, 1), soft=1, ear=round(.7 - .4 * lit, 1), smile=round(-.4 + .9 * lit, 1), gaze=(-.7, round(.75 - .3 * lit, 1)), lid=1 if 75.62 < b < 75.74 else .08)
    hx, hy = lerp(96, 140, up), lerp(-78, -186, up); L = boat(S, t, -2.526 + .135 * up, .94, -.139, .974, dots=3.4, light=1 if n < 0 else 0, rise=26, turn=.6, gaze=(.6, .15) if b < 74.5 else (.85, .1 + .4 * sink), smile=.6, brow=.6, up=.3, happy=1 if b > 76.6 else 0, blink=1 if 74.3 < b < 74.42 else 0, tilt=round(-3 + 4 * up), lean=round(7 * up * (1 - ramp(b, 75.7, 76.3)), 1), right=((lerp(80, 106, up), lerp(-58, -112, up)), (hx, hy), 'fist' if n < 0 else 'open'), left=((-66, -44), (-68, -4), 'fist'))
    da = 0 <= n < 1.15; x, z = lerp(-.95, -.03, ease(n / .55)), 1.94 + 1.05 * math.sin(math.pi / 2 * min(max(n / .42, 0), 1)) - 1.95 * ease((n - .45) / .65); y, q = -.45, .86      # first in front of the roll, above the rim it goes inside
    if n > .42: c = (-.6 + .5 * u, -7.5 + .7 * u, 2.75); k = (ry - c[1]) / (y - c[1]); x, y, z, q = c[0] + (x - c[0]) * k, ry, c[2] + (z - c[2]) * k, q * k
    if da: S.draw('lantern', (sheet(lantern(0, 0, 1)), (-60, -40, 120, 140), 3.2), (x, y, z), size=q, roll=8 * math.sin(6 * n) * math.exp(-2 * n)); S.glow('lantern_glow', (x, y - .05, z - .45), 3.0, .55 * (1 - .8 * dunkel))
    q = (x, y - .5, z - .4) if da else (L[0], L[1] - .7, L[2]) if L else (rx, ry - .3, 1.0); S.light(mix(mix((.80, .77, .95), (.34, .36, .58), dunkel), (.56, .53, .78), lit), (q, FISH, 1.2 * (1 - dunkel) * (not lit), 2.4), ((rx, ry - .2, 1.1), '#ffb648', 1.8 * p + .001, 1.6), ((rx, -1.0, 1.0), FISH, .75 * p, 3.4))
    if lit > 0: S.glow('g1', (rx, ry + 2.3, 1.2), 9.8 * p, .85 * p); S.glow('g2', (rx, ry - 1.4, 1.1), 3.4, .34 * p, color='#ffe9a0'); S.rays('ray', (rx, ry + 2.3, 2.0), 7.6, .38 * p, 11, t)
    S.motes('motes', t, 40 + int(60 * lit), ((-6, 6), (-3, 9), (.2, 6)), .04, drift=(.05, 0, .3))


@shot(77.4, 81.4)
def warm(S, t, u):
    b = beat(t); m = S.talk('Serpent', b); q = ramp(b, 79.6, 80.6); S.camera((-.75 + .4 * u, -5.7 + .7 * u, 2.5), (.05, 0, 2.62), 36, -.6 + u); S.night(t, moon=1, moon_at=(-16, 13), moon_size=2.4); S.sea(t, extra=(-.35,)); f = 1 + .06 * math.sin(7 * t) * math.sin(2.3 * t); S.light((.60, .55, .78), ((.5, .2, 1.1), '#ffb648', 1.7 * f, 1.5), ((.2, -2.0, 1.4), FISH, .7 * f, 2.4))
    lantern_snake(S, t, .55, 1.4, .8 * f, 1.12, dict(jaw=int(2 + 16 * m), brow=round(.9 - .3 * q, 1), soft=1, ear=round(.5 - .2 * q, 2), smile=round(-.1 + 1.0 * ramp(b, 78.6, 79.6), 2), gaze=(-.2, round(.7 - .5 * q, 1)), lid=round(.12 + .2 * ramp(b, 78.8, 79.8) + .7 * q, 2), low=round(.35 * ramp(b, 78.8, 79.6) + .4 * q, 2)), 3.6, -7 + 3 * m); S.motes('motes', t, 70, ((-4, 4), (-2, 6), (.2, 4.5)), .03, drift=(.05, 0, .35))


@shot(81.4, 85.2)
def never_again(S, t, u):
    b = beat(t); S.camera((1.2 - 1.0 * u, -8.6 - 1.7 * u, 2.1 + .5 * u), (.3, 14, 3.3 + .8 * u), 30, .5 - u); S.night(t, moon=1, moon_at=(3.0, 17.0), moon_size=2.9); S.sea(t, extra=(-.55, -2.75)); f = 1 + .05 * math.sin(6 * t); S.light((.74, .70, .92), ((1.3, .4, 1.2), '#ffb648', 2.0 * f, 1.5), ((1.0, -2.3, .8), FISH, .5, 2.6)); S.rays('ray', (1.5, 45, 13), 24, .16, 11, t)
    lantern_snake(S, t, 1.5, 1.2, .75 * f, .92, dict(jaw=1, brow=.5, soft=1, ear=.35, smile=1, lid=1 if b < 82.1 or b > 84.4 else .1, low=.7 if b < 82.1 or b > 84.4 else .15, gaze=(-.25, -.95) if b < 83.5 else (-.9, .3)), 1.8, -5 + 4 * ramp(b, 82.1, 82.5) * (1 - ramp(b, 83.4, 83.8))); boat(S, t, -1.95, -2.3, .30, .92, dots=3.4, light=0, mouth=round(S.talk('Fisher', b), 1), brow=.6, up=.3, gaze=(.6, -.6), turn=.6, smile=1, happy=1 if b > 84 else 0, tilt=-4, right=((74, -36), (34, -26), 'flat'), left=((-64, -44), (-72, -8), 'fist')); S.draw('glint', art('glitter', seed=1 + int(t * 6) % 4), (1.4, -.85, -.12), size=.42, add=1, alpha=.8); S.motes('motes', t, 80, ((-8, 8), (-4, 14), (.2, 9)), .045)


def lights_at_sea(S, t, x, y, k): S.glow('tiny1', (x, y, 1.15), 5.5 * k, .8 + .1 * math.sin(3 * t)); S.glow('tiny2', (x, y - .1, 1.15), 1.7 * k, 1., color='#fff2c0')
@shot(85.2, 92.95)
def small_light(S, t, u):
    b = beat(t); q = ease(u); S.camera((-.9 + 1.7 * q, -8.6 + 3.0 * q, 2.2), (.2 + 2.4 * q, 30, 4.6 - 1.7 * q), 31 + 7 * q, .4); S.night(t, moon=1, moon_at=(-13, 16.5), moon_size=2.2); S.sea(t, front=()); S.light((.84, .82, 1.0), ((-4, -3, 3), FISH, .3, 3)); lights_at_sea(S, t, 4.2, 24, 1.); S.draw('glint', art('glitter', seed=1 + int(t * 6) % 4), (4.1, 12.6, .1), size=.55, add=1, alpha=.7)
    S.draw('jetty', 'jetty', (-.6, -2.9, .72), size=.55); p = ramp(b, 88.6, 89.2) * (1 - ramp(b, 90.8, 91.4)); S.draw('girl', (person(GIRL, back=True, legs=False, tilt=4 + 1.5 * math.sin(b), left=((-54, -40), (-64, 4), 'flat'), right=((lerp(54, 84, p), lerp(-40, -76, p)), (lerp(64, 128, p), lerp(4, -100, p)), 'open' if p > .4 else 'flat')), PERSON_BOX, 2.4), (-.7, -3.0, .92), size=.55); S.draw('palm0', 'palm', (-4.6, -1.6, -.6), size=.72, roll=2 + 1.5 * math.sin(.7 * t)); S.draw('lamps', 'lamps', (4.4, -1.4, 4.0 + .04 * math.sin(t)), size=.62); S.motes('motes', t, 60, ((-8, 8), (-4, 14), (.3, 8)), .04)
@shot(92.95, 97.4)
def not_a_boat(S, t, u):
    b = beat(t); w = ease((t - 92.95) / 2.1); S.camera((.35 - .5 * u, lerp(-15.5, -5.6, w), 1.9), (.1, 6, lerp(2.6, 2.15, w)), 34, .6 - u); S.night(t, moon=1, moon_at=(9, 17), moon_size=2.3); S.sea(t, extra=(-.35,)); f = 1 + .06 * math.sin(6 * t); op = ramp(b, 95.35, 95.6) * (1 - ramp(b, 96.3, 96.42)); S.light((.50, .48, .74), ((.45, .6, 1.2), '#ffb648', 2.3 * f, 1.6), ((0, -2.3, 1.), FISH, .5, 2.6))
    lantern_snake(S, t, .4, 1.4, .85 * f, 1.0, dict(jaw=1, brow=round(.5 + .2 * op, 1), soft=1, ear=round(.45 - .4 * op, 2), smile=1, lid=round(1 - .9 * op, 2), low=round(.7 - .5 * op, 2), gaze=(-.05, 0)), 2.6, -5); S.draw('glint', art('glitter', seed=1 + int(t * 6) % 4), (.3, -.85, -.12), size=.42, add=1, alpha=.8); S.motes('motes', t, 80, ((-6, 6), (-3, 12), (.2, 6)), .04); S.fade(1 - ramp(t, 96.5, 97.3))
