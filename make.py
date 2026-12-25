"""Films a story. Runs inside Blender, needs only Blender and a browser (Chrome, Edge or Chromium):
  blender --background --python make.py -- stories/hungry_serpent.py WORK --at 2,7,12          a few pictures on one sheet (WORK/sheet.png)
  blender --background --python make.py -- stories/hungry_serpent.py WORK --width 960 --step 2     quick preview, every second picture
  blender --background --python make.py -- stories/hungry_serpent.py WORK --width 1920             the film (WORK/film.mp4)
Options: --from 10 --to 20 (seconds), --width 1080 --height 1920 (upright, for Shorts), --jobs 4 (Blenders side by side), --music song.mp3 --music-volume 0.35, --fps 30
Voices: run voices.py first. It writes WORK/voice.wav, which is used here by itself (or give another file with --sound)."""
import sys, os, json, glob, time, math, subprocess, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import argparse; from kit.press import Press, shoot; from kit.stage import Stage, Backstage, art
p = argparse.ArgumentParser(); A = p.add_argument; A('story'); A('work'); A('--width', type=int, default=1280); A('--height', type=int); A('--fps', type=int, default=30); A('--step', type=int, default=1); A('--at'); A('--from', dest='a', type=float, default=0.); A('--to', dest='b', type=float); A('--jobs', type=int, default=4); A('--sound'); A('--music'); A('--music-volume', type=float, default=.35); A('--samples', type=int, default=12); A('--worker'); A('--only', choices=('film', 'pictures', 'video'), default='film')
o = p.parse_args(sys.argv[sys.argv.index('--') + 1:]); W = o.width; H = o.height or W * 9 // 16 // 2 * 2; story = os.path.abspath(o.story); work = os.path.abspath(o.work); os.makedirs(work + '/frames', exist_ok=True)
q = importlib.util.spec_from_file_location('story', story); st = importlib.util.module_from_spec(q); q.loader.exec_module(st); J = os.path.splitext(story)[0] + '.json'; mouth = json.load(open(J)).get('mouth', {}) if os.path.exists(J) else {}; o.sound = o.sound or (work + '/voice.wav' if os.path.exists(work + '/voice.wav') else None)
end = min(o.b or st.LENGTH, st.LENGTH); F = [round(float(x) * o.fps) for x in o.at.split(',')] if o.at else list(range(round(o.a * o.fps), round(end * o.fps), o.step)); name = lambda f: f'{work}/{"at" if o.at else "frames"}/{f:05d}.png'
def film(S, L):
    S.tall = H > W
    for n, f in enumerate(L): S.begin() if S.filming else None; st.frame(S, f / o.fps + 1e-4); (S.shoot(name(f)), print('picture', f, flush=True)) if S.filming else None
if o.worker:
    i, n = map(int, o.worker.split('/')); film(Stage(Press(work + '/art', max(W, H) / 1920), work + '/art', W, H, o.samples, mouth, o.fps), F[i::n]); sys.exit()
t0 = time.time(); P = Press(work + '/art', max(W, H) / 1920); os.makedirs(os.path.dirname(name(0)), exist_ok=True)
if not os.path.exists(work + '/art/paper.png'): a = art('paper'); shoot(f'<!doctype html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">{a[0]}</svg></body>', work + '/art/paper.png', 1024, 1024)
if o.only != 'video':
    film(Backstage(P, mouth, o.fps), F); n, pages = P.run(); print(f'{n} new drawings on {pages} pages, {time.time() - t0:.0f} s', flush=True); import bpy
    for f in F:
        if os.path.exists(name(f)): os.remove(name(f))
    jobs = max(1, min(o.jobs, len(F))); L = [open(f'{work}/log{i}.txt', 'w') for i in range(jobs)]; R = [subprocess.Popen([bpy.app.binary_path, '--background', '--factory-startup', '--python', os.path.abspath(__file__), '--', *sys.argv[sys.argv.index('--') + 1:], '--worker', f'{i}/{jobs}'], stdout=L[i], stderr=subprocess.STDOUT) for i in range(jobs)]; [r.wait() for r in R]; miss = [f for f in F if not os.path.exists(name(f))]
    for l in L: l.close()
    if miss: print(f'{len(miss)} pictures are missing. The reason is in {work}/log0.txt to log{jobs - 1}.txt'); [print(x.rstrip()) for i in range(jobs) for x in open(f'{work}/log{i}.txt') if 'Error' in x or 'line ' in x and 'File' in x][:20]; sys.exit(1)
    print(f'{len(F)} pictures, {time.time() - t0:.0f} s', flush=True)
if o.at:
    n = min(len(F), 4); w = 640; h = w * H // W; shoot('<!doctype html><body style="margin:0;background:#111;font:bold 26px sans-serif;color:#fff">' + ''.join(f'<div style="position:absolute;left:{i % n * w}px;top:{i // n * h}px"><img src="file://{name(f)}" width="{w}" height="{h}"><span style="position:absolute;left:10px;top:6px;text-shadow:0 0 6px #000">{f / o.fps:.1f}</span></div>' for i, f in enumerate(F)) + '</body>', work + '/sheet.png', n * w, -(-len(F) // n) * h); print('sheet:', work + '/sheet.png')
elif o.only != 'pictures': import kit.reel as reel; reel.make([name(f) for f in F], work + '/film.mp4', W, H, o.fps / o.step, o.sound, F[0] / o.fps, o.music, o.music_volume); print('film:', work + '/film.mp4', f'{time.time() - t0:.0f} s')
