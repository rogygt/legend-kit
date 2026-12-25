"""Voices and mouths. Runs inside Blender:
  blender --background --python voices.py -- stories/my_story.py WORK
Every entry of LINES in the story, (who, text, start), needs a sound file: WORK/voice/01.wav, 02.mp3 and so on, in the order of the list. Missing ones are spoken by the computer's own voice, good enough for timing.
Writes WORK/voice.wav (all lines at their time) and the mouth movement next to the story (my_story.json). Run it again after every change of LINES.
Options: --only-check   prints the lines and their length, writes nothing"""
import sys, os, glob, json, math, wave, shutil, subprocess, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True; import numpy as np
arg = [a for a in sys.argv[sys.argv.index('--') + 1:]]; check = '--only-check' in arg; story, work = [os.path.abspath(a) for a in arg if not a.startswith('--')][:2]; q = importlib.util.spec_from_file_location('story', story); st = importlib.util.module_from_spec(q); q.loader.exec_module(st); V = work + '/voice'; C = work + '/computer_voice'; [os.makedirs(d, exist_ok=True) for d in (V, C)]; R = 48000


def say(text, who, f):
    """the computer's own voice. Different people get a different speed"""
    k = sum(map(ord, who)) % 4
    if sys.platform == 'darwin': a = f[:-4] + '.aiff'; v = getattr(st, 'VOICES', {}).get(who); subprocess.run(['say', *(('-v', v) if v else ()), '-r', str(150 + 14 * k), '-o', a, text], check=True); return a
    if os.name == 'nt': p = "Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate = %d; $s.SetOutputToWaveFile('%s'); $s.Speak('%s'); $s.Dispose()" % (k - 2, f.replace("'", "''"), text.replace("'", "''")); subprocess.run(['powershell', '-NoProfile', '-Command', p], check=True); return f
    e = shutil.which('espeak-ng') or shutil.which('espeak')
    if not e: sys.exit(f'No sound file for "{text}" and no computer voice found. Put your own recording into {V}.')
    subprocess.run([e, '-w', f, '-s', str(140 + 12 * k), text], check=True); return f
def load(f): import aud; s = aud.Sound.file(f); r, c = s.specs; x = s.resample(R, 1).data().astype(np.float32) if r != R else s.data().astype(np.float32); return x.reshape(len(x), -1).mean(1)


y = np.zeros(int((st.LENGTH + 1) * R), np.float32); M = {}; end = 0.
for i, (who, text, start) in enumerate(st.LINES, 1):
    F = [f for f in sorted(glob.glob(f'{V}/{i:02d}.*')) if f.rsplit('.', 1)[1].lower() in ('wav', 'mp3', 'm4a', 'aiff', 'flac', 'ogg')]; own = bool(F); f = F[0] if own else say(text, who, f'{C}/{i:02d}.wav'); x = load(f); e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')); on = np.flatnonzero(e > .02 * e.max()); x = x[on[0]:on[-1] + 1] * (.10 / max(np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2)), 1e-6)); d = len(x) / R
    note = '   OVERLAPS the line before' if start < end - .02 else '   runs past LENGTH' if start + d > st.LENGTH else ''; print(f'{i:02d}  {start:6.2f} to {start + d:6.2f}  {who:9s} {text}{"" if own else "  [computer voice]"}{note}'); end = start + d; a = int(start * R); x = x[:len(y) - a]; y[a:a + len(x)] += x; n = R // 30; v = np.array([np.sqrt(np.mean(x[j:j + n] ** 2)) for j in range(0, max(len(x) - n, 1), n)]); v = np.clip(v / max(np.percentile(v, 93), 1e-6), 0, 1); m = M.setdefault(who, np.zeros(int((st.LENGTH + 1) * 30) + 2)); j = int(round(start * 30)); m[j:j + len(v)] = np.maximum(m[j:j + len(v)], v[:len(m) - j])
if not check:
    with wave.open(work + '/voice.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y / max(np.abs(y).max(), 1e-6) * .9, -1, 1) * 32767).astype('<i2').tobytes())
    json.dump(dict(mouth={k: [round(float(q), 2) for q in v] for k, v in M.items()}), open(os.path.splitext(story)[0] + '.json', 'w')); print('voice:', work + '/voice.wav'); print('mouths:', os.path.splitext(story)[0] + '.json')
