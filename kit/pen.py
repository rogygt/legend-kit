"""The pen: small helpers that turn points into clean SVG paper shapes. Plain Python, no libraries.
Rule of the whole look: every thing is a paper sheet with an ink line, a light cut edge and a soft shadow."""
import math, random, re

INK = '#2a0d1c'
f1 = lambda x: f'{x:.1f}'
lerp = lambda a, b, u: a + (b - a) * u
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ramp(t, a, b): return ease((t - a) / (b - a))                    # 0 before a, 1 after b, soft in between


# ---------------------------------------------------------------- lines
def curve(P, closed=False, k=.5, start=True):
    """soft line through the points. A point with a third value 1 is a sharp corner"""
    n = len(P); d = f'M{f1(P[0][0])},{f1(P[0][1])}' if start else ''; corner = lambda i: len(P[i % n]) > 2 and P[i % n][2]
    for i in range(n if closed else n - 1):
        a, b = P[i], P[(i + 1) % n]; v = P[i - 1] if (i or closed) else a; w = P[(i + 2) % n] if (closed or i + 2 < n) else b
        p = (0, 0) if corner(i) else ((b[0] - v[0]) * k / 3, (b[1] - v[1]) * k / 3); q = (0, 0) if corner(i + 1) else ((w[0] - a[0]) * k / 3, (w[1] - a[1]) * k / 3)
        d += f'C{f1(a[0] + p[0])},{f1(a[1] + p[1])} {f1(b[0] - q[0])},{f1(b[1] - q[1])} {f1(b[0])},{f1(b[1])}'
    return d + ('Z' if closed else '')


def even(P, n=80):
    """the same soft line as n points with equal distance"""
    Q = []
    for i in range(len(P) - 1):
        a, b = P[i], P[i + 1]; v = P[i - 1] if i else a; w = P[i + 2] if i + 2 < len(P) else b
        for j in range(16):
            t = j / 16; h = (2 * t ** 3 - 3 * t * t + 1, t ** 3 - 2 * t * t + t, -2 * t ** 3 + 3 * t * t, t ** 3 - t * t); Q.append(tuple(h[0] * a[q] + h[1] * (b[q] - v[q]) * .5 + h[2] * b[q] + h[3] * (w[q] - a[q]) * .5 for q in (0, 1)))
    Q.append(P[-1][:2]); L = [0]
    for a, b in zip(Q, Q[1:]): L.append(L[-1] + math.dist(a, b))
    R, j = [], 0
    for i in range(n):
        s = L[-1] * i / (n - 1)
        while j < len(L) - 2 and L[j + 1] < s: j += 1
        t = (s - L[j]) / max(L[j + 1] - L[j], 1e-6); R.append(tuple(Q[j][q] + (Q[j + 1][q] - Q[j][q]) * t for q in (0, 1)))
    return R


def side(R, i):
    a, b = R[max(i - 1, 0)], R[min(i + 1, len(R) - 1)]; d = math.dist(a, b) or 1; return (-(b[1] - a[1]) / d, (b[0] - a[0]) / d)
def ribbon(M, width, n=60):
    """a band along a middle line, width(t) = half width. Returns left edge, right edge, middle"""
    R = even(M, n); l, r = [], []
    for i, p in enumerate(R): x, y = side(R, i); b = width(i / (n - 1)); l.append((p[0] + x * b, p[1] + y * b)); r.append((p[0] - x * b, p[1] - y * b))
    return l, r, R


def poly(P, closed=True): return 'M' + 'L'.join(f'{f1(p[0])},{f1(p[1])}' for p in P) + ('Z' if closed else '')
def oval(x, y, a, b, w=0): c, s = math.cos(math.radians(w)), math.sin(math.radians(w)); return poly([(x + a * math.cos(q) * c - b * math.sin(q) * s, y + a * math.cos(q) * s + b * math.sin(q) * c) for q in [math.tau * i / 48 for i in range(48)]])
def limb(M, a, b, n=26): l, r, R = ribbon(M, lambda t: a + (b - a) * t, n); return poly(l + r[::-1])
def finger(M, a, b, n=16):
    """like limb, but with round ends"""
    l, r, R = ribbon(M, lambda t: a + (b - a) * t, n); cap = lambda c, p, w: [(c[0] + math.cos(q) * w, c[1] + math.sin(q) * w) for q in [math.atan2(p[1] - c[1], p[0] - c[0]) - math.pi * i / 7 for i in range(1, 7)]]; return poly(l + cap(R[-1], l[-1], b) + r[::-1] + cap(R[0], r[0], a))
def spiral(x, y, r, turns=1.4, flip=1, n=26): return poly([(x + flip * r * (1 - i / (n + 4)) * math.cos(i * turns * math.tau / n - 1.2), y + r * (1 - i / (n + 4)) * math.sin(i * turns * math.tau / n - 1.2)) for i in range(n)], False)


# ---------------------------------------------------------------- shapes
def shape(d, fill, ink=0, more=''): return f'<path d="{d}" fill="{fill}"' + (f' stroke="{INK}" stroke-width="{ink}" stroke-linejoin="round" stroke-linecap="round"' if ink else '') + f' {more}/>'
def line(d, color=INK, w=3., o=1., more=''): return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{f1(w)}" stroke-linecap="round" stroke-linejoin="round"' + (f' opacity="{o}"' if o < 1 else '') + f' {more}/>'
def cast(parts, fill, ink=3.4):
    """many shapes with ONE shared outline (all lines first, then all fills), so there is never a seam between arm and body"""
    return ''.join(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{2 * ink}" stroke-linejoin="round" stroke-linecap="round"/>' for d in parts) + ''.join(f'<path d="{d}" fill="{fill}"/>' for d in parts)
_n = [0]
def inside(d, inner):
    """draws inner only inside the outline d"""
    _n[0] += 1; i = f'c{_n[0]}'; return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{inner}</g>'
def fresh(): _n[0] = 0                                                # call before every drawing, so the same pose always gives the same text
def group(inner, x=0, y=0, turn=0, scale=1., about=(0, 0), o=1.):
    t = (f'translate({f1(x)},{f1(y)})' if x or y else '') + (f' rotate({turn:.2f},{about[0]},{about[1]})' if turn else '') + (f' scale({scale if isinstance(scale, str) else round(scale, 4)})' if scale != 1 else ''); return f'<g transform="{t}"' + (f' opacity="{o:.2f}"' if o < 1 else '') + f'>{inner}</g>'
def sheet(inner, near=True): return f'<g filter="url(#sheet{"N" if near else "F"})">{inner}</g>'      # paper: light cut edge plus soft shadow


def scales(box, turn, g, dark, light, gold, seed=3, o=.55):
    """rows of soft scales, some lighter, some golden. A repeating pattern, so the browser draws it only once"""
    rnd = random.Random(seed); nx, ny = 9, 12; w, h = 2 * g * nx, g * .92 * ny; F = [[rnd.random() for _ in range(nx)] for _ in range(ny)]; p = ''
    for j in range(-2, ny + 1):
        for i in range(-1, nx + 1):
            x, y, q = 2 * g * i + (g if j % 2 else 0), g * .92 * j, F[j % ny][i % nx]; fu = f' fill="{gold}" fill-opacity=".34"' if q < .06 else f' fill="{light}" fill-opacity=".36"' if q < .25 else f' fill="{dark}" fill-opacity=".20"' if q < .37 else ''
            p += f'<path d="M{f1(x - g)},{f1(y)}Q{f1(x - g * .92)},{f1(y + g * 1.05)} {f1(x)},{f1(y + g * 1.22)}Q{f1(x + g * .92)},{f1(y + g * 1.05)} {f1(x + g)},{f1(y)}"{fu}/>'
    _n[0] += 1; i = f'c{_n[0]}'; x0, y0, x1, y1 = box; return f'<pattern id="{i}" patternUnits="userSpaceOnUse" width="{f1(w)}" height="{h:.2f}" patternTransform="rotate({turn})"><g fill="none" stroke="{dark}" stroke-width="{f1(g * .1)}" stroke-opacity="{o}">{p}</g></pattern><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#{i})"/>'


# ---------------------------------------------------------------- colors, soft edges
def _stops(s): return ''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{q}"/>' for a, c, q in [(tuple(t) + (1,))[:3] for t in s])
def down(i, *s, x2=0, y2=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{_stops(s)}</linearGradient>'
def round_(i, *s, more=''): return f'<radialGradient id="{i}" {more}>{_stops(s)}</radialGradient>'
def blur(i, s): return f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{s}"/></filter>'
def defs(u=1.):
    """shared colors and filters. u = how many drawing units the cut edge is scaled by (bigger for drawings that are shown small)"""
    d = down('tooth', (0, '#fffaf0'), (1, '#ffe2b0')) + down('fin', (0, '#ffb04a'), (.5, '#e0603a'), (1, '#9a2c3a')) + down('belly', (0, '#ffdb9a'), (1, '#d98a52')) + down('horn', (0, '#fff0cc'), (.5, '#e8b878'), (1, '#8a4a3a'), x2=1, y2=0) + down('wood', (0, '#9a5636'), (1, '#4c2434')) + down('foam', (0, '#ffeedd'), (.45, '#e0b4c4'), (1, '#6a5aa6'))
    d += round_('throat', (0, '#3a0c26'), (.6, '#6a1630'), (1, '#8e2438')) + round_('iris', (0, '#fff6b0'), (.5, '#ffcf3e'), (1, '#f07a20')) + round_('glass', (0, '#fffbd8'), (.5, '#ffe08a'), (1, '#ffb23e'), more='cx=".5" cy=".6" r=".7"') + blur('b3', 3 * u) + blur('b8', 8 * u) + blur('b16', 16 * u)
    for n, dy, st, o in (('N', 10 * u, 12 * u, .50), ('F', 5 * u, 7 * u, .34)):
        d += f'<filter color-interpolation-filters="sRGB" id="sheet{n}" x="-12%" y="-12%" width="124%" height="124%"><feGaussianBlur in="SourceAlpha" stdDeviation="{1.5 * u:.2f}"/><feComponentTransfer result="d"><feFuncA type="linear" slope="9" intercept="-.35"/></feComponentTransfer><feFlood flood-color="#ffe6c4" flood-opacity=".85"/><feComposite in2="d" operator="in" result="k"/><feGaussianBlur in="d" stdDeviation="{st:.2f}"/><feOffset dx="{-dy * .5:.2f}" dy="{dy:.2f}" result="b"/><feFlood flood-color="#08061e" flood-opacity="{o}"/><feComposite in2="b" operator="in" result="s"/><feMerge><feMergeNode in="s"/><feMergeNode in="k"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    return d
def own_ids(svg, tag): return re.sub(r'url\(#(\w+)\)', rf'url(#\1{tag})', re.sub(r'id="(\w+)"', rf'id="\1{tag}"', svg))      # many drawings can share one page
