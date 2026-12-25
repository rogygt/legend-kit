"""Shows single drawings big on one sheet, before they go into a story. Look at every new character this way first.
  BLENDER --background --factory-startup --python look.py -- OUT.png "fisher(smile=1)|FISHER_BOX|2" "turtle()|TURTLE_BOX|.5" ...
Each part: the drawing | its box | dots per unit. Everything from kit/ is known. Add --story stories/my_story.py to use drawings from your own story file."""
import sys, os, glob, importlib, importlib.util; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
from kit import pen, press
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; N = {}
for f in sorted(glob.glob(HERE + '/kit/*.py')):
    n = os.path.basename(f)[:-3]
    if n not in ('__init__', 'reel', 'press', 'stage'): N.update(vars(importlib.import_module('kit.' + n)))
if '--story' in a: i = a.index('--story'); q = importlib.util.spec_from_file_location('story', a[i + 1]); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); N.update(vars(m)); del a[i:i + 2]
c = ''; x = y = row = W = 0
for i, e in enumerate(a[1:]):
    q, box, *k = e.split('|'); b = eval(box, N); k = float(k[0]) if k else 1.; w, h = round(b[2] * k), round(b[3] * k); svg = eval(q, N); svg = svg[0] if isinstance(svg, tuple) else svg
    if x and x + w > 2400: x = 0; y += row; row = 0
    c += pen.own_ids(f'<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:{x}px;top:{y}px" viewBox="{b[0]} {b[1]} {b[2]} {b[3]}" width="{w}" height="{h}"><defs>{pen.defs()}</defs>{svg}</svg>', f'_{i}'); x += w; W = max(W, x); row = max(row, h)
press.shoot(f'<!doctype html><meta charset="utf8"><body style="margin:0;background:#5c6bb0;overflow:hidden">{c}</body>', os.path.abspath(a[0]), W, y + row); print('sheet:', os.path.abspath(a[0]), W, 'x', y + row)
