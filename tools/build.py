#!/usr/bin/env python3
"""Genera vídeos cortos (1080x1920) a partir de un guion en JSON.

Uso:  python3 build.py specs/semana.json [id1 id2 ...]   -> out/<id>.mp4

Formato del guion (lista de vídeos):
  {"id": "c01_correos", "badge": "¿ESTAFA O REAL? #1", "color": "#3a0d14",
   "say": [
     {"text": "Te llega este SMS.", "scene": {"type": "msg", "from": "Correos", "text": "..."}},
     {"pause": 3, "scene": {"type": "poll"}},               # silencio con cuenta atrás
     {"text": "Es una estafa.", "scene": {"type": "verdict", "word": "ESTAFA"}},
     ...]}
Cada escena empieza en su frase y dura hasta la siguiente frase que traiga escena.
Tipos de escena: hook, say, msg, list, poll, verdict, cta (ver tools/template.html).
Voz: Piper es_ES-davefx-medium (gratis, local). tools/setup.sh la descarga.
"""
import json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.environ.get('VOICE', os.path.join(HERE, 'voices', 'es_ES-davefx-medium.onnx'))
OUT = os.path.join(HERE, 'out')
SR = 22050
GAP = 0.18          # silencio entre frases
LEAD = 0.25         # silencio inicial


def tts(text, path):
    subprocess.run([sys.executable, '-m', 'piper', '-m', VOICE, '-f', path, '--length-scale', '0.9',
                    '--sentence-silence', '0'], input=text.encode(), check=True, capture_output=True)
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = w.getframerate()
    if sr != SR:  # remuestreo simple
        a = np.interp(np.linspace(0, len(a), int(len(a) * SR / sr), endpoint=False), np.arange(len(a)), a)
    # recorta silencios de los extremos
    nz = np.where(np.abs(a) > 0.01)[0]
    return a[max(0, nz[0] - 400): nz[-1] + 800] if len(nz) else a


def chunks(text):
    """Trocea la frase en grupos cortos de palabras para los subtítulos."""
    words = re.sub(r'\*', '', text).split()
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= 4 or len(' '.join(cur + [w])) > 22):
            out.append(cur); cur = []
        cur.append(w)
        if re.search(r'[.?!:,]$', w) and len(cur) >= 2:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def tone(f0, f1, dur, vol, decay):
    t = np.arange(int(SR * dur)) / SR
    f = f0 + (f1 - f0) * t / dur
    return vol * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * decay)


def mixs(*xs):
    out = np.zeros(max(len(x) for x in xs))
    for x in xs: out[:len(x)] += x
    return out


def sfx(kind):
    if kind == 'pop': return tone(500, 1100, .09, .25, 30)
    if kind == 'tick': return tone(1500, 1500, .05, .18, 60)
    if kind == 'whoosh':
        n = np.random.default_rng(1).standard_normal(int(SR * .45))
        env = np.sin(np.linspace(0, np.pi, len(n))) ** 2
        return .10 * np.convolve(n, np.ones(30) / 30, 'same') * env
    if kind == 'boom':  # sello del veredicto
        return mixs(tone(140, 45, .5, .55, 7), tone(900, 400, .15, .15, 25))
    if kind == 'ding': return mixs(tone(1320, 1320, .6, .22, 6), tone(1760, 1760, .6, .1, 6))
    return np.zeros(1)


def music(n):
    """Base suave de 96 bpm (bombo, charles y acordes) generada aquí: sin derechos de autor."""
    dur = n / SR; mix = np.zeros(n); beat = 60 / 96
    kick = tone(110, 40, .25, .5, 14); hat = np.random.default_rng(2).standard_normal(int(SR * .03)) * .05
    chords = [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7), (164.8, 207.7, 246.9)]
    b = 0
    while b * beat < dur:
        i = int(b * beat * SR)
        if b % 2 == 0: add(mix, kick, i)
        add(mix, hat, i + int(beat * SR / 2))
        if b % 8 == 0:
            t = np.arange(int(SR * beat * 8)) / SR
            pad = sum(np.sin(2 * np.pi * f * t) for f in chords[(b // 8) % 4]) * .035 * np.minimum(1, t * 2)
            add(mix, pad * np.minimum(1, (t[-1] - t) * 2 + .05), i)
        b += 1
    return mix * .55


def add(buf, s, i):
    if i >= len(buf): return
    s = s[: len(buf) - i]; buf[i:i + len(s)] += s


def build(v, tmp):
    lines, scenes, audio_parts, t = [], [], [], LEAD
    marks = [(0, 'whoosh')]
    for k, s in enumerate(v['say']):
        if 'scene' in s:
            if scenes: scenes[-1]['t1'] = t
            sc = dict(s['scene'], t0=t)
            scenes.append(sc)
            marks.append((t, {'verdict': 'boom', 'poll': 'ding'}.get(sc['type'], 'pop')))
        if 'pause' in s:
            for j in range(int(s['pause'])): marks.append((t + j + .02, 'tick'))
            t += s['pause']; continue
        a = tts(s['text'].replace('*', ''), os.path.join(tmp, f"{v['id']}_{k}.wav"))
        d = len(a) / SR
        audio_parts.append((t, a))
        # palabras con tiempos proporcionales a su longitud, en trozos para los subtítulos
        groups = chunks(s.get('cap', s['text']))
        total = sum(len(w) + 1 for g in groups for w in g)
        c = t
        for g in groups:
            ws = []
            for w in g:
                wd = d * (len(w) + 1) / total
                ws.append({'w': w, 't0': round(c, 3), 't1': round(c + wd, 3)}); c += wd
            lines.append({'t0': ws[0]['t0'], 't1': ws[-1]['t1'], 'words': ws})
        t += d + GAP
    dur = t + 0.6
    scenes[-1]['t1'] = dur
    # mezcla de audio
    mix = np.zeros(int(SR * dur) + SR)
    for st, a in audio_parts: add(mix, a * 0.95, int(st * SR))
    m = music(len(mix))
    # baja la música mientras se habla (ducking sencillo)
    env = np.convolve((np.abs(mix) > .02).astype(float), np.ones(SR // 5) / (SR // 5), 'same')
    mix += m * (1 - .55 * np.clip(env * 3, 0, 1))
    for st, kind in marks: add(mix, sfx(kind), int(st * SR))
    mix = mix[: int(SR * dur)]
    mix = mix / max(1, np.abs(mix).max() / .95)
    wav = os.path.join(tmp, f"{v['id']}.wav")
    with wave.open(wav, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    tl = {'dur': round(dur, 3), 'fps': 30, 'badge': v.get('badge', ''), 'color': v.get('color', '#3a0d14'),
          'scenes': scenes, 'lines': lines}
    tlp = os.path.join(tmp, f"{v['id']}.json")
    json.dump(tl, open(tlp, 'w'), ensure_ascii=False)
    silent = os.path.join(tmp, f"{v['id']}_v.mp4")
    subprocess.run(['node', os.path.join(HERE, 'render.js'), tlp, silent], check=True)
    os.makedirs(OUT, exist_ok=True)
    final = os.path.join(OUT, f"{v['id']}.mp4")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', wav, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k',
                    '-ar', '44100', '-shortest', '-movflags', '+faststart', final], check=True)
    return final, dur


if __name__ == '__main__':
    specs = json.load(open(sys.argv[1]))
    want = set(sys.argv[2:])
    tmp = os.path.join(HERE, 'tmp'); os.makedirs(tmp, exist_ok=True)
    for v in specs:
        if want and v['id'] not in want: continue
        f, d = build(v, tmp)
        print(f'{f} {d:.1f}s', flush=True)
