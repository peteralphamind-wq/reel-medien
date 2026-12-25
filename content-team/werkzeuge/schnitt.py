#!/usr/bin/env python3
"""Reels schneiden, ohne kostenpflichtige Dienste.

  schnitt.py woerter VIDEO [--sprache de]     hört das Video ab, schreibt VIDEO.woerter.json und zeigt nummerierte Sätze
  schnitt.py bau AUFTRAG.json                 schneidet nach Auftrag, schreibt MP4 und Kontrollbild

Auftrag: {"video":"roh.mp4","ausgabe":"reel.mp4","titel":"Text für die ersten 3 Sekunden",
 "saetze":[3,4,5,9],      Reihenfolge der Sätze, weglassen = alle
 "pause":0.35,            längste Pause in Sekunden, die stehen bleibt
 "zoom":true,             leichter Bildwechsel zwischen den Schnitten
 "gold":["Lift"],         Wörter, die im Untertitel gold werden
 "mitte":0.5,             bei Querformat: waagrechte Lage der Person, 0 links, 1 rechts
 "untertitel":true}
Hörfehler vor dem Bau in der .woerter.json beim Feld "wort" korrigieren, die Zeiten stehen lassen.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path
HIER = Path(__file__).resolve().parent
B, H = 1080, 1920


def lauf(*c):
    r = subprocess.run([str(x) for x in c], capture_output=True, text=True)
    if r.returncode:
        sys.exit('ffmpeg meldet: ' + r.stderr[-1500:])
    return r.stdout


def wfile(v):
    return Path(str(v) + '.woerter.json')


def woerter(video, sprache):
    import numpy as np
    from faster_whisper import WhisperModel
    roh = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    m = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
    segs, _ = m.transcribe(np.frombuffer(roh, np.float32), language=sprache, word_timestamps=True)
    satz, liste, vorher = 1, [], None
    for w in (x for s in segs for x in s.words):
        if vorher and (vorher['wort'][-1:] in '.!?' or w.start - vorher['bis'] > 1.2):
            satz += 1
        vorher = {'satz': satz, 'wort': w.word.strip(), 'von': round(w.start, 2), 'bis': round(w.end, 2)}
        liste.append(vorher)
    if not liste:
        sys.exit('In diesem Video wurde keine Sprache gefunden.')
    wfile(video).write_text('[\n' + ',\n'.join(json.dumps(w, ensure_ascii=False) for w in liste) + '\n]')
    for n in range(1, satz + 1):
        s = [w for w in liste if w['satz'] == n]
        print(f"{n:3} {s[0]['von']:6.1f}-{s[-1]['bis']:6.1f}  {' '.join(w['wort'] for w in s)}")


def zeit(t):
    c = round(t * 100)
    return f'{c // 360000}:{c // 6000 % 60:02}:{c // 100 % 60:02}.{c % 100:02}'


def sauber(t):
    return t.replace('\\', '').replace('{', '(').replace('}', ')').replace('\n', ' ')


def umbruch(t, n=20):
    z = ['']
    for w in sauber(t).split():
        if z[-1] and len(z[-1]) + len(w) + 1 > n:
            z.append('')
        z[-1] = (z[-1] + ' ' + w).strip()
    return '\\N'.join(z)


def ass(ws, titel, gold, untertitel):
    kopf = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {B}
PlayResY: {H}
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: U,Poppins,74,&H00FFFFFF,&H003A2116,&H0,1,1,7,0,2,100,100,520
Style: T,Poppins,78,&H003A2116,&H007AC2E4,&H007AC2E4,1,3,22,0,8,90,90,260
[Events]
Format: Layer,Start,End,Style,Text
"""
    gold = {re.sub(r'\W', '', g).lower() for g in gold}
    z, block = [], []

    def raus():
        if block:
            t = ' '.join(('{\\c&H7AC2E4&}%s{\\c&HFFFFFF&}' if re.sub(r'\W', '', w['wort']).lower() in gold else '%s')
                         % sauber(w['wort']) for w in block)
            z.append([block[0]['von'], block[-1]['bis'], t])
            block.clear()
    for w in ws:
        if block and (w['von'] - block[-1]['bis'] > .5 or len(block) >= 4
                      or len(' '.join(x['wort'] for x in block + [w])) > 22):
            raus()
        block.append(w)
        if w['wort'][-1:] in '.!?,:':
            raus()
    raus()
    for a, b in zip(z, z[1:]):
        if b[0] - a[1] < .4:
            a[1] = b[0]
    e = [f'Dialogue: 0,{zeit(a)},{zeit(b)},U,{t}' for a, b, t in z] if untertitel else []
    if titel:
        e.append(f'Dialogue: 1,{zeit(0)},{zeit(3)},T,{umbruch(titel)}')
    return kopf + '\n'.join(e) + '\n'


def bau(datei):
    datei = Path(datei).resolve()
    a = json.loads(datei.read_text())
    ort = lambda p: (datei.parent / p).resolve()
    video, aus = ort(a['video']), ort(a['ausgabe'])
    if video == aus:
        sys.exit('Ausgabe und Rohvideo dürfen nicht dieselbe Datei sein.')
    alle = json.loads(wfile(video).read_text())
    da = {w['satz'] for w in alle}
    saetze = a.get('saetze') or sorted(da)
    if set(saetze) - da:
        sys.exit(f'Diese Sätze gibt es nicht: {sorted(set(saetze) - da)}')
    laenge = float(lauf('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video))
    pause, stuecke = float(a.get('pause', .35)), []
    for n in saetze:
        for w in (w for w in alle if w['satz'] == n):
            if stuecke and 0 <= w['von'] - stuecke[-1][-1]['bis'] <= pause:
                stuecke[-1].append(w)
            else:
                stuecke.append([w])
    neu, t, teile = [], 0.0, []
    for i, s in enumerate(stuecke):
        von, bis = max(0, s[0]['von'] - .08), min(laenge, s[-1]['bis'] + .12)
        if i and 0 <= s[0]['von'] - stuecke[i - 1][-1]['bis'] < .2:
            von = teile[-1][1]
        von, bis = round(von * 30) / 30, round(bis * 30) / 30
        if bis <= von:
            bis = von + 1 / 30
        teile.append((von, bis))
        neu += [{**w, 'von': t + max(0, w['von'] - von), 'bis': t + w['bis'] - von} for w in s]
        t += bis - von
    ut = aus.with_suffix('.ass')
    ut.write_text(ass(neu, a.get('titel'), a.get('gold', []), a.get('untertitel', True)))
    m = min(1, max(0, float(a.get('mitte', .5))))
    f = []
    for i, (von, bis) in enumerate(teile):
        k = 1.08 if a.get('zoom', True) and i % 2 else 1
        f.append(f"[0:v]trim={von:.4f}:{bis:.4f},setpts=PTS-STARTPTS,fps=30,scale={round(B*k/2)*2}:{round(H*k/2)*2}:"
                 f"force_original_aspect_ratio=increase,crop={B}:{H}:(iw-{B})*{m}:(ih-{H})*0.4,setsar=1,format=yuv420p[v{i}]")
        f.append(f"[0:a]atrim={von:.4f}:{bis:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                 f"afade=t=in:d=0.01,afade=t=out:st={max(0, bis-von-.02):.4f}:d=0.02[a{i}]")
    esc = lambda p: str(p).replace('\\', '/').replace(':', '\\:').replace("'", "\\'")
    f.append(''.join(f'[v{i}][a{i}]' for i in range(len(teile))) + f'concat=n={len(teile)}:v=1:a=1[v][a]')
    f.append(f"[v]ass='{esc(ut)}':fontsdir='{esc(HIER / 'fonts')}'[vo];[a]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]")
    skript = aus.with_suffix('.filter')
    skript.write_text(';\n'.join(f))
    lauf('ffmpeg', '-v', 'error', '-y', '-i', video, '-filter_complex_script', skript, '-map', '[vo]', '-map', '[ao]',
         '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p',
         '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', aus)
    bild = aus.with_suffix('.jpg')
    lauf('ffmpeg', '-v', 'error', '-y', '-i', aus, '-vf', f'fps={9 / max(t, 1):.4f},scale=300:-1,tile=9x1', '-frames:v', '1', bild)
    skript.unlink()
    print(f'{aus}: {t:.1f} s aus {laenge:.1f} s, {len(teile)} Schnitte. Kontrollbild: {bild}')


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest='b', required=True)
x = s.add_parser('woerter'); x.add_argument('video'); x.add_argument('--sprache', default='de')
s.add_parser('bau').add_argument('auftrag')
a = p.parse_args()
woerter(a.video, a.sprache) if a.b == 'woerter' else bau(a.auftrag)
