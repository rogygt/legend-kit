"""The press: turns SVG drawings into see-through pictures with the browser that is already on the computer (Chrome, Edge, Chromium or Brave).
Many drawings share one big picture (an atlas), so a whole film needs only a few browser starts. Finished drawings are kept and never drawn twice."""
import os, sys, json, glob, shutil, struct, zlib, hashlib, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from kit import pen
PAGE = 4096


def browser():
    """path of a browser that can draw. Set BROWSER=/path/to/chrome if yours is somewhere else"""
    if os.environ.get('BROWSER'): return os.environ['BROWSER']
    H = os.path.expanduser('~'); P = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge', '/Applications/Chromium.app/Contents/MacOS/Chromium', '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser', H + '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    for v in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
        if os.environ.get(v): P += [os.environ[v] + r'\Google\Chrome\Application\chrome.exe', os.environ[v] + r'\Microsoft\Edge\Application\msedge.exe', os.environ[v] + r'\BraveSoftware\Brave-Browser\Application\brave.exe']
    for p in P:
        if os.path.exists(p): return p
    for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'brave-browser', 'chrome'):
        if shutil.which(n): return shutil.which(n)
    sys.exit('No Chrome, Edge or Chromium found. Install one of them, or set BROWSER=/path/to/it.')


def cut(png, h):
    """keeps only the first h rows of a png. Every row only needs the rows above it, so nothing has to be drawn again"""
    d = open(png, 'rb').read(); i = 8; head = b''; data = b''
    while i < len(d):
        n = struct.unpack('>I', d[i:i + 4])[0]; kind, body = d[i + 4:i + 8], d[i + 8:i + 8 + n]; i += 12 + n
        if kind == b'IHDR': head = body
        elif kind == b'IDAT': data += body
    w, H, bits, color = struct.unpack('>IIBB', head[:10]); row = 1 + (w * {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color] * bits + 7) // 8
    if H <= h or head[12] or color == 3: return
    c = lambda k, b: struct.pack('>I', len(b)) + k + b + struct.pack('>I', zlib.crc32(k + b)); open(png, 'wb').write(d[:8] + c(b'IHDR', struct.pack('>II', w, h) + head[8:]) + c(b'IDAT', zlib.compress(zlib.decompress(data)[:row * h], 3)) + c(b'IEND', b''))
def shoot(html, png, w, h):
    """one picture of a page. Some browsers keep the lowest 87 rows empty for their own window bar, so the page is printed 200 rows higher and cut to size"""
    d = tempfile.mkdtemp(); f = os.path.join(d, 'page.html'); open(f, 'w', encoding='utf8').write(html); t = os.path.join(d, 'out.png'); ok = False
    for mode in ('--headless=new', '--headless'):
        try: subprocess.run([browser(), mode, '--no-sandbox', *(('--use-angle=metal', '--enable-gpu-rasterization', '--ignore-gpu-blocklist') if sys.platform == 'darwin' else ('--disable-gpu',)), '--hide-scrollbars', '--no-first-run', '--default-background-color=00000000', f'--user-data-dir={d}/profile', f'--window-size={w},{h + 200}', '--force-device-scale-factor=1', f'--screenshot={t}', 'file:///' + f.replace(os.sep, '/').lstrip('/')], capture_output=True, timeout=180)
        except subprocess.TimeoutExpired: pass
        if os.path.exists(t): cut(t, h); shutil.move(t, png); ok = True; break
    shutil.rmtree(d, ignore_errors=True)
    if not ok: sys.exit(f'The browser drew nothing for {png}. Try another one with BROWSER=/path/to/it.')


def key(svg, box, px): return hashlib.sha1(f'{box}|{px}|{svg}'.encode()).hexdigest()[:20]
class Press:
    """collects drawings, prints them, remembers where each one is. px = picture dots per drawing unit"""
    def __init__(s, folder, scale=1.): s.dir = folder; s.scale = scale; s.told = False; os.makedirs(folder, exist_ok=True); s.f = folder + '/index.json'; s.at = json.load(open(s.f)) if os.path.exists(s.f) else {}; s.new = {}
    def add(s, svg, box, px=1.):
        if px * s.scale > 4000 / max(box[2:]) and not s.told: s.told = True; print(f'note: a drawing with the box {box} is too big for {px} dots per unit, it is printed a little softer. A smaller box makes it sharp again.', flush=True)
        px = round(min(px * s.scale, 4000 / box[2], 4000 / box[3]), 3); k = key(svg, box, px)
        if k not in s.at and k not in s.new: s.new[k] = (svg, box, px)
        return k
    def run(s, jobs=5):
        """prints everything new. Drawings of one size go on the same page"""
        G = {}
        for k, (svg, box, px) in s.new.items(): G.setdefault((round(box[2] * px), round(box[3] * px), px), []).append(k)
        T = []; n0 = len(glob.glob(s.dir + '/*.png')); s.old = n0
        for (w, h, px), K in G.items():
            if w > PAGE or h > PAGE: sys.exit(f'A drawing is {w} x {h} dots, the limit is {PAGE}. Use a smaller px.')
            nx, ny = max(PAGE // (w + 4), 1), max(PAGE // (h + 4), 1)
            for i in range(0, len(K), nx * ny): T.append((K[i:i + nx * ny], w, h, px, nx, min(ny, -(-len(K[i:i + nx * ny]) // nx))))
        def one(a):
            n, (K, w, h, px, nx, ny) = a; W, H = min(nx, len(K)) * (w + 4), ny * (h + 4); c = ''; name = f'{K[0]}.png'
            for i, k in enumerate(K): svg, b, _ = s.new[k]; x, y = (i % nx) * (w + 4), i // nx * (h + 4); c += pen.own_ids(f'<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:{x}px;top:{y}px;overflow:hidden" viewBox="{b[0]} {b[1]} {b[2]} {b[3]}" width="{w}" height="{h}"><defs>{pen.defs()}</defs>{svg}</svg>', f'_{i}')
            shoot(f'<!doctype html><meta charset="utf8"><body style="margin:0;background:transparent;overflow:hidden">{c}</body>', f'{s.dir}/{name}', W, H)
            return {k: (name, W, H, (i % nx) * (w + 4), i // nx * (h + 4), w, h) for i, k in enumerate(K)}
        with ThreadPoolExecutor(jobs) as p:
            for r in p.map(one, enumerate(T)): s.at.update(r)
        json.dump(s.at, open(s.f, 'w')); n = len(s.new); s.new = {}; return n, len(T)
