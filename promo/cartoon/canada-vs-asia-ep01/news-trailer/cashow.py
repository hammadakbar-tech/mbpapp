# 9:16 ~30 s trailer for Canada vs Asia Ep 1: "G'DAY GEOBALL", a talk show where Australia (host) interviews Canada (guest).
# Word-synced: captions highlight each word as it is spoken (edge-tts word boundaries), balls hop on their own words,
# the camera cuts to whoever speaks, and the sorry meter ticks up on every spoken "sorry". Flashback cutaways play real
# episode moments with the host reacting picture-in-picture. Ends on a withheld final score and a full-episode call.
# Usage: python3 cashow.py <data_dir> <episode_9x16.mp4> <out_dir> [--preview t1,t2,...]
import os, sys, math, json, ssl, asyncio, subprocess, wave, cairo, numpy as np
import edge_tts, edge_tts.communicate as _etc
if os.path.exists('/root/.ccr/ca-bundle.crt'): _etc._SSL_CTX = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, hexc, SR
W, H, FPS = 1080, 1920, 30
RED = hexc('#E3122B')[:3]; GOLD3 = GOLD[:3]; NAVY = (0.03, 0.06, 0.16)
FY0, FY1 = 250, 1450                                   # main frame
VO = {'au': ('en-AU-WilliamNeural', '+16%'), 'ca': ('en-CA-LiamNeural', '+14%')}
# (kind, key, speaker / clip range, text / label)
SEG = [('say', 'h1', 'au', "Canada! You fought ALL of Asia?!"),
       ('say', 'k1', 'ca', "Sorry! Only ten countries, eh."),
       ('say', 'h2', 'au', "Did India go easy on you?"),
       ('say', 'k2', 'ca', "Sorry… they've won five World Cups."),
       ('say', 'h3', 'au', "And South Korea?"),
       ('say', 'k3', 'ca', "They have BTS. I have… Bieber. Sorry."),
       ('say', 'h4', 'au', "Anything you DID win?"),
       ('say', 'k4', 'ca', "Hey! A Canadian invented basketball!"),
       ('say', 'h5', 'au', "So how many wins?"),
       ('say', 'k5', 'ca', "Sorry… can't say that on TV."),
       ('say', 'h6', 'au', "Ha! And how many sorries?"),
       ('say', 'k6', 'ca', "Sorry, sorry… I lost count!"),
       ('say', 'h7', 'au', "Final score? Watch the full episode. Link below!")]
TAIL = {'h1': 0.1, 'k1': 0.08, 'h2': 0.05, 'k2': 0.1, 'h3': 0.04, 'k3': 0.12, 'h4': 0.05, 'k4': 0.12, 'h5': 0.06, 'k5': 0.1, 'h6': 0.05, 'k6': 0.25, 'h7': 1.6}
# word -> emoji / slam that pops exactly when the word is spoken
POPS = {'h1': [('all', 'slam', 'ALL OF ASIA?!')], 'h2': [('india', 'ball', 'in')], 'k2': [('five', 'slam', 'FIVE WORLD CUPS'), ('cups', 'emoji', '🏏')],
        'h3': [('korea', 'ball', 'kr')], 'k3': [('bts', 'emoji', '🎤'), ('bieber', 'emoji', '😬')], 'h4': [('win', 'emoji', '🤔')],
        'k4': [('basketball', 'emoji', '🏀')], 'h5': [('many', 'slam', 'HOW MANY WINS?')], 'k5': [('tv', 'emoji', '📺')],
        'h6': [('sorries', 'emoji', '🍁')], 'k6': [('count', 'emoji', '🤯')], 'h7': []}

def tts(text, voice, rate, path):
    if os.path.exists(path + '.json'): return json.load(open(path + '.json'))
    async def run():
        buf, words = bytearray(), []
        c = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary')
        async for ch in c.stream():
            if ch['type'] == 'audio': buf.extend(ch['data'])
            elif ch['type'] == 'WordBoundary': words.append((ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7, ch['text']))
        return bytes(buf), words
    for a in range(6):
        try:
            mp3, words = asyncio.run(run())
            if mp3 and words: break
        except Exception: pass
        import time; time.sleep(2 + 2 * a)
    else: raise RuntimeError('tts failed: ' + text)
    open(path, 'wb').write(mp3); json.dump(words, open(path + '.json', 'w')); return words

def load(path):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(SR), path + '.wav'], check=True)
    with wave.open(path + '.wav') as wv: return np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768

def tighten(sig, words):
    """Align edge-tts word boundaries to the real audio and squeeze dead air: trim leading/trailing silence and
    shorten long pauses inside the line to 0.14 s. Returns (new_signal, new_words) with word times in the new signal."""
    env = np.convolve(np.abs(sig), np.ones(int(0.012 * SR)) / int(0.012 * SR), 'same'); thr = max(0.012, env.max() * 0.06)
    loud = env > thr; idx = np.where(loud)[0]
    on, off = idx[0] / SR, idx[-1] / SR
    d = on - words[0][0]                                  # boundaries run early: shift them onto the audio
    words = [(a + d, b + d, x) for a, b, x in words]
    cuts = [(0.0, max(0.0, on - 0.02))]                   # (start, end) spans to remove
    i = idx[0]; n = len(sig)
    while i < idx[-1]:
        if not loud[i]:
            j = i
            while j < n and not loud[j]: j += 1
            if (j - i) / SR > 0.24: cuts.append((i / SR + 0.07, j / SR - 0.07))
            i = j
        else: i += 1
    cuts.append((off + 0.06, n / SR))
    keep, prev = [], 0.0
    for a, b in cuts:
        if b > a: keep.append((prev, a)); prev = b
    keep.append((prev, n / SR)); keep = [(a, b) for a, b in keep if b > a]
    def mp(t):
        acc = 0.0
        for a, b in keep:
            if t < a: return acc
            if t <= b: return acc + t - a
            acc += b - a
        return acc
    out = np.concatenate([sig[int(a * SR):int(b * SR)] for a, b in keep])
    f = int(0.004 * SR)
    return out, [(mp(a), max(mp(a) + 0.05, mp(b)), x) for a, b, x in words]

def build(src, out):
    os.makedirs(out, exist_ok=True); segs, audio, t = [], [], 0.0
    for kind, key, who, txt in SEG:
        if kind == 'clip':
            a, b = who; d = f'{out}/{key}'; os.makedirs(d, exist_ok=True)
            if not os.path.exists(f'{d}/0001.png'):
                hh = FY1 - FY0
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src, '-filter_complex',
                                f'[0:v]split[x][y];[x]crop=1080:{hh}:0:{(1920 - hh) // 2},boxblur=26:2,eq=brightness=-0.15[bg];[y]crop=1080:1400:0:430,scale=-2:{hh}[fg];[bg][fg]overlay=(W-w)/2:0',
                                '-r', str(FPS), f'{d}/%04d.png'], check=True)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src, '-ac', '1', '-ar', str(SR), f'{d}/a.wav'], check=True)
            with wave.open(f'{d}/a.wav') as wv: sig = np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768
            n = int(0.05 * SR); sig = sig.copy(); sig[:n] *= np.linspace(0, 1, n); sig[-n:] *= np.linspace(1, 0, n)
            sig = sig / max(1e-6, np.abs(sig).max()) * 0.8
            segs.append(dict(kind='clip', key=key, label=txt, t0=t, t1=t + len(sig) / SR, n=len([f for f in os.listdir(d) if f.endswith('.png')]), words=[]))
            audio.append((t, sig)); t += len(sig) / SR + 0.05
        else:
            v, r = VO[who]; p = f'{out}/{key}.mp3'; words = tts(txt, v, r, p); sig = load(p)
            sig, words = tighten(sig, words); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
            l0 = t; segs.append(dict(kind='say', key=key, who=who, text=txt, t0=t, l0=l0, l1=l0 + len(sig) / SR,
                                            words=[(l0 + s, l0 + e, x) for s, e, x in words]))
            audio.append((l0, sig)); t = l0 + len(sig) / SR + TAIL[key]; segs[-1]['t1'] = t
    for i, s in enumerate(segs[:-1]): s['t1'] = segs[i + 1]['t0']
    return segs, audio, t

def seg_at(t, segs): return next((x for x in segs if x['t0'] <= t < x['t1']), segs[-1])
def talking(t, s):
    """0..1 mouth/hop energy: peaks at the start of every spoken word of this segment."""
    e = 0.0
    for a, b, _ in s.get('words', []):
        if a - 0.02 <= t <= b + 0.05: e = max(e, math.sin(math.pi * clamp((t - a) / max(0.12, min(0.3, b - a)))))
    return e
def sorry_count(t, segs):
    return sum(1 for s in segs if s['kind'] == 'say' and s['who'] == 'ca' for a, b, x in s['words'] if 'sorry' in x.lower() and t >= a)

def skyline(cr, t):
    g = cairo.LinearGradient(0, FY0, 0, FY1); g.add_color_stop_rgb(0, 0.05, 0.07, 0.28); g.add_color_stop_rgb(0.6, 0.35, 0.15, 0.45); g.add_color_stop_rgb(1, 0.95, 0.45, 0.3)
    cr.rectangle(0, FY0, W, FY1 - FY0); cr.set_source(g); cr.fill()
    for q in range(30): cr.new_path(); cr.arc((q * 137) % W, FY0 + 20 + (q * 71) % 300, 2 + q % 2, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(t * 3 + q)); cr.fill()
    cr.set_source_rgba(0.06, 0.05, 0.16, 0.95)       # Harbour Bridge arch
    cr.new_path(); cr.arc(760, 1010, 330, math.pi * 1.08, math.pi * 1.92); cr.set_line_width(26); cr.stroke()
    cr.rectangle(400, 900, 720, 18); cr.fill(); cr.rectangle(420, 860, 36, 150); cr.fill(); cr.rectangle(1065, 860, 36, 150); cr.fill()
    for j in range(12): x = 470 + j * 50; cr.move_to(x, 905); cr.line_to(x, 760 + 300 - math.sqrt(max(0, 330 ** 2 - (x - 760) ** 2)) - 50); cr.set_line_width(4); cr.stroke()
    for (x, h_) in ((80, 260), (160, 340), (240, 220), (330, 300)):    # CBD towers
        cr.rectangle(x - 34, 1000 - h_, 68, h_); cr.set_source_rgba(0.07, 0.06, 0.18, 1); cr.fill()
        for r_ in range(int(h_ / 30)):
            if (r_ + x) % 3: cr.rectangle(x - 20, 1010 - h_ + r_ * 30, 12, 12); cr.rectangle(x + 8, 1010 - h_ + r_ * 30, 12, 12); cr.set_source_rgba(1, 0.85, 0.4, 0.7); cr.fill()
    cr.set_source_rgba(0.96, 0.94, 0.9, 1)          # Opera House sails
    for (x, s_) in ((420, 1.0), (500, 1.2), (590, 0.9), (650, 0.7)):
        cr.new_path(); cr.move_to(x - 70 * s_, 1000); cr.curve_to(x - 50 * s_, 1000 - 130 * s_, x + 10 * s_, 1000 - 150 * s_, x + 40 * s_, 1000 - 160 * s_); cr.line_to(x + 30 * s_, 1000); cr.close_path(); cr.fill()
    cr.rectangle(0, 1000, W, 60); g = cairo.LinearGradient(0, 1000, 0, 1060); g.add_color_stop_rgb(0, 0.15, 0.2, 0.5); g.add_color_stop_rgb(1, 0.05, 0.08, 0.25); cr.set_source(g); cr.fill()

def studio(cr, t, s, segs):
    cr.save(); cr.rectangle(0, FY0, W, FY1 - FY0); cr.clip()
    # camera: wide on the first line, then cut to whoever speaks (alternating close-ups)
    who = s.get('who'); idx = [x['key'] for x in segs].index(s['key'])
    if s['key'] in ('h1', 'h7') or who is None: z, fx = 1.0, 540
    elif who == 'au': z, fx = 1.35, 300
    else: z, fx = 1.35, 780
    z *= 1 + 0.04 * prog(t, s['t0'], s['t1']) + 0.10 * math.exp(-(t - s['t0']) * 9)   # punch-in on the cut, then slow push
    for a, b, x in s.get('words', []):                  # shake on the shouted words
        if x.isupper() and len(x) > 1 or x.lower().strip('?!.,…').startswith(('asia', 'india', 'korea', 'wins', 'bts')):
            if a <= t < a + 0.25: k = (1 - (t - a) / 0.25); cr.translate(math.sin(t * 90) * 14 * k, math.cos(t * 70) * 10 * k); z *= 1 + 0.05 * k
    cr.translate(540, 900); cr.scale(z, z); cr.translate(-fx, -900)
    skyline(cr, t)
    # host desk + couch
    cr.set_source_rgb(0.55, 0.12, 0.2); rrect(cr, 600, 1120, 470, 140, 50); cr.fill(); rrect(cr, 620, 1040, 70, 220, 30); cr.fill(); rrect(cr, 990, 1040, 70, 220, 30); cr.fill()
    ea = talking(t, s) if who == 'au' else 0; ec = talking(t, s) if who == 'ca' else 0
    k4 = s['key'] in ('k5', 'k6') or (s['key'] == 'h5' and t > s['l1'] - 0.3)
    ball(cr, 'au', 300, 1050 - ea * 22, 175, 'shock' if s['key'] in ('h1', 'h5') and ea > 0 else 'happy', 0.04 * ea, 0.55)
    shake = math.sin(t * 50) * 5 if k4 else 0
    ball(cr, 'ca', 830 + shake, 1040 - ec * 26, 160, 'shock' if (k4 or s['key'] in ('k1', 'k2')) else 'happy', 0.05 * ec, -0.55)
    if k4:                                              # sweat drops
        for q in range(3):
            ph = (t * 1.4 + q / 3) % 1; x = 720 + q * 90; y = 900 + ph * 160
            cr.new_path(); cr.move_to(x, y - 26); cr.curve_to(x + 18, y, x + 14, y + 16, x, y + 16); cr.curve_to(x - 14, y + 16, x - 18, y, x, y - 26)
            cr.set_source_rgba(0.55, 0.85, 1, 1 - ph); cr.fill()
    g = cairo.LinearGradient(0, 1180, 0, 1450); g.add_color_stop_rgb(0, 0.9, 0.62, 0.15); g.add_color_stop_rgb(1, 0.6, 0.35, 0.05)
    cr.new_path(); cr.move_to(40, 1170); cr.line_to(560, 1170); cr.line_to(520, 1450); cr.line_to(80, 1450); cr.close_path(); cr.set_source(g); cr.fill()
    rrect(cr, 150, 1220, 320, 80, 18); cr.set_source_rgb(*NAVY); cr.fill(); ptext(cr, "G'DAY", 310, 1278, 50, GOLD, 1, sw=0, shadow=False)
    cr.new_path(); cr.move_to(480, 1110); cr.line_to(490, 1170); cr.set_line_width(6); cr.set_source_rgb(0.2, 0.2, 0.25); cr.stroke()   # mic
    cr.new_path(); cr.arc(478, 1100, 16, 0, 6.3); cr.set_source_rgb(0.25, 0.25, 0.3); cr.fill()
    cr.restore()
    # pops tied to the words
    for word, kind, val in POPS.get(s['key'], []):
        ta = next((a_ for a_, b_, x in s['words'] if x.lower().strip('?!.,…').startswith(word)), None)
        if ta is None or t < ta: continue
        if kind == 'slam': slam(cr, val, 540, 470, 100, GOLD, t, ta)
        elif kind == 'ball': ball(cr, val, 800, 560 + 20 * math.sin((t - ta) * 6), 130 * pop_k(t, ta, 0.3), 'angry', 0, -0.4)
        else:
            side = 300 if s['who'] == 'ca' else 800
            emoji(cr, val, side, 560 + 30 * math.sin((t - ta) * 5), 190 * pop_k(t, ta, 0.3), 1)
    # guest lower third
    if s['kind'] == 'say' and s['who'] == 'ca':
        k = ease_out(prog(t, s['t0'], s['t0'] + 0.25)); rrect(cr, 40 - (1 - k) * 600, 1340, 560, 90, 16); cr.set_source_rgba(0.97, 0.97, 1, 0.97); cr.fill()
        rrect(cr, 40 - (1 - k) * 600, 1340, 18, 90, 4); cr.set_source_rgb(*RED); cr.fill()
        ptext(cr, 'GUEST: CANADA', 80 - (1 - k) * 600, 1385, 40, INK, 1, anchor='l', sw=0, shadow=False); ptext(cr, 'Apologised to 10 countries', 80 - (1 - k) * 600, 1418, 24, (0.35, 0.35, 0.45), 1, fam='Poppins ExtraBold', anchor='l', sw=0, shadow=False)

def flashback(cr, t, s, segs):
    i = min(s['n'], int((t - s['t0']) * FPS) + 1)
    img = cairo.ImageSurface.create_from_png(f"{s['dir']}/{i:04d}.png")
    cr.save(); cr.rectangle(0, FY0, W, FY1 - FY0); cr.clip(); cr.set_source_surface(img, 0, FY0); cr.paint()
    cr.set_source_rgba(0.9, 0.75, 0.4, 0.08); cr.paint(); cr.restore()         # warm "memory" tint
    rrect(cr, 30, FY0 + 24, 470, 62, 14); cr.set_source_rgba(0, 0, 0, 0.75); cr.fill(); ptext(cr, s['label'], 265, FY0 + 66, fit(cr, s['label'], 32, 440), GOLD, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    # host reacting picture-in-picture
    x, y, wd, hd = 760, FY1 - 330, 290, 300; rrect(cr, x - 6, y - 6, wd + 12, hd + 12, 26); cr.set_source_rgb(1, 1, 1); cr.fill()
    cr.save(); rrect(cr, x, y, wd, hd, 20); cr.clip(); g = cairo.LinearGradient(0, y, 0, y + hd); g.add_color_stop_rgb(0, 0.1, 0.12, 0.4); g.add_color_stop_rgb(1, 0.6, 0.25, 0.4); cr.set_source(g); cr.paint()
    ball(cr, 'au', x + wd / 2, y + hd * 0.62 - abs(math.sin(t * 4)) * 6, 105, 'shock', 0, 0); cr.restore()
    emoji(cr, '😱' if s['key'] == 'c1' else '🤣', x + wd - 30, y + 30, 70, 1)

def captions(cr, t, s, y=1560):
    ws = s.get('words') or []
    if not ws or t < ws[0][0] - 0.05 or t > s['l1'] + 0.35: return
    groups, cur = [], []
    for wd in ws:
        cur.append(wd)
        if len(cur) == 4 or wd[2][-1:] in '.!?,…': groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = groups[0]
    for gi, gr in enumerate(groups):
        if t >= gr[0][0] - 0.05: g = gr
    ups = [x[2].upper() for x in g]; size = 70; cr.select_font_face('Poppins Black'); cr.set_font_size(size); sp = cr.text_extents(' ').x_advance * 1.6
    ci = max([j for j, x in enumerate(g) if x[0] <= t + 0.02] or [0]); wds = [cr.text_extents(u).x_advance * 1.08 for u in ups]
    total = sum(wds) + sp * (len(ups) - 1); sc = min(1.0, 990 / total); cr.save(); cr.translate(540, y); cr.scale(sc, sc); x = -total / 2
    for j, (u, wd) in enumerate(zip(ups, wds)):
        if g[j][0] > t + 0.02: break                     # never show a word before it is spoken
        cr.save(); cr.translate(x + wd / 2, 0)
        if j == ci: kk = 1 + 0.14 * math.sin(math.pi * clamp((t - g[j][0]) / 0.18)); cr.scale(kk, kk)
        col = (hexc('#FF4D5A')[:3] if 'SORRY' in u else GOLD) if j == ci else WHITE
        ptext(cr, u, 0, 0, size, col, 1.0 if j <= ci else 0.55, sw=11); cr.restore(); x += wd + sp
    cr.restore()

def chrome(cr, t, s, segs):
    rrect(cr, 30, 120, 1020, 115, 26); cr.set_source_rgb(*NAVY); cr.fill()
    rrect(cr, 30, 120, 380, 115, 26); cr.set_source_rgb(*GOLD3); cr.fill()
    ptext(cr, "G'DAY", 220, 172, 46, INK, 1, sw=0, shadow=False); ptext(cr, 'GEOBALL', 220, 220, 40, RED, 1, sw=0, shadow=False)
    ptext(cr, 'THE INTERVIEW', 595, 196, 40, WHITE, 1, sw=0, shadow=False)
    # sorry meter (top-right of the frame), bumps on every spoken "sorry"
    n = sorry_count(t, segs); last = max([a for x in segs if x['kind'] == 'say' and x['who'] == 'ca' for a, b, w_ in x['words'] if 'sorry' in w_.lower() and a <= t] or [-9])
    k = 1 + 0.35 * math.exp(-(t - last) * 8)
    cr.save(); cr.translate(915, 177); cr.scale(k, k); rrect(cr, -115, -46, 230, 92, 22); cr.set_source_rgb(*RED); cr.fill()
    emoji(cr, '🍁', -80, -2, 56, 1); ptext(cr, 'SORRY', 30, -8, 26, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False); ptext(cr, str(n), 30, 34, 44, GOLD, 1, sw=0, shadow=False); cr.restore()

def end_card(cr, t, s):
    """Every element appears on the word that names it: FINAL SCORE? / ? — ? / WATCH FULL EPISODE / 👇 (below)."""
    def at(word):
        return next((a for a, b, x in s['words'] if x.lower().strip('?!.,…').startswith(word)), None)
    tf, tw_, tb = at('final'), at('watch'), at('below')
    if tf is None or t < tf: return
    a = clamp((t - tf) * 6); cr.set_source_rgba(0, 0, 0, 0.6 * a); cr.rectangle(0, FY0, W, FY1 - FY0); cr.fill()
    slam(cr, 'FINAL SCORE?', 540, 470, 100, WHITE, t, tf); ts = at('score')
    if ts is not None and t >= ts: slam(cr, '? — ?', 540, 650, 180, GOLD, t, ts + 0.1)
    if tw_ is not None and t >= tw_:
        k = pop_k(t, tw_, 0.3); cr.save(); cr.translate(540, 900); cr.scale(k, k); rrect(cr, -420, -75, 840, 140, 70); cr.set_source_rgb(*RED); cr.fill()
        ptext(cr, 'WATCH FULL EPISODE', 0, 24, 62, WHITE, 1, sw=0, shadow=False); cr.restore()
    if tb is not None and t >= tb:
        for j in range(3): emoji(cr, '👇', 300 + j * 240, 1120 + 20 * abs(math.sin(t * 6 + j)), 110 * pop_k(t, tb + j * 0.06, 0.25), 1)

def frame(cr, t, segs):
    s = seg_at(t, segs)
    cr.set_source_rgb(*NAVY); cr.paint()
    if s['kind'] == 'clip': flashback(cr, t, s, segs)
    else: studio(cr, t, s, segs)
    if s['key'] == 'h7': end_card(cr, t, s)
    chrome(cr, t, s, segs); captions(cr, t, s)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.1)
    if f > 0 and s is not segs[0]: cr.set_source_rgba(1, 1, 1, 0.35 * f); cr.paint()

def main():
    data, src, out = sys.argv[1:4]
    for c in ('au', 'ca', 'in', 'kr'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
    segs, audio, dur = build(src, out)
    for s in segs:
        if s['kind'] == 'clip': s['dir'] = f"{out}/{s['key']}"
        print(f"{s['key']:3} {s['t0']:6.2f}-{s['t1']:6.2f}")
    print('dur', round(dur, 2))
    S.W, S.H, S.SR = W, H, SR; draw = lambda cr, t: frame(cr, t, segs)
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); draw(cr, float(ts)); surf.write_to_png(f'{out}/pv_{ts}.png')
        return
    n = int(dur * SR); v = np.zeros(n)
    for t0, sig in audio: i = int(t0 * SR); v[i:i + len(sig)] += sig[:n - i]
    ev = [('ding', 0.0)] + [('whoosh', max(0, s['t0'] - 0.25)) for s in segs if s['kind'] == 'clip'] + \
         [('pop', a) for s in segs if s['kind'] == 'say' and s['who'] == 'ca' for a, b, x in s['words'] if 'sorry' in x.lower()] + \
         [('boom', a) for a, b, x in segs[-1]['words'] if x.lower().strip('?!.,…') in ('final', 'watch')]
    S.write_wav(f'{out}/show.wav', S.sfx_track(dur, ev, v, 0.0))
    S.render(f'{out}/canada-vs-asia-interview-trailer.mp4', dur, draw, f'{out}/show.wav'); print('done')
if __name__ == '__main__':
    main()
