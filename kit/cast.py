"""The cast: every character is one function that takes a pose and returns a finished paper drawing (SVG text).
serpent(...)  the sea serpent, looking left     fisher(...)  the old fisherman, waist up, with or without boat     person(...)  villagers and the boy, front or back
All numbers in a pose are soft: 0 to 1 or -1 to 1, so a story can move between them."""
from kit.pen import *

# ================================================================ the serpent
CO, CD, CL, GO, CR = '#c8492f', '#7d2230', '#e8744a', '#ffc65c', '#f3c98b'         # copper, dark, light, gold, cream
SERPENT_BOX = (0, 0, 1500, 1300); NECK = (965, 640)                              # the drawing's frame, and the point where the neck sheet starts
HINGE = (868, 650)
def _turn(P, a, c): s, k = math.sin(math.radians(a)), math.cos(math.radians(a)); return [((p[0] - c[0]) * k - (p[1] - c[1]) * s + c[0], (p[0] - c[0]) * s + (p[1] - c[1]) * k + c[1], *p[2:]) for p in P]
def _teeth(P, size, way, n, grow, u0=.03, u1=.97):
    R = even(P, n * 6 + 1); o = ''
    for k in range(n):
        u = (k + .5) / n
        if not u0 <= u <= u1: continue
        i = k * 6 + 3; x, y = side(R, i); a, b, p = R[i - 3], R[i + 3], R[i]; g = size * grow(u); tx, ty = b[0] - a[0], b[1] - a[1]; a = (a[0] + tx * .08, a[1] + ty * .08); b = (b[0] - tx * .08, b[1] - ty * .08); s = (p[0] + way * x * g + tx * .14, p[1] + way * y * g + ty * .14)
        o += f'<path d="M{f1(a[0])},{f1(a[1])}Q{f1(a[0] + way * x * g * .6)},{f1(a[1] + way * y * g * .6)} {f1(s[0])},{f1(s[1])}Q{f1(b[0] + way * x * g * .45)},{f1(b[1] + way * y * g * .45)} {f1(b[0])},{f1(b[1])}Z" fill="url(#tooth)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'
    return o
def _horn(P, b, fill='horn'):
    l, r, R = ribbon(P, lambda t: b * (1 - t) ** .75 + 1.2, 40); return shape(poly(l + r[::-1]), f'url(#{fill})', 6.5) + ''.join(line(f'M{f1(l[i][0])},{f1(l[i][1])}Q{f1(R[i + 1][0])},{f1(R[i + 1][1])} {f1(r[i][0])},{f1(r[i][1])}', INK, 3.4, .5) for i in range(5, 34, 5))
def fan(P0, rays):
    T = [(P0[0] + r * math.cos(math.radians(a)), P0[1] + r * math.sin(math.radians(a))) for a, r in rays]; d = f'M{f1(P0[0])},{f1(P0[1])}L{f1(T[0][0])},{f1(T[0][1])}'
    for a, t in zip(T, T[1:]): m = ((a[0] + t[0]) / 2 * .82 + P0[0] * .18, (a[1] + t[1]) / 2 * .82 + P0[1] * .18); d += f'Q{f1(m[0])},{f1(m[1])} {f1(t[0])},{f1(t[1])}'
    return shape(d + 'Z', 'url(#fin)', 6.5) + ''.join(line(f'M{f1(P0[0])},{f1(P0[1])}L{f1(t[0])},{f1(t[1])}', INK, 4, .65) + line(f'M{f1(P0[0])},{f1(P0[1])}L{f1(t[0] * .96 + P0[0] * .04)},{f1(t[1] * .96 + P0[1] * .04)}', GO, 1.8, .8) for t in T)
def serpent(jaw=0., lid=0., low=0., brow=-.4, soft=0., gaze=(0, 0), ear=0., smile=0., tear=0., part=None):
    """jaw: opening in degrees (0 to 62), the open mouth is really open, you see through it   part: 'back' only what lies behind something in her mouth, 'front' only what lies before it   lid / low: upper and lower eyelid 0 to 1   brow: -1 angry, 1 sad   soft: slit pupil 0, big round pupil 1   gaze: -1 to 1   ear: 0 up, 1 hanging   smile: -1 to 1"""
    if lid + low > .98: lid = 1
    if .5 < lid < .93: lid = .5 if lid < .7 else 1                               # a half closed lid looks like a button, so the eye skips it
    fresh(); s = smile * 24; lip = [(166, 520), (258, 566), (360, 564), (470, 570), (590, 594), (700, 624 - s * .5), (800, 636 - s)]
    top = [(*lip[0], 1), (138, 468), (150, 408), (198, 368), (264, 348), (332, 360), (420, 388), (510, 368), (600, 296), (694, 244), (804, 228), (904, 258), (988, 328), (1042, 430), (1062, 552), (1034, 668), (956, 742), (868, 744), (806, 700 - s * .4), (*lip[-1], 1)]
    head = curve(top + lip[-2:0:-1], True); T = lambda P: _turn(P, 3.4 - jaw, HINGE)
    lip2 = T([(806, 652 - s), (700, 642 - s * .5), (590, 610), (470, 588), (360, 582), (262, 584)]); jawd = curve([(*lip2[0][:2], 1)] + lip2[1:-1] + [(*lip2[-1][:2], 1)] + T([(228, 606), (232, 652), (286, 692), (400, 718), (540, 744), (690, 780), (830, 806), (950, 800), (1010, 740), (980, 660)]), True)
    a_ = 46 * ear
    o = fan((985, 600), [(-46 + a_, 300), (-28 + a_, 350), (-10 + a_, 366), (8 + a_, 344), (25 + a_, 296), (42 + a_ * .8, 236)]) + _horn([(985, 372), (1080, 318), (1178, 304), (1276, 330)], 27)
    hang = lambda P, b, q: _horn(T(P), b, 'fin')
    back, o = o, ''; o += hang([(430, 706), (424, 772), (456, 838), (520, 872)], 15, 0) + hang([(560, 736), (560, 806), (598, 872), (664, 902)], 15, 1) + hang([(700, 770), (706, 836), (748, 894), (812, 916)], 14, 2)
    # mouth: only a little throat right at the hinge, the rest is open air. Then the tongue and the lower jaw
    if jaw < 4.5: back += shape(poly(even(lip, 30) + [(860, 690)] + even(lip2, 30)), '#3a0c26')
    else: A_, B_ = even(lip, 30)[20:], even(lip2, 30)[:10]; p, q = A_[0], B_[-1]; m = (lerp((p[0] + q[0]) / 2, HINGE[0], .42), lerp((p[1] + q[1]) / 2, HINGE[1], .42)); d = poly(A_ + [(860, 700)] + B_)[:-1] + f'Q{f1(m[0])},{f1(m[1])} {f1(p[0])},{f1(p[1])}Z'; back += shape(d, 'url(#throat)') + inside(d, line(f'M{f1(q[0])},{f1(q[1])}Q{f1(m[0])},{f1(m[1])} {f1(p[0])},{f1(p[1])}', '#c23a4c', 26, .55, 'filter="url(#b8)"') + line(f'M{f1(q[0])},{f1(q[1])}Q{f1(m[0])},{f1(m[1])} {f1(p[0])},{f1(p[1])}', INK, 9))
    if jaw > 5: k = min(1, (jaw - 5) / 14); tg = curve(T([(850, 700), (700, 640 - 14 * k), (560, 596 - 26 * k), (420, 578 - 22 * k), (356, 586 - 22 * k), (380, 606 - 8 * k), (520, 622), (700, 690), (840, 760)]), True); back += shape(tg, '#e2596a', 5) + line(curve(T([(840, 712), (700, 656 - 10 * k), (560, 612 - 22 * k), (430, 592 - 20 * k)])), '#a02c4a', 5, .8)
    o += _teeth(lip2[1:][::-1], 44 * min(1, .3 + jaw / 22), -1, 8, lambda u: .8 + .5 * math.sin(u * 9)) if jaw > 3 else ''
    band = lambda P, way, b: poly(even(P, 60) + [(q[0] + side(even(P, 60), i)[0] * b * way, q[1] + side(even(P, 60), i)[1] * b * way) for i, q in enumerate(even(P, 60))][::-1])
    m = T([(600, 700)])[0]
    o += shape(jawd, CO) + inside(jawd, group(scales((200, 540, 1020, 860), 2, 27, CD, CL, GO, 5), turn=-jaw, about=HINGE) + line(jawd, CD, 76, .6, 'filter="url(#b16)"') + shape(band(lip2, 1, 26), CR) + line(curve(lip2), GO, 18, .8, 'filter="url(#b8)"') + line(poly([(q[0] + side(even(lip2, 60), i)[0] * 26, q[1] + side(even(lip2, 60), i)[1] * 26) for i, q in enumerate(even(lip2, 60))], False), INK, 4, .75)) + shape(jawd, 'none', 7.5)
    # upper head over it
    o += _teeth(lip[:-1], 50, 1, 9, lambda u: (1.35 if .08 < u < .30 else .85) * (.9 + .16 * math.sin(u * 14)), .02, .93)
    o += _horn([(908, 292), (1006, 206), (1128, 168), (1244, 176), (1336, 118)], 37)
    o += shape(head, CO) + inside(head, scales((120, 210, 1080, 760), -8, 29, CD, CL, GO, 3) + line(head, CD, 84, .58, 'filter="url(#b16)"') + line(curve([(210, 372), (330, 372), (430, 402), (520, 380), (620, 304), (760, 246), (900, 272)]), '#ffb070', 20, .5, 'filter="url(#b8)"') + shape(band(lip, -1, 30), CR) + line(curve(lip), GO, 22, .85, 'filter="url(#b8)"') + line(poly([(q[0] - side(even(lip, 60), i)[0] * 30, q[1] - side(even(lip, 60), i)[1] * 30) for i, q in enumerate(even(lip, 60))], False), INK, 4.5, .8))
    o += shape(head, 'none', 8)
    for k, q in ((40, .55), (68, .35)): o += line(f'M{800 + k * .2:.0f},{604 - s - k * .7:.0f}Q{800 + k:.0f},{618 - s - k * .4:.0f} {806 + k:.0f},{650 - s + k * .5:.0f}', INK, 4.5, q)
    o += line('M986,470 Q1012,560 972,652 M948,500 Q968,566 940,636', INK, 5, .5) + ''.join(line(curve([(372 + 58 * k, 420 - 5 * k), (386 + 58 * k, 452 - 8 * k), (374 + 58 * k, 486 - 8 * k)]), INK, 4.5, .45) for k in range(3))
    o += shape(curve([(232, 404), (262, 392), (288, 408), (276, 430), (244, 432)], True, 1.), INK) + line(curve([(212, 388), (256, 368), (306, 392)]), INK, 5.5)
    # eye
    EX, EY, A, B = 728, 408, 92, 84; eye = oval(EX, EY, A, B, -8); gx, gy = EX + 34 * gaze[0], EY + 26 * gaze[1]; rx, ry = lerp(17, 50, soft), lerp(58, 56, soft)
    e = shape(eye, 'url(#iris)') + f'<ellipse cx="{f1(gx)}" cy="{f1(gy)}" rx="{f1(rx)}" ry="{f1(ry)}" fill="{INK}"/><ellipse cx="{f1(gx - 22 - 6 * soft)}" cy="{f1(gy - 28)}" rx="{f1(13 + 7 * soft)}" ry="{f1(11 + 7 * soft)}" fill="#fffbe8"/><circle cx="{f1(gx + 16 + 6 * soft)}" cy="{f1(gy + 26)}" r="{f1(5 + 5 * soft)}" fill="#fffbe8" opacity=".85"/>'
    e += line(oval(EX, EY - 6, A + 4, B + 4, -8), '#5a1620', 20, .35, 'filter="url(#b8)"')
    y = lerp(EY - B - 10, EY + 34, lid); q = (26 if brow < 0 else 46) * brow; up = f'M{EX - 130},{EY - 160}L{EX + 130},{EY - 160}L{EX + 130},{f1(y + q * .8 + 12)}Q{EX},{f1(y - 26 + 52 * lid)} {EX - 130},{f1(y - q * .8 + 12)}Z'; e += shape(up, CO, 7) if lid > .02 else ''
    z = lerp(EY + B + 12, EY + 16, low); e += shape(f'M{EX - 130},{EY + 160}L{EX + 130},{EY + 160}L{EX + 130},{f1(z + 14)}Q{EX},{f1(z - 34 * low)} {EX - 130},{f1(z + 14)}Z', CO, 6.5) if low > .02 else ''
    if lid > .93: o += f'<ellipse cx="{EX}" cy="{EY}" rx="{A}" ry="{B}" fill="{CL}" opacity=".45" filter="url(#b8)"/>' + line(f'M{EX - A},{f1(EY + 4 + 26 * low)} Q{EX - 10},{f1(EY + 74 - 190 * low)} {EX + A},{f1(EY + 4 + 26 * low)}', INK, 13) + (''.join(line(f'M{EX + x},{f1(EY + y)} l{f1(x * .16)},22', INK, 7) for x, y in ((-52, 36), (-10, 42), (36, 38))) if low < .3 else line(f'M{EX - 60},{EY + 66} Q{EX},{EY + 84} {EX + 64},{EY + 62}', INK, 5, .5)) + line(f'M{EX - 60},{EY - 34} Q{EX},{EY - 60} {EX + 64},{EY - 30}', INK, 4.5, .4)
    else: o += f'<ellipse cx="{EX}" cy="{EY}" rx="{A + 26}" ry="{B + 24}" fill="#ffcf5e" opacity=".32" filter="url(#b16)"/>' + inside(eye, e) + shape(eye, 'none', 8)
    if tear > 0: ty = EY + 74 + 60 * tear; o += shape(f'M{EX - 40},{f1(ty - 26)}C{EX - 62},{f1(ty + 4)} {EX - 60},{f1(ty + 24)} {EX - 40},{f1(ty + 25)}C{EX - 20},{f1(ty + 24)} {EX - 18},{f1(ty + 4)} {EX - 40},{f1(ty - 26)}Z', '#bfe6ff', 4)
    h = (30 if brow < 0 else 62) * brow; by = -22 - 10 * max(brow, 0) + 8 * lid; o += shape(curve([(EX - 116, EY - 58 - h + by + 16, 1), (EX - 70, EY - 98 - h * .6 + by), (EX + 10, EY - 118 + by), (EX + 82, EY - 92 + h * .3 + by), (EX + 124, EY - 36 + h * .5 + by, 1), (EX + 92, EY - 48 + h * .35 + by), (EX + 30, EY - 76 + by + 2), (EX - 50, EY - 66 - h * .5 + by + 6)], True), CD, 6.5)
    return sheet(back if part == 'back' else o if part == 'front' else back + o)
def whiskers(sway=0.):
    """the two golden whiskers, drawn apart from the head because they never stop moving. sway: phase"""
    fresh(); o = ''; w = lambda k: 16 * math.sin(sway + k)
    for P, b in (([(180, 400), (110, 330 + w(0)), (30, 330 + w(1.2)), (20, 430 + w(2.2)), (70, 500 + w(3)), (40, 590 + w(4))], 15), ([(300, 360), (330, 270 + w(.6)), (420, 220 + w(1.6)), (500, 250 + w(2.6)), (570, 200 + w(3.4))], 13)): d = curve(P, False, 1.); o += line(d, INK, b) + line(d, GO, b * .48)
    return sheet(o)
def skin():
    """the serpent's body as one long strip: scales, golden seam, belly. It repeats every 1440 units. Fins stand on the upper edge"""
    fresh(); o = ''
    for i in range(24): x = 60 * i; h = 62 + 16 * math.sin(i * math.tau / 6); o += ''.join(shape(f'M{x + e - 4},104 Q{x + e + 10},{104 - h * .6:.0f} {x + e + 58},{104 - h:.0f} Q{x + e + 46},{104 - h * .35:.0f} {x + e + 64},104Z', 'url(#fin)', 5) for e in ((0, 1440, -1440) if i in (0, 1, 23) else (0,)))
    R = lambda y, h, c, q=1.: f'<rect x="-40" y="{y}" width="1520" height="{h}" fill="{c}" opacity="{q}"/>'
    o += R(100, 420, CO) + inside('M-40,100H1480V400H-40Z', _tile_scales()) + R(400, 120, 'url(#belly)') + ''.join(line(f'M{x},402 q-22,58 0,116', '#8a4030', 5, .7) for x in range(-24, 1480, 48)) + R(396, 9, GO) + R(100, 110, CD, .35) + R(100, 50, CD, .3) + R(99, 9, INK) + R(511, 9, INK)
    return o
def _tile_scales():
    rnd = random.Random(3); g = 36; o = f'<g fill="none" stroke="{CD}" stroke-width="3.6" stroke-opacity=".55">'
    for j in range(10):
        F = [rnd.random() for _ in range(20)]
        for i in range(-2, 22): x, y = i * 2 * g + (g if j % 2 else 0), 90 + j * g * .92; q = F[i % 20]; fu = f' fill="{GO}" fill-opacity=".34"' if q < .06 else f' fill="{CL}" fill-opacity=".36"' if q < .25 else f' fill="{CD}" fill-opacity=".2"' if q < .37 else ''; o += f'<path d="M{x - g},{f1(y)}Q{x - g * .92:.1f},{f1(y + g * 1.05)} {x},{f1(y + g * 1.22)}Q{x + g * .92:.1f},{f1(y + g * 1.05)} {x + g},{f1(y)}"{fu}/>'
    return o + '</g>'


# ================================================================ people
SK, SD, YE, YD, HA, HD = '#e0a274', '#b97650', '#f0b832', '#c98a1c', '#ece8ee', '#b9b3c6'       # skin, skin shadow, yellow, yellow shadow, white hair, its shadow
def hand(kind, x, y, turn=0, flip=1, skin=SK, size=1.):
    """a hand with fingers. The wrist is at x, y, the fingers point down before turning. kinds: fist, open, flat, and palm (no fingers, they come with over). For holding something take grip"""
    if kind == 'fist': o = cast([oval(0, 8, 13.5, 12)], skin, 3) + cast([finger([(-10.2 + 6.9 * i, 7 + abs(i - 1.4)), (-10. + 6.8 * i, 19.5 - abs(i - 1.4) * 1.6)], 4.3, 4., 10) for i in range(4)], skin, 2.5) + ''.join(line(f'M{f1(-6.7 + 6.9 * i)},9V20', INK, 2.1) for i in range(3)) + cast([finger([(-12, 7), (-13, 12.5), (-9, 16.5), (-4.5, 17)], 3.6, 3.1, 14)], skin, 2.4)
    elif kind == 'open': o = cast([oval(0, 10, 12.5, 12), *[finger([(-8.5 + 5.7 * i, 14), (-12 + 8.1 * i, 25), (-14.5 + 9.7 * i, 34.5 - 3.2 * abs(i - 1.4))], 4.5, 3.9, 14) for i in range(4)], finger([(-8, 9), (-15.5, 11.5), (-20.5, 17)], 4., 3.4, 14)], skin, 3) + line('M-6,13 q6,5 12,0', SD, 2, .8)
    elif kind == 'palm': o = cast([oval(0, 8, 13.5, 13)], skin, 3)
    else: o = cast([oval(0, 9, 12, 11.5), *[finger([(-8 + 5.3 * i, 14), (-8 + 5.3 * i, 23), (-6.6 + 4.6 * i, 31 - 2.4 * abs(i - 1.4))], 4.1, 3.7, 14) for i in range(4)], finger([(-8.5, 8), (-13, 13), (-12.5, 18.5)], 3.7, 3.2, 14)], skin, 3) + ''.join(line(f'M{-5.4 + 5.3 * i:.1f},17V29', INK, 1.9, .75) for i in range(3))
    return group(o, x, y, turn, f'{f1(flip * size)},{f1(size)}' if flip < 0 or size != 1 else 1.)
def grip(x, y, turn=0, flip=1, skin=SK, size=1.):
    """a hand that really holds a stick. turn: direction of the stick, 0 is upright. Returns (behind, front): draw behind, then the thing, then front"""
    g = lambda o: group(o, x, y, turn, f'{f1(flip * size)},{f1(size)}' if flip < 0 or size != 1 else 1.); F = [finger([(9.5 - .9 * abs(i - 1.3), -10.8 + 7.2 * i), (0, -11.2 + 7.3 * i), (-8 + 1.1 * abs(i - 1.2), -10.6 + 7.2 * i)], 4.6, 4.1, 10) for i in range(4)]
    behind = cast([oval(1.5, 0, 15, 16)], skin, 3); front = cast(F, skin, 2.7) + ''.join(line(f'M{f1(10.5 - abs(i - 1))},{f1(-7.1 + 7.3 * i)}H-8', INK, 2.1) for i in range(3)) + cast([finger([(-11.5, 3), (-12.4, -3.5), (-9, -9), (-3.5, -10.6)], 3.7, 3.1, 14)], skin, 2.5)
    return g(behind), g(front)
def over(x, y, turn=0, flip=1, skin=SK, size=1.):
    """four fingers that hang over the edge of a sheet from behind. x, y: the edge. The thumb lies along the edge. The palm behind the sheet belongs to the arm (kind palm)"""
    return group(cast([finger([(-6, -9), (-17, -10.5), (-24, -5)], 4., 3.5, 12)], skin, 2.6) + cast([finger([(-11.5 + 7.6 * i, -9), (-11.8 + 7.8 * i, 4), (-11 + 7.4 * i, 17 - 2.6 * abs(i - 1.4))], 4.7, 4.2, 12) for i in range(4)], skin, 2.7) + ''.join(line(f'M{f1(-7.8 + 7.7 * i)},-8V13', INK, 2.1) for i in range(3)), x, y, turn, f'{f1(flip * size)},{f1(size)}' if flip < 0 or size != 1 else 1.)
def _angle(a, b): return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 90
def held(E, H):
    """middle of the closed hand, where the held stick runs through"""
    u = math.radians(_angle(E, H) + 90); return H[0] + 5 * math.cos(u), H[1] + 5 * math.sin(u)
def arm(S, E, H, kind, cloth, shade, flip, thick=17, skin=SK, cuff=True, patch=True, hold_turn=0):
    """sleeve from shoulder S over elbow E to hand H, own outline, no seam at the shoulder"""
    w = _angle(E, H); u = math.radians(w + 90); back = (H[0] - 13 * math.cos(u), H[1] - 13 * math.sin(u)); M = [S, ((S[0] + E[0]) / 2 + (E[0] - S[0]) * .08, (S[1] + E[1]) / 2 + (E[1] - S[1]) * .08), E, back]
    o = grip(*held(E, H), hold_turn, flip, skin)[0] if kind == 'grip' else hand(kind, H[0] - 4 * math.cos(u), H[1] - 4 * math.sin(u), w, flip, skin) if kind else ''
    o += cast([limb(M, thick, thick * .8)], cloth, 3.4) + inside(limb(M, thick, thick * .8), line(curve([(p[0] - 9 * flip, p[1] + 5) for p in M]), shade, 9, .5))
    if cuff: o += shape(limb([(back[0] - 5 * math.cos(u), back[1] - 5 * math.sin(u)), (back[0] + 7 * math.cos(u), back[1] + 7 * math.sin(u))], thick * .92, thick * .92, 6), shade, 3.2)
    o += f'<circle cx="{f1(S[0])}" cy="{f1(S[1])}" r="{thick - 1.2:.1f}" fill="{cloth}"/>' if patch else ''
    if patch and kind and kind != 'grip' and math.dist(S, H) < 64: q = limb([E, ((E[0] + back[0]) / 2, (E[1] + back[1]) / 2), back], thick * .9, thick * .8, 12); o += hold(E, H, kind, flip, skin) + cast([q], cloth, 3.4) + f'<circle cx="{f1(E[0])}" cy="{f1(E[1])}" r="{thick * .9 - 1:.1f}" fill="{cloth}"/>' + (shape(limb([(back[0] - 5 * math.cos(u), back[1] - 5 * math.sin(u)), (back[0] + 7 * math.cos(u), back[1] + 7 * math.sin(u))], thick * .92, thick * .92, 6), shade, 3.2) if cuff else '')      # the hand rests on the chest: forearm in front of the shoulder
    return o
def hold(E, H, kind, flip, skin=SK, turn=0):
    """the hand once more, drawn over the thing it holds. For kind grip only the fingers and the thumb. turn: direction of the held stick"""
    if kind == 'grip': return grip(*held(E, H), turn, flip, skin)[1]
    w = _angle(E, H); u = math.radians(w + 90); return hand(kind, H[0] - 4 * math.cos(u), H[1] - 4 * math.sin(u), w, flip, skin)
def lantern(x, y, lit=1., turn=0):
    """hangs from its handle at x, y"""
    g = line('M-20,22 C-20,-10 20,-10 20,22', INK, 7.5) + line('M-20,22 C-20,-10 20,-10 20,22', '#8a6a4a', 3) + shape('M-14,20 h28 l4,-7 h-36Z M-18,70 h36 v7 h-36Z', '#7a4a2c', 3.4) + shape('M-14,20 h28 l4,50 h-36Z', 'url(#glass)' if lit > .5 else '#8f86b8', 3.6)
    if lit > .5: g += shape('M0,66 C-10,60 -8,48 0,36 C8,48 10,60 0,66Z', '#fff8d8')
    return group(g + line('M0,20V32 M-7,20L-10,70 M7,20L10,70', INK, 1.8, .5), x, y, turn)
def paddle(a, b):
    """an oar from its handle a to the end of the blade b"""
    q = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 90; l = math.dist(a, b) or 1; e = (b[0] - (b[0] - a[0]) * 48 / l, b[1] - (b[1] - a[1]) * 48 / l)
    return group(shape(curve([(-5, -4), (-13, 10), (-15, 32), (-8, 48), (8, 48), (15, 32), (13, 10), (5, -4)], True, .8), '#b9803e', 3) + line('M0,2V36', INK, 2.4, .5), e[0], e[1], q) + shape(finger([a, e], 5.2, 5.2, 6), '#c98f4a', 3)
FISHER_BOX = (-230, -270, 480, 400)
def fisher(mouth=0., smile=0., brow=0., up=0., gaze=(0, 0), blink=0, happy=0., turn=0., tilt=0., lean=0., rise=0., right=((82, -66), (112, -98), 'grip'), left=((-62, -44), (-72, -8), 'fist'), light=1, boat=True, oar=None, laid=None, back=False, swing=0., lamp=None, before=''):
    """the old fisherman. mouth 0 to 1, smile 0 to 1, brow -1 stern to 1 worried, up: brows raised, gaze -1 to 1, turn: face to the side -1 to 1, tilt / lean in degrees, rise: how far he stands up in the boat
    right, left: (elbow, hand, kind of hand: fist, open, flat, grip)   light 1: lantern in the right hand   lamp: (x, y) lantern standing in the boat   oar: ((x, y) top, (x, y) blade), it lies on the rim and goes down outside the boat, both hands hold it. laid: the same two points, but the oar only rests on the rim   back: seen from behind"""
    fresh(); o = ''; H = lambda q: (q[0], q[1])
    hem = 42 if boat else 60; body = f'M-46,{hem} C-58,-30 -56,-84 -34,-100 C-18,-110 24,-110 40,-100 C60,-84 62,-30 56,{hem}Z'; legs = shape(f'M-44,40 L-50,{54 + rise} L60,{54 + rise} L54,40Z', '#33407e', 3.4) if rise > 2 else ''
    t = legs + cast([body], YE, 3.4) + inside(body, f'<path d="M-60,-110C-30,-70 -30,-20 -34,60L-80,60Z" fill="{YD}" opacity=".75"/>' + ('' if back else line('M4,-104C2,-60 4,-20 6,60', INK, 2.8, .75)))
    if back: t += line('M4,-98 V50', YD, 3, .8) + line('M-30,-60 q-6,20 -4,40 M40,-60 q6,20 4,40', INK, 2.4, .5)
    else: t += ''.join(f'<circle cx="12" cy="{y}" r="3.1" fill="#7a4a1c"/>' for y in (-74, -48, -22, 6))
    # head
    kd = 9 * mouth; hd = f'M-33,-176C-35,-208 -18,-220 4,-220C28,-220 42,-207 41,-176C41,-148 36,{f1(-128 + kd * .6)} 22,{f1(-118 + kd)}C10,{f1(-110 + kd)} -4,{f1(-110 + kd)} -15,{f1(-118 + kd)}C-29,{f1(-128 + kd * .6)} -33,-148 -33,-176Z'; tx = 8 * turn
    neck = cast(['M-12,-126 L-14,-98 C-4,-90 14,-90 22,-98 L20,-126Z'], SK, 3.4) + line('M-13,-112 C-4,-100 14,-100 21,-112', SD, 7, .7)
    h = cast([hd, oval(-35 - 3 * turn, -160, 7, 10.5, -8), oval(43 - 3 * turn, -160, 7, 10.5, 8)], SK, 3.4) + inside(hd, f'<path d="M-40,-230C-14,-190 -16,-140 -20,-104L-50,-104Z" fill="{SD}" opacity=".5"/><path d="M44,-200C34,-170 34,-140 24,-116L60,-116Z" fill="#ffd9a0" opacity=".5"/>')
    tuft = lambda P: shape(curve(P, True), HA, 3.2); e = -3 * turn
    if back:
        h += shape(curve([(-40, -190), (-46, -170), (-42, -146), (-24, -132), (4, -128), (32, -132), (50, -146), (54, -170), (48, -190), (36, -174), (18, -166), (4, -164), (-10, -166), (-28, -174)], True), HA, 3.2) + ''.join(line(f'M{x},-158 q{(x - 4) * .1:.0f},14 {(x - 4) * .05:.0f},24', HD, 2.4) for x in (-26, -10, 6, 22, 36))
    h += ''.join(line(f'M{x},-219 q{q},-13 {q * 2.2:.1f},-12', HA, 3.4) for x, q in ((-4, -5), (4, 2), (12, 6)))
    if not back:
        h += tuft([(-30 + e, -196), (-41 + e, -190), (-46 + e, -176), (-44 + e, -162), (-38 + e, -166), (-34 + e, -178), (-29 + e, -188)]) + tuft([(38 + e, -196), (49 + e, -190), (54 + e, -176), (52 + e, -162), (46 + e, -166), (42 + e, -178), (37 + e, -188)])
        f = line(f'M-14,{f1(-204 - 3 * up)}Q4,{f1(-209 - 3 * up)} 22,{f1(-204 - 3 * up)} M-10,{f1(-197 - 3 * up)}Q4,{f1(-201 - 3 * up)} 18,{f1(-197 - 3 * up)}', SD, 2.4)
        if blink or happy > .6: q = -10 if happy > .6 else 5; f += line(f'M-23,-163q9.5,{q} 19,0 M12,-163q9.5,{q} 19,0', INK, 3.8)
        else:
            for x in (-13.5, 21.5): ey = f'M{x - 10.5},-163.5Q{x - 6},{f1(-172 + 3 * happy)} {x},{f1(-172 + 3 * happy)}Q{x + 7},{f1(-172 + 3 * happy)} {x + 10.5},-163.5Q{x + 5},{f1(-156 - 3 * happy)} {x},{f1(-156 - 3 * happy)}Q{x - 6},{f1(-156 - 3 * happy)} {x - 10.5},-163.5Z'; f += shape(ey, '#fffaf0') + inside(ey, f'<circle cx="{f1(x + 4.6 * gaze[0])}" cy="{f1(-164 + 4 * gaze[1])}" r="5.4" fill="{INK}"/><circle cx="{f1(x + 4.6 * gaze[0] - 1.8)}" cy="{f1(-166 + 4 * gaze[1])}" r="1.7" fill="#fff"/>') + shape(ey, 'none', 2.6)
            f += line('M-23,-152 q9,5 17,1 M14,-151 q9,4 17,-1', SD, 2.2)
        b = 7 * brow; r = -7 * up - 2 * max(brow, 0); f += tuft([(-29, -174 + b * .7 + r), (-19, -183 + b * .2 + r), (-4, -180 - b + r), (-3, -172 - b + r), (-15, -174 + b * .2 + r)]) + tuft([(37, -174 + b * .7 + r), (27, -183 + b * .2 + r), (12, -180 - b + r), (11, -172 - b + r), (23, -174 + b * .2 + r)])
        f += f'<path d="M4,-170C2,-160 -5,-152 -5,-146C-5,-138 14,-138 14,-146C14,-152 8,-160 6,-170" fill="{SK}"/>' + line('M-1,-157C-7,-150 -7,-139 4,-139C16,-139 16,-150 10,-157', INK, 3) + '<circle cx="8" cy="-149" r="2.6" fill="#ffd9b0"/>'
        if mouth > .06: q = 9 + 5 * smile; z = 2 + 16 * mouth; d = f'M{f1(4 - q)},-130Q4,{f1(-134 + 2 * smile)} {f1(4 + q)},-130Q{f1(4 + q * .8)},{f1(-128 + z * .9)} 4,{f1(-127 + z)}Q{f1(4 - q * .8)},{f1(-128 + z * .9)} {f1(4 - q)},-130Z'; f += shape(d, '#5a1626', 3.2) + inside(d, f'<ellipse cx="4" cy="{f1(-126 + z)}" rx="{f1(q * .7)}" ry="{f1(z * .4)}" fill="#d9606a"/>')
        elif smile > .3: f += line(f'M-9,-124 Q4,{f1(-124 + 9 * smile)} 17,-124', INK, 3)
        g = 2.5 * mouth + 4 * smile; f += group(shape(curve([(4, -138), (-10, -143), (-26, -136 - g * .4), (-38 - g * .4, -120 - g), (-30, -119 - g * .5), (-16, -121), (4, -127), (24, -121), (38, -119 - g * .5), (46 + g * .4, -120 - g), (34, -136 - g * .4), (18, -143)], True), HA, 3.2) + line('M-8,-137Q-20,-132 -28,-123 M-3,-133Q-12,-128 -18,-123 M16,-137Q28,-132 36,-123 M11,-133Q20,-128 26,-123', HD, 2.4), y=-3.5 * mouth)
        h += group(f, x=tx)
    collar = '' if back else shape('M-24,-104L-6,-88L-20,-78L-34,-96Z M32,-104L14,-88L28,-78L42,-96Z', YE, 3.4)
    if back: collar = shape('M-28,-102 Q4,-86 36,-102 L30,-114 Q4,-104 -22,-114Z', YE, 3.4)
    parts = t + neck + group(h, turn=tilt, about=(4, -112)) + collar
    # arms: whatever he holds runs between the back of the hand and the fingers
    if light and right[2] == 'fist': right = (right[0], right[1], 'grip')
    if oar:                                                                    # arms, oar and hands lie outside, in front of the boat. The body leans, the oar does not
        q = math.degrees(math.atan2(oar[1][1] - oar[0][1], oar[1][0] - oar[0][0])) + 90; sh = _turn([(40, -82), (-34, -82)], lean, (4, 40)); ar, al = arm(sh[0], right[0], right[1], 'grip', YE, YD, 1, hold_turn=q), arm(sh[1], left[0], left[1], 'grip', YE, YD, -1, hold_turn=q); before = ar + al + paddle(*oar) + hold(right[0], right[1], 'grip', 1, turn=q) + hold(left[0], left[1], 'grip', -1, turn=q) + before
    else:
        ar, al = arm((40, -82), H(right[0]), H(right[1]), right[2], YE, YD, 1, hold_turn=90), arm((-34, -82), H(left[0]), H(left[1]), left[2], YE, YD, -1); c = held(H(right[0]), H(right[1])); la = lantern(c[0], c[1] + 5, 1, swing - lean) if light else ''
        parts += (al if back else '') + ar + la + (hold(H(right[0]), H(right[1]), right[2], 1, turn=90) if light else '') + ('' if back else al)
    if laid: before = paddle(*laid) + before
    parts = group(group(parts, turn=lean, about=(4, 40)), y=-rise)
    if boat:
        rim = 'M-170,-16 Q-100,6 10,6 Q120,4 198,-24'; inn = 'M-170,-16 Q-60,-34 20,-32 Q130,-34 198,-24 Q120,4 10,6 Q-100,6 -170,-16Z'; hull = 'M-170,-16Q-150,44 -98,60L114,60Q172,44 198,-24Q120,4 10,6Q-100,6 -170,-16Z'
        parts = shape(inn, '#4c2434', 5) + line('M-160,-19 Q-60,-34 20,-32 Q130,-34 190,-25', '#d99a4e', 4.5) + (lantern(lamp[0], lamp[1], 1, swing) if lamp else '') + parts + shape(hull, 'url(#wood)', 5.4) + line('M-155,12Q-60,33 20,33Q120,31 184,4 M-134,39Q-40,50 24,50Q100,48 154,30', INK, 3, .6) + line('M-120,14l6,16 M-40,26l3,20 M60,28l-3,18 M136,16l-8,18', INK, 2.4, .45) + line(rim, INK, 12) + line(rim, '#d99a4e', 6.5) + before
        if not oar and left[2] == 'fist' and left[1][1] > -24 and not rise: parts += hand('fist', left[1][0], -14, 0, -1)
    return sheet(parts)


def hull():
    """only the front wall of the boat, to put someone else between it and the fisherman"""
    rim = 'M-170,-16 Q-100,6 10,6 Q120,4 198,-24'; h = 'M-170,-16Q-150,44 -98,60L114,60Q172,44 198,-24Q120,4 10,6Q-100,6 -170,-16Z'; return shape(h, 'url(#wood)', 5.4) + line('M-155,12Q-60,33 20,33Q120,31 184,4 M-134,39Q-40,50 24,50Q100,48 154,30', INK, 3, .6) + line('M-120,14l6,16 M-40,26l3,20 M60,28l-3,18 M136,16l-8,18', INK, 2.4, .45) + line(rim, INK, 12) + line(rim, '#d99a4e', 6.5)


# ---------------------------------------------------------------- the village
BOY = dict(cloth=YE, shade=YD, hair='#2b1c33', style='messy', kid=1); WOMAN = dict(cloth='#1f8f8a', shade='#136364', hair='#e2574c', style='scarf', kid=0); MAN = dict(cloth='#c8452f', shade='#8d2a26', hair='#2b1c33', style='short', kid=0, wide=1.25, beard=1); GRAN = dict(cloth='#7a4fa0', shade='#54347a', hair='#cfc8d8', style='bun', kid=0, wide=.95, low=26); GIRL = dict(cloth='#4f9a4a', shade='#35702f', hair='#2b1c33', style='tails', kid=1)
PERSON_BOX = (-190, -300, 380, 460)
def pot(x, y, turn=0, hit=0., size=1.2):
    """a pot with a long handle. x, y: the place on the handle where the hand holds it, the pot itself hangs to the right"""
    g = shape(finger([(-15, 0), (40, -3)], 5.6, 6.4, 8), '#8a5640', 3.6) + line('M-10,-2.5H26', '#c58a62', 2.4, .8) + group(shape('M-34,-20 H34 V6 Q32,30 0,31 Q-32,30 -34,6Z', '#5a6488', 4) + '<path d="M-26,-14 V6 Q-24,20 -10,24" fill="none" stroke="#a9b4dc" stroke-width="5" stroke-linecap="round" opacity=".8"/>' + shape('M-39,-26 H39 V-17 H-39Z', '#6f7aa3', 4), 66, 4)
    if hit > .05: g += group(''.join(line(f'M{f1((50 + 6 * hit) * math.cos(a))},{f1(-22 + (30 + 6 * hit) * math.sin(a))}L{f1((60 + 16 * hit) * math.cos(a))},{f1(-22 + (40 + 16 * hit) * math.sin(a))}', '#fff3b0', 5) for a in (3.4, 3.8, -.95, -.55, -.15, .3)), 66, 4)
    return group(g, x, y, turn, size)
def spoon(x, y, turn=0): return group(line('M0,20 V-52', INK, 10) + line('M0,20 V-52', '#c98f55', 5) + shape(oval(0, -62, 11, 15), '#c98f55', 3.4) + line('M-4,-66 q-2,6 2,10', '#8a5a34', 2.4, .7), x, y, turn)
def bang(u, hit=0.):
    """arms for hitting the pot. u 0: spoon up in the air, 1: spoon on the pot"""
    return dict(left=((-92, -48), (-76, -18), 'grip'), pan=-3 + 5 * hit, right=((lerp(98, 114, u), lerp(-58, -10, u)), (lerp(112, 94, u), lerp(-108, -40, u)), 'grip'), tool=lerp(14, -84, u), hit=hit)
def person(look, mouth=0., smile=0., brow=0., up=0., gaze=(0, 0), blink=0, turn=0., tilt=0., lean=0., right=((74, -52), (60, -98), 'fist'), left=((-66, -40), (-30, -52), 'fist'), pan=None, tool=None, hit=0., back=False, legs=True):
    """a villager. look: BOY, WOMAN, MAN, GRAN, GIRL or your own.   pan: turn of the pot in the left hand   tool: turn of the spoon in the right hand   hit: ring of the bang 0 to 1. bang(u) gives all of that for one swing"""
    fresh(); kid = look['kid']; w = look.get('wide', 1.); C, S, R = look['cloth'], look['shade'], look['hair']; o = ''; b = 40 * w * (.92 if kid else 1); hy = -148 if kid else -156; rx, ry = (50, 47) if kid else (40, 47)
    if legs:
        P = '#33407e' if look['style'] in ('messy', 'short') else S
        if P == S: o += shape(f'M{f1(-b)},-20 Q{f1(-b - 14)},60 {f1(-b - 20)},100 Q0,116 {f1(b + 20)},100 Q{f1(b + 14)},60 {f1(b)},-20Z', S, 3.6)
        o += ''.join(cast([limb([(q * b * .5, 0), (q * b * .55, 60), (q * b * .55, 112)], 15 * w if P != S else 0.1, 13 * w if P != S else .1)], P, 3.4) if P != S else '' for q in (-1, 1)) + ''.join(shape(oval(q * b * .6, 124, 18, 9), SK, 3.2) + shape(limb([(q * b * .57, 104), (q * b * .57, 120)], 8, 8, 5), SK, 0) for q in (-1, 1))
    body = f'M{f1(-b)},14 C{f1(-b - 10)},-40 {f1(-b - 4)},-80 {f1(-b * .7)},-92 C-14,-102 14,-102 {f1(b * .7)},-92 C{f1(b + 4)},-80 {f1(b + 10)},-40 {f1(b)},14Z'
    o += shape('M-11,-116 L-13,-90 Q0,-82 13,-90 L11,-116Z', SK, 3.4) + cast([body], C, 3.4) + inside(body, f'<path d="M{f1(-b - 12)},-100C{f1(-b * .4)},-70 {f1(-b * .5)},-20 {f1(-b * .5)},20L-90,20Z" fill="{S}" opacity=".7"/>') + ('' if back else shape('M-15,-98 Q0,-78 15,-98 Q0,-90 -15,-98Z', SK, 3))
    if look['style'] == 'messy' and not back: o += line('M0,-84V12', INK, 2.6, .7) + ''.join(f'<circle cx="7" cy="{y}" r="3" fill="#7a4a1c"/>' for y in (-62, -36, -10))
    hd = curve([(-rx, hy - 4), (-rx * .84, hy - ry * .72), (0, hy - ry), (rx * .84, hy - ry * .72), (rx, hy - 4), (rx * .82, hy + ry * .62), (0, hy + ry), (-rx * .82, hy + ry * .62)], True, 1.); h = ''; e = -3 * turn
    st = look['style']
    if st == 'tails': h += ''.join(shape(curve([(q * rx * .8, hy - 26), (q * (rx + 26), hy - 34), (q * (rx + 38), hy + 4), (q * (rx + 20), hy + 34), (q * (rx + 10), hy)], True), R, 3.4) + shape(oval(q * (rx + 1), hy - 22, 6, 8), '#ffb23e', 3) for q in (-1, 1))
    if st == 'bun': h += shape(oval(0, hy - ry - 10, 20, 17), R, 3.4)
    h += cast([hd, oval(-rx - 1 + e, hy + 6, 8, 11, -8), oval(rx + 1 + e, hy + 6, 8, 11, 8)], SK, 3.4) + inside(hd, f'<path d="M{-rx - 6},{hy - 60}C{-rx * .5},{hy - 20} {-rx * .5},{hy + 20} {-rx * .4},{hy + 60}L{-rx - 20},{hy + 60}Z" fill="{SD}" opacity=".45"/>')
    if not back:
        sx, sy, sr = (19, 6, 9.5) if kid else (15.5, 2, 7.4); f = ''
        for q in (-1, 1):
            x, y = q * sx, hy + sy
            if blink: f += line(f'M{x - sr:.1f},{y} q{sr:.1f},{5 if smile < .6 else -9} {2 * sr:.1f},0', INK, 3.8)
            else: ey = oval(x, y, sr, sr * 1.12); f += shape(ey, '#fffaf0') + inside(ey, f'<circle cx="{f1(x + sr * .42 * gaze[0])}" cy="{f1(y + sr * .42 * gaze[1])}" r="{f1(sr * .66)}" fill="{INK}"/><circle cx="{f1(x + sr * .42 * gaze[0] - sr * .24)}" cy="{f1(y + sr * .42 * gaze[1] - sr * .28)}" r="{f1(sr * .22)}" fill="#fff"/>') + shape(ey, 'none', 2.8)
            f += line(f'M{f1(x - q * sr * .9)},{f1(y - sr * 1.7 - 6 * up - 5 * brow)}Q{x},{f1(y - sr * 2.1 - 6 * up)} {f1(x + q * sr * 1.1)},{f1(y - sr * 1.6 - 6 * up + 4 * brow)}', R if st not in ('scarf', 'bun') else '#2b1c33' if st == 'scarf' else HD, 4.6)
        ny = hy + (15 if kid else 14); f += line(f'M-5,{ny} q5,6 10,0', INK, 3); my = hy + (28 if kid else 27)
        if look.get('beard'): f += shape(curve([(-24, my - 9), (0, my - 14), (24, my - 9), (30, my + 6), (14, my), (0, my - 3), (-14, my), (-30, my + 6)], True), R, 3)
        if mouth > .08: q = 8 + 6 * smile + 3 * (1 - mouth); z = 3 + 17 * mouth; d = f'M{f1(-q)},{my}Q0,{f1(my - 4 + 5 * smile)} {f1(q)},{my}Q{f1(q * .9)},{f1(my + z)} 0,{f1(my + z)}Q{f1(-q * .9)},{f1(my + z)} {f1(-q)},{my}Z'; f += shape(d, '#5a1626', 3.2) + inside(d, f'<ellipse cx="0" cy="{f1(my + z)}" rx="{f1(q * .7)}" ry="{f1(z * .4)}" fill="#d9606a"/>' + (f'<rect x="-9" y="{my - 4}" width="8" height="8" fill="#fffaf0"/><rect x="2" y="{my - 4}" width="8" height="8" fill="#fffaf0"/>' if kid and smile > .2 else ''))
        else: f += line(f'M-9,{my + 2} q9,{f1(9 * smile - 5 * (brow > .4))} 18,0', INK, 3.2)
        h += group(f, x=8 * turn)
    if st == 'messy':
        h += shape(curve([(-rx - 5, hy + (24 if back else 2)), (-rx - 12, hy - 30), (-rx + 2, hy - 52), (-22, hy - 68), (-6, hy - 56), (8, hy - 74), (22, hy - 58), (42, hy - 60), (rx + 6, hy - 34), (rx + 6, hy + (24 if back else 2)), *([(rx * .5, hy + 40), (12, hy + 30), (-10, hy + 42), (-rx * .5, hy + 32)] if back else [(rx - 8, hy - 16), (rx * .5, hy - 30), (18, hy - 16), (2, hy - 32), (-14, hy - 14), (-28, hy - 30), (-rx + 6, hy - 14)])], True, .8), R, 3.6) + line(f'M-20,{hy - 48} q-8,10 -8,20 M12,{hy - 52} q-2,10 4,18', '#5b4568', 3.4, .8)
    elif st == 'short': h += shape(curve([(-rx - 3, hy + (22 if back else -4)), (-rx - 5, hy - 34), (-22, hy - 56), (8, hy - 58), (32, hy - 48), (rx + 5, hy - 26), (rx + 3, hy + (22 if back else -4)), *([(20, hy + 34), (-20, hy + 34)] if back else [(rx - 6, hy - 22), (10, hy - 28), (-20, hy - 24), (-rx + 6, hy - 18)])], True, .8), R, 3.6)
    elif st in ('bun', 'tails'): h += shape(curve([(-rx - 3, hy + (22 if back else 0)), (-rx - 4, hy - 34), (-20, hy - ry - 8), (20, hy - ry - 8), (rx + 4, hy - 34), (rx + 3, hy + (22 if back else 0)), *([(20, hy + 38), (-20, hy + 38)] if back else [(rx - 10, hy - 22), (4, hy - 38), (-rx + 10, hy - 22)])], True, .8), R, 3.6) + line(f'M0,{hy - ry - 4} V{hy - 36}', '#8f86a2' if st == 'bun' else '#5b4568', 3, .8)
    elif st == 'scarf': h += shape(curve([(-rx - 7, hy + 12), (-rx - 5, hy - 34), (-16, hy - ry - 9), (18, hy - ry - 9), (rx + 5, hy - 34), (rx + 7, hy + 12), *([(18, hy + 46), (-18, hy + 46)] if back else [(rx - 5, hy - 12), (0, hy - 32), (-rx + 5, hy - 12)])], True, .8), R, 3.6) + shape(curve([(rx - 2, hy + 6), (rx + 22, hy + 20), (rx + 18, hy + 48), (rx + 2, hy + 24)], True), R, 3.4) + ''.join(f'<circle cx="{x}" cy="{hy + y}" r="4" fill="#ffd98a"/>' for x, y in ((-26, -34), (-4, -46), (20, -38)))
    o += group(h, turn=tilt, about=(0, hy + ry - 4))
    if left:
        k = left[2] if pan is None else 'grip'; c = held(left[0], left[1]); o += arm((-b * .82, -76), left[0], left[1], k, C, S, -1, 14.5, hold_turn=90) + (pot(c[0], c[1], pan, hit) + hold(left[0], left[1], 'grip', -1, turn=90 + pan) if pan is not None else '')
    if right: k = right[2] if tool is None else 'grip'; c = held(right[0], right[1]); o += arm((b * .82, -76), right[0], right[1], k, C, S, 1, 14.5, hold_turn=tool or 0) + (spoon(c[0], c[1], tool) + hold(right[0], right[1], 'grip', 1, turn=tool) if tool is not None else '')
    return sheet(group(o, turn=lean, about=(0, 100)))
