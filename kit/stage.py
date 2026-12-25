"""The stage: puts flat paper drawings into real depth in Blender and films them.
A story draws every picture from scratch: for each moment t it says what stands where. Whatever is not drawn in a moment is not there.
x goes right, y goes away from the camera, z goes up. 1 = one meter = 100 drawing units. The sea is at z = 0.
Backstage has the same commands, but only collects the drawings, so they can be printed before filming."""
import math, functools, inspect
from kit import pen, world
from kit.pen import clamp, ease, lerp, ramp


@functools.lru_cache(None)
def _piece(name, args):
    k = name.rstrip('0123456789'); f = getattr(world, k); n = name[len(k):]; svg = f(*(int(n),) if n else (), **dict(args)); return svg
def art(name, **kw):
    """a piece of scenery by name, for example art('wave3') or art('cloud1', color='#222'). Returns (svg, box, dots, tile)"""
    pen.fresh(); return _piece(name, tuple(sorted(kw.items()))), world.BOX[name], world.DOTS[name], world.TILE[name]


def _wrap(v, tile): return (v + tile / 2) % tile - tile / 2
class Backstage:
    """collects drawings only"""
    filming = False; glowing, corners, tall = .55, .46, False                      # soft glow over the whole picture and darker corners. Made for night, take .15 and .2 for daylight. tall: the picture is upright
    def __init__(s, press, mouth=None, fps=30): s.press = press; s.mouth = mouth or {}; s.fps = fps
    def _key(s, a): return s.press.add(a[0], a[1], a[2] if len(a) > 2 else 1.)
    def draw(s, name, what, *a, **k): s._key(art(what) if isinstance(what, str) else what)
    def strip(s, name, what, *a, **k): s._key(art(what) if isinstance(what, str) else what)
    def motes(s, *a, **k): s._key(art('spark'))
    def glow(s, name, *a, color='#ffc15a', **k): s._key(art('glow', color=color))
    def rays(s, *a, **k): s._key(art('ray'))
    def bar(s, *a, **k): pass
    light = camera = fade = bar
    def talk(s, who, t):
        """how loud a voice is right now, 0 to 1. Drives the mouths"""
        M = s.mouth.get(who, []); i = int(t * 30); return clamp(M[i]) if 0 <= i < len(M) else 0.
    def sea(s, t, tint=0., rows=(0, 1, 2, 3, 4), at=0., front=(5,), extra=(), swing=0.):
        """the night sea. Rows slide and bob like in a paper theater. at: x of the middle   extra: distances y of more rows, for example right in front of something that comes out of the water   swing: see night"""
        for i, y in enumerate(extra): s.draw(f'wave_x{i}', 'wave3', (at + .7 * math.sin(.5 * t + 2.2 * i + 1), y, -.06 + .07 * math.sin(.9 * t + i)), size=.92, repeat=5)
        for k in rows + tuple(front):
            y, z, q = ((30, .15, 2.), (21, .05, 1.6), (13, 0, 1.3), (6, 0, 1.), (-.75, -.22, .8), (-4.6, -1.0, .9))[k]; X = at * (1 - .9 * (k < 1)) + _wrap(swing * (y - 5), 16 * q); s.draw(f'wave{k}', f'wave{k}', (X + (.9 - .1 * k) * math.sin(.45 * t + 1.7 * k) * (1 if k % 2 else -1), y, z + .07 * math.sin(.9 * t + 1.3 * k)), size=q, repeat=(8, 6, 5, 5, 5, 4)[k])
    def night(s, t, moon=1., moon_at=(0, 9.), moon_size=2.4, sky={}, at=0., clouds=1., hills=True, glitter=None, moon_y=62, swing=0.):
        """sky, moon with its light, drifting clouds, hills   swing: let it run from about -1.5 to 0 (in sea too) while something at y = 5 turns, and it looks as if the camera circled around that thing"""
        s.draw('sky', art('sky', **sky), (at, 92, -10), size=8.8, anchor=(1200, 1350), stretch=(1., .8)); mx, mz = moon_at; mx += swing * (moon_y - 5)
        if moon > .01: s.glow('moonglow', (at + mx, moon_y + 1, mz), 3.2 * 3 * moon_size, .75 * moon); s.draw('moon', 'moon', (at + mx, moon_y, mz), size=moon_size, alpha=moon)
        if clouds:
            for i, (k, x, z, y, q, c) in enumerate(((0, -34, 15, 70, 3.2, '#352a6c'), (2, 22, 19, 72, 3., '#31286a'), (1, -20, 6.4, 54, 2.6, '#4a3676'), (3, 26, 8.6, 52, 3.2, '#443276'), (2, -52, 9, 58, 2.6, '#3c2f72'), (1, 44, 4.6, 50, 2.4, '#523a7c'))): s.draw(f'cloud_{i}', art(f'cloud{k}', color=c), (at + _wrap(x + .22 * t * (1 + i % 3) * (1 if i % 2 else -1) + swing * (y - 5), 170), y, z), size=q, alpha=clouds)
        if hills: s.draw('hills0', 'hills0', (at + _wrap(swing * 41, 50.4), 46, -.8), size=2.1, anchor=(1200, 470), repeat=4); s.draw('hills1', 'hills1', (at + 7 + _wrap(swing * 34, 36), 39, -1.), size=1.5, anchor=(1200, 470), repeat=6)
        g = moon if glitter is None else glitter
        if g > .02:
            for i, (y, q) in enumerate(((29.7, 1.6), (20.7, 1.3), (12.7, 1.), (5.7, .8))): s.draw(f'glitter{i}', art('glitter', seed=1 + (i + int(t * 5)) % 4), (at + mx * (.55 - .1 * i) + .3 * math.sin(t + i), y, .02 - .1 * i), size=q * moon_size / 2.4, add=1, alpha=.55 * g)


def _lin(c):
    if isinstance(c, str): c = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1.,)


class Stage(Backstage):
    """the real thing, runs inside Blender"""
    filming = True
    def __init__(s, press, folder, width=1920, height=1080, samples=16, mouth=None, fps=30):
        import bpy, numpy as np; from mathutils import Vector, Matrix
        global B, N, V_, M_; B, N, V_, M_ = bpy, np, Vector, Matrix; super().__init__(press, mouth, fps); s.dir = folder; s.mats = {}; s.obs = {}; s.seen = set(); s.meshes = {}; s.used = {}; s.dark = 1.
        for o in list(B.data.objects): B.data.objects.remove(o)
        c = s.sc = B.context.scene; r = c.render; r.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [i.identifier for i in type(r).bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'; r.resolution_x, r.resolution_y, r.resolution_percentage = width, height, 100; r.film_transparent = False; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.compression = 10
        c.view_settings.view_transform = 'Standard'; c.view_settings.look = 'None'; c.eevee.taa_render_samples = samples
        try: c.eevee.use_shadows = False
        except Exception: pass
        w = B.data.worlds.new('Night'); c.world = w; w.use_nodes = True; s.back = w.node_tree.nodes['Background']; s.back.inputs[0].default_value = _lin('#0c1036')
        d = B.data.cameras.new('Camera'); s.cam = B.data.objects.new('Camera', d); c.collection.objects.link(s.cam); c.camera = s.cam; d.clip_end = 400; d.clip_start = .05; s._light_group()

    # ------------------------------------------------------------ light: one shared node group colors every sheet
    def _light_group(s):
        g = s.group = B.data.node_groups.new('Lamplight', 'ShaderNodeTree'); g.interface.new_socket('Color', in_out='INPUT', socket_type='NodeSocketColor'); g.interface.new_socket('Color', in_out='OUTPUT', socket_type='NodeSocketColor'); n, l = g.nodes, g.links; I, O = n.new('NodeGroupInput'), n.new('NodeGroupOutput'); geo = n.new('ShaderNodeNewGeometry')
        a = s.ambient = n.new('ShaderNodeRGB'); total = a.outputs[0]; s.lamps = []
        for k in range(3):
            p = n.new('ShaderNodeCombineXYZ'); d = n.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; l.new(geo.outputs['Position'], d.inputs[0]); l.new(p.outputs[0], d.inputs[1]); q = n.new('ShaderNodeMath'); q.operation = 'DIVIDE'; l.new(d.outputs['Value'], q.inputs[0]); sq = n.new('ShaderNodeMath'); sq.operation = 'MULTIPLY_ADD'; l.new(q.outputs[0], sq.inputs[0]); l.new(q.outputs[0], sq.inputs[1]); sq.inputs[2].default_value = 1.; f = n.new('ShaderNodeMath'); f.operation = 'POWER'; l.new(sq.outputs[0], f.inputs[0]); f.inputs[1].default_value = -1.5
            c = n.new('ShaderNodeRGB'); m = n.new('ShaderNodeVectorMath'); m.operation = 'SCALE'; l.new(c.outputs[0], m.inputs[0]); l.new(f.outputs[0], m.inputs['Scale']); z = n.new('ShaderNodeVectorMath'); z.operation = 'ADD'; l.new(total, z.inputs[0]); l.new(m.outputs[0], z.inputs[1]); total = z.outputs[0]; s.lamps.append((p, q, c))
        x = n.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; l.new(I.outputs[0], x.inputs[0]); l.new(total, x.inputs[1]); l.new(x.outputs[0], O.inputs[0])
    def light(s, ambient=(1, 1, 1), *lamps):
        """ambient color (1, 1, 1 = as drawn) and up to three lamps: ((x, y, z), '#color', strength, radius in meters)"""
        s.ambient.outputs[0].default_value = (*ambient, 1)
        for i, (p, q, c) in enumerate(s.lamps):
            on = i < len(lamps); pos, col, k, r = lamps[i] if on else ((0, 0, 0), '#000000', 0, 1)
            for j in range(3): p.inputs[j].default_value = pos[j]
            q.inputs[1].default_value = max(r, .01); c.outputs[0].default_value = tuple(v * k for v in _lin(col)[:3]) + (1,)

    # ------------------------------------------------------------ materials
    def _image(s, file, repeat=False): i = B.data.images.load(f'{s.dir}/{file}', check_existing=True); return i
    def _mat(s, page, add=0, solid=False, glow=0.):
        k = (page, bool(add), solid)
        if k in s.mats: return s.mats[k]
        m = B.data.materials.new('-'.join(map(str, k))); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); o = n.new('ShaderNodeOutputMaterial'); t = n.new('ShaderNodeTexImage'); t.image = s._image(page); t.extension = 'CLIP'; e = n.new('ShaderNodeEmission'); info = n.new('ShaderNodeObjectInfo'); al = n.new('ShaderNodeMath'); al.operation = 'MULTIPLY'; l.new(t.outputs[1], al.inputs[0]); l.new(info.outputs['Alpha'], al.inputs[1])
        if add: tr = n.new('ShaderNodeBsdfTransparent'); q = n.new('ShaderNodeAddShader'); l.new(t.outputs[0], e.inputs[0]); l.new(al.outputs[0], e.inputs[1]); l.new(tr.outputs[0], q.inputs[0]); l.new(e.outputs[0], q.inputs[1]); l.new(q.outputs[0], o.inputs[0])
        else:
            g = n.new('ShaderNodeGroup'); g.node_tree = s.group; b = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; l.new(b.outputs['Backfacing'], x.inputs[0]); l.new(t.outputs[0], x.inputs[6]); u = n.new('ShaderNodeUVMap'); u.uv_map = 'Paper'; r = n.new('ShaderNodeTexImage'); r.image = s._image(s.paper_page); r.extension = 'REPEAT'; l.new(u.outputs[0], r.inputs[0]); l.new(r.outputs[0], x.inputs[7]); l.new(x.outputs[2], g.inputs[0])
            sc = n.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; l.new(g.outputs[0], sc.inputs[0]); sep = n.new('ShaderNodeSeparateColor'); l.new(info.outputs['Color'], sep.inputs[0]); l.new(sep.outputs[0], sc.inputs['Scale']); l.new(sc.outputs[0], e.inputs[0])
            tr = n.new('ShaderNodeBsdfTransparent'); q = n.new('ShaderNodeMixShader'); l.new(al.outputs[0], q.inputs[0]); l.new(tr.outputs[0], q.inputs[1]); l.new(e.outputs[0], q.inputs[2]); l.new(q.outputs[0], o.inputs[0])
        m.surface_render_method = 'DITHERED' if solid else 'BLENDED'; m.use_transparency_overlap = True; s.mats[k] = m; return m
    def _plain(s, color):
        k = ('plain', color)
        if k not in s.mats:
            m = B.data.materials.new(color); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); o = n.new('ShaderNodeOutputMaterial'); e = n.new('ShaderNodeEmission'); g = n.new('ShaderNodeGroup'); g.node_tree = s.group; g.inputs[0].default_value = _lin(color); l.new(g.outputs[0], e.inputs[0]); l.new(e.outputs[0], o.inputs[0]); s.mats[k] = m
        return s.mats[k]
    def _mesh(s, name, V, F, UV, mats, idx=None, paper=None):
        o = s.obs.get(name); me = B.data.meshes.new(name); me.from_pydata(N.asarray(V, float).tolist(), [], F)
        for m in mats: me.materials.append(m)
        if idx is not None: me.polygons.foreach_set('material_index', N.asarray(idx, N.int32))
        vi = N.zeros(len(me.loops), N.int32); me.loops.foreach_get('vertex_index', vi)
        for nm, uv in (('Art', UV), ('Paper', paper)):
            if uv is not None: la = me.uv_layers.new(name=nm); la.data.foreach_set('uv', N.asarray(uv, N.float32)[vi].ravel())
        if 'Art' in me.uv_layers: me.uv_layers['Art'].active_render = True
        if o is None: o = B.data.objects.new(name, me); s.sc.collection.objects.link(o); s.obs[name] = o
        else: a = o.data; o.data = me; B.data.meshes.remove(a)
        return o
    def _cell(s, k):
        """where a printed drawing sits on its page: (page, u0, v0, u1, v1)"""
        f, W, H, x, y, w, h = s.press.at[k]; e = .5; return f, (x + e) / W, 1 - (y + h - e) / H, (x + w - e) / W, 1 - (y + e) / H
    def begin(s): s.seen = set(); s.tick = getattr(s, 'tick', 0) + 1
    def end(s):
        for n, o in s.obs.items(): o.hide_render = n not in s.seen
        s._forget()
    def _forget(s, keep=24):
        """a page of drawings needs about 64 MB of memory, a long film has hundreds. Only the ones used last stay open, otherwise the computer runs out of memory"""
        for n in s.seen:
            for m in s.obs[n].data.materials: s.used[m.name] = s.tick
        old = sorted((q for q in s.mats if q[0] != 'plain'), key=lambda q: s.used.get(s.mats[q].name, 0))
        for q in old[:max(len(old) - keep, 0)]:
            if s.used.get(s.mats[q].name, 0) == s.tick: continue
            m = s.mats.pop(q); s.used.pop(m.name, None)
            for n in [n for n, o in s.obs.items() if any(x == m for x in o.data.materials)]: o = s.obs.pop(n); s.meshes.pop(n, None); d = o.data; B.data.objects.remove(o); B.data.meshes.remove(d)
            B.data.materials.remove(m); i = B.data.images.get(q[0])
            if i and i.name != s.paper_page and not any(k[0] == q[0] for k in s.mats): B.data.images.remove(i)
    @functools.cached_property
    def paper_page(s): return 'paper.png'

    # ------------------------------------------------------------ commands
    def draw(s, name, what, at=(0, 0, 0), size=1., turn=0., roll=0., tip=0., flip=False, anchor=None, alpha=1., add=0, repeat=1, stretch=(1., 1.), shade=1., solid=False):
        """puts a drawing on the stage. anchor: the point of the drawing that sits at `at` (default 0, 0, for tiles the middle of the top edge)
        turn: around the upright axis, roll: like a clock hand, tip: forward, in degrees   flip: mirrored   repeat: tiles side by side   add 1: light instead of paper   shade: darker or brighter   solid: for floors and walls that other sheets stand on"""
        a = art(what) if isinstance(what, str) else what; k = s._key(a); f, u0, v0, u1, v1 = s._cell(k); b = a[1]; tile = a[3] if len(a) > 3 else None; ax, ay = anchor or ((tile / 2, 0) if tile else (0, 0)); q = .01; sig = (k, anchor, repeat, bool(add), solid); o = s.obs.get(name)
        if o is None or s.meshes.get(name) != sig:
            V, F, U, P = [], [], [], []
            if tile: W = u1 - u0; ua, ub = u0 + W * (-b[0]) / b[2], u0 + W * (tile - b[0]) / b[2]; X = [((i - (repeat - 1) / 2) * tile, tile, ua, ub) for i in range(repeat)]
            else: X = [(b[0], b[2], u0, u1)]
            for x, w, ua, ub in X:
                i = len(V); x0, x1, z0, z1 = (x - ax) * q, (x + w - ax) * q, (ay - b[1] - b[3]) * q, (ay - b[1]) * q; V += [(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)]; F.append((i, i + 1, i + 2, i + 3)); U += [(ua, v0), (ub, v0), (ub, v1), (ua, v1)]; P += [(c[0] / 3.2, c[2] / 3.2) for c in V[-4:]]
            o = s._mesh(name, V, F, U, [s._mat(f, add, solid)], paper=P); s.meshes[name] = sig
        o.matrix_world = M_.Translation(at) @ M_.Rotation(math.radians(turn), 4, 'Z') @ M_.Rotation(math.radians(tip), 4, 'X') @ M_.Rotation(math.radians(roll), 4, 'Y') @ M_.Diagonal((size * stretch[0] * (-1 if flip else 1), 1, size * stretch[1], 1)); o.color = (shade, shade, shade, alpha); s.seen.add(name); return o
    def strip(s, name, what, P, side, width, tile=2.6, phase=0., solid=True, rim='#ffe6c4', thick=.035, part=None, shade=1., alpha=1.):
        """a long flat band, like the serpent's body. P: points of the middle line in meters, side: one direction (or one per point) to its upper edge, width: total width (number or one per point)
        tile: meters after which the skin repeats   rim: color of the cut edge, seen when it turns its side to us"""
        a = art(what) if isinstance(what, str) else what; f, u0, v0, u1, v1 = s._cell(s._key(a)); b, T = a[1], a[3]; P = N.asarray(P, float); L = N.concatenate([[0], N.cumsum(N.linalg.norm(N.diff(P, axis=0), axis=1))]); sd = N.broadcast_to(N.asarray(side, float), P.shape); wd = N.broadcast_to(N.asarray(width, float), (len(P),))
        g = N.linspace(0, L[-1], max(len(P) * 2, 60)); ph = phase % 1.; cuts = [(c - ph) * tile for c in range(1, int(L[-1] / tile + ph) + 1)]; g = N.unique(N.concatenate([g, cuts])); g = g[N.concatenate([[True], N.diff(g) > 1e-4])]; I = lambda A: N.stack([N.interp(g, L, A[:, i]) for i in range(3)], 1); C, S_, W = I(P), I(sd), N.interp(g, L, wd); S_ /= N.linalg.norm(S_, axis=1)[:, None]; t = N.gradient(C, axis=0); nn = N.cross(t, S_); nn /= N.maximum(N.linalg.norm(nn, axis=1)[:, None], 1e-9)
        top, bot = (100 - b[1]) / b[3], (520 - b[1]) / b[3]; full = 1 / (bot - top); H1 = C + S_ * (W * (.5 + top * full))[:, None]; H0 = C - S_ * (W * (.5 + (1 - bot) * full))[:, None]; V, F, U, X, Q = [], [], [], [], []; pos = g / tile + ph
        for i in range(len(g) - 1):
            c = math.floor((pos[i] + pos[i + 1]) / 2); ua, ub = (u0 + (u1 - u0) * (((p - c) * T - b[0]) / b[2]) for p in (pos[i], pos[i + 1])); k = len(V); V += [H0[i], H0[i + 1], H1[i + 1], H1[i]]; F.append((k, k + 1, k + 2, k + 3)); U += [(ua, v0), (ub, v0), (ub, v1), (ua, v1)]; X.append(0); Q += [(-g[i] / 3.2, 0), (-g[i + 1] / 3.2, 0), (-g[i + 1] / 3.2, W[i + 1] / 3.2), (-g[i] / 3.2, W[i] / 3.2)]
        for A in (C + S_ * (W * .5)[:, None], C - S_ * (W * .5)[:, None]):
            k = len(V); V += list(A + nn * thick) + list(A - nn * thick); n = len(g); F += [(k + i, k + i + 1, k + n + i + 1, k + n + i) for i in range(n - 1)]; U += [(0, 0)] * (2 * n); Q += [(0, 0)] * (2 * n); X += [1] * (n - 1)
        m = N.mean(C, axis=0); o = s._mesh(name, N.asarray(V) - m, F, U, [s._mat(f, 0, solid), s._plain(rim)], X, Q); o.location = m; o.color = (shade, shade, shade, alpha); s.seen.add(name); s.meshes.pop(name, None); return o
    def bar(s, name, a, b, thick=.04, color='#ffe6c4'):
        """a thin line of paper seen from its edge"""
        a, b = V_(a), V_(b); d = (b - a).normalized(); x = d.cross(V_((0, 1, 0))).normalized() * thick; y = V_((0, thick, 0)); s._mesh(name, [a - x - y, a + x - y, a + x + y, a - x + y, b - x - y, b + x - y, b + x + y, b - x + y], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], None, [s._plain(color)]); s.seen.add(name); s.meshes.pop(name, None)
    def glow(s, name, at, size, strength=1., color='#ffc15a'):
        """soft light around a lamp, always faces the camera. size = width in meters"""
        o = s.draw(name, art('glow', color=color), at, size=size / 5.12, add=1, alpha=strength); s._face(o)
    def rays(s, name, at, length, strength=.5, n=9, t=0., spread=360., start=0.):
        for i in range(n): s.draw(f'{name}{i}', 'ray', at, size=length / 5.12, roll=start + spread * i / n + 4 * math.sin(.4 * t + i * 2.1), add=1, alpha=strength * (.55 + .45 * math.sin(.9 * t + i * 1.7)), stretch=(.8 + .5 * ((i * 37) % 10) / 10, 1.))
    def _face(s, o): m = s.cam.matrix_world.to_3x3(); q = o.matrix_world.to_scale(); o.matrix_world = M_.Translation(o.matrix_world.translation) @ (m @ M_.Rotation(-math.pi / 2, 3, 'X')).to_4x4() @ M_.Diagonal((q.x, 1, q.z, 1))
    def motes(s, name, t, n=60, box=((-9, 9), (-6, 12), (.2, 7)), size=.05, seed=1, drift=(.10, 0, .16), strength=1.):
        """floating sparks. They wrap around inside the box"""
        r = N.random.default_rng(seed); lo, hi = N.array([b[0] for b in box]), N.array([b[1] for b in box]); p = r.uniform(0, 1, (n, 3)); ph = r.uniform(0, 6.28, n); C = lo + (p * (hi - lo) + N.array(drift) * t * r.uniform(.4, 1.5, (n, 1))) % (hi - lo) + N.stack([.25 * N.sin(.7 * t + ph), 0 * ph, .12 * N.sin(1.1 * t + 2 * ph)], 1); z = size * r.uniform(.4, 1.8, n) * (.55 + .45 * N.sin(2.2 * t + ph * 3)); m = s.cam.matrix_world.to_3x3(); X, Y = N.array(m.col[0]), N.array(m.col[1]); f, u0, v0, u1, v1 = s._cell(s._key(art('spark'))); V, F, U = [], [], []
        for i in range(n): a, b = X * z[i] * 3, Y * z[i] * 3; k = len(V); V += [C[i] - a - b, C[i] + a - b, C[i] + a + b, C[i] - a + b]; F.append((k, k + 1, k + 2, k + 3)); U += [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        c = N.mean(C, axis=0); o = s._mesh(name, N.asarray(V) - c, F, U, [s._mat(f, 1)]); o.location = c; o.color = (1, 1, 1, strength); s.seen.add(name); s.meshes.pop(name, None)
    def camera(s, at, look, lens=35., roll=0.):
        """call this first in every shot. The camera should never stand still"""
        a, b = V_(at), V_(look); s.cam.data.lens = lens; s.cam.matrix_world = M_.Translation(a) @ ((b - a).to_track_quat('-Z', 'Y').to_matrix().to_4x4()) @ M_.Rotation(math.radians(roll), 4, 'Z')
    def fade(s, k): s.dark = clamp(k)
    def shoot(s, file):
        """renders the picture and gives it a soft glow, darker corners and a little grain"""
        s.end(); s.sc.render.filepath = file; B.ops.render.render(write_still=True); i = B.data.images.load(file, check_existing=False); w, h = i.size; a = N.empty(w * h * 4, N.float32); i.pixels.foreach_get(a); a = a.reshape(h, w, 4); c = a[..., :3]; q = max(w // 240, 1); H, W = h // q, w // q; m = c[:H * q, :W * q].reshape(H, q, W, q, 3).mean((1, 3)); lum = m.max(2, keepdims=True); m = m * N.clip((lum - .62) / .3, 0, 1); g = 0
        for r, k in ((2, .5), (6, .5)):
            z = m
            for _ in range(2): z = _blur(z, r)
            g = g + k * z
        yy, xx = N.linspace(0, H - 1, h), N.linspace(0, W - 1, w); y0, x0 = yy.astype(int), xx.astype(int); y1, x1 = N.minimum(y0 + 1, H - 1), N.minimum(x0 + 1, W - 1); fy, fx = (yy - y0)[:, None, None], (xx - x0)[None, :, None]; G = (g[y0][:, x0] * (1 - fx) + g[y0][:, x1] * fx) * (1 - fy) + (g[y1][:, x0] * (1 - fx) + g[y1][:, x1] * fx) * fy
        Y, X = N.mgrid[0:h, 0:w].astype(N.float32); r = N.hypot((X / w - .5) * 1.05, Y / h - .5); v = (1 - s.corners * N.clip((r - .36) / .42, 0, 1) ** 1.5)[..., None]; c = 1 - (1 - N.clip(c, 0, 1)) * (1 - N.clip(s.glowing * G, 0, 1)); c = c * v * s.dark; c += N.random.default_rng(int(abs(s.cam.location.x) * 1e4) % 9973).normal(0, .0055, (h, w, 1)).astype(N.float32) * (s.dark > .02); a[..., :3] = N.clip(c, 0, 1); a[..., 3] = 1; i.pixels.foreach_set(a.ravel()); i.file_format = 'PNG'; i.filepath_raw = file; i.save(); B.data.images.remove(i)
def _blur(a, r):
    for ax in (0, 1): p = N.pad(a, [(r + 1, r) if k == ax else (0, 0) for k in range(3)], 'edge'); c = N.cumsum(p, axis=ax); n = a.shape[ax]; a = (N.take(c, range(2 * r + 1, n + 2 * r + 1), ax) - N.take(c, range(0, n), ax)) / (2 * r + 1)
    return a
