# GeoBall Wars: TEAM ASIA (PH, VN, ID, MY) vs TEAM EUROPE (GR, FR, IT, RO). 9:16 Short.
#   python3 asia4eu4.py short <data_dir> <out_dir> [--preview t,...]
# Eight sourced duels, every country fights twice. Lip-synced voices (mouth driven by each line's audio), camera flying
# to each speaker, comets, blasts, craters, bandaged losers, a Sparkwit ad at half-time (2-2), a 4-4 tie for the comments.
import os, sys, json, math, subprocess, cairo, numpy as np
from multiprocessing import Pool
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, chip, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, ease_io, hexc, SR
from canada import rings
from cashow import tts, load, tighten

MODE = sys.argv[1]; DATA, OUT = sys.argv[2], sys.argv[3]
W, H = (1080, 1920) if MODE == 'short' else (1920, 1080)
FPS = 30
A_C, N_C = hexc('#FF5A36')[:3], hexc('#3A86FF')[:3]; NAVY = (0.03, 0.05, 0.14)
NARR = ('en-US-GuyNeural', '+8%')
C = {'ph': ('PHILIPPINES', 'Philippines', 'fil-PH-AngeloNeural'), 'vn': ('VIETNAM', 'Vietnam', 'vi-VN-NamMinhNeural'),
     'id': ('INDONESIA', 'Indonesia', 'id-ID-ArdiNeural'), 'my': ('MALAYSIA', 'Malaysia', 'ms-MY-OsmanNeural'),
     'gr': ('GREECE', 'Greece', 'el-GR-NestorasNeural'), 'fr': ('FRANCE', 'France', 'fr-FR-RemyMultilingualNeural'),
     'it': ('ITALY', 'Italy', 'it-IT-DiegoNeural'), 'ro': ('ROMANIA', 'Romania', 'ro-RO-EmilNeural')}
ASIA, NAM = ['ph', 'vn', 'id', 'my'], ['gr', 'fr', 'it', 'ro']     # side 'A' = Team Asia (east, right), side 'N' = Team Europe (west, left)
TA, TN = 'TEAM ASIA', 'TEAM EUROPE'
# duel: (A, N, title, winner, (A line, cue word), (N line, cue word), who speaks second, win word, values (A, N), labels (A, N))
# Sources: islands, Philippines 7,641 (NAMRIA 2016) / Greece about 6,000 islands and islets; FIFA World Cups (Italy 1934, 1938,
# 1982, 2006); coffee, Vietnam ~1.8 Mt (2nd in the world), Italy grows none; tourists 2024, France ~100 M, Malaysia ~25 M;
# population, Indonesia ~285 M (UN 2025), France 68.6 M (INSEE 2025); Olympics hosted, Greece 1896 and 2004; tallest building,
# Petronas Towers 452 m / Sky Tower Bucharest 137 m; perfect 10s, Nadia Comaneci scored seven at Montreal 1976.
DUELS = {
 'isl': ('ph', 'gr', 'ISLANDS', 'A', ("Seven thousand six hundred and forty one!", 'Seven'), ("About six thousand islands!", 'six'), 'A', 'one',
         (7641, 6000), ('7,641', '~6,000')),
 'wc': ('ph', 'it', 'WORLD CUP TITLES', 'N', ("Men's World Cup titles? Not yet!", 'Not'), ("Four World Cups! Forza Italia!", 'Four'), 'N', 'Italia',
        (0, 4), ('0', '4 TITLES')),
 'cof': ('vn', 'it', 'COFFEE GROWN', 'A', ("I grow one point eight million tonnes of coffee!", 'one'), ("I grow zero coffee… but espresso is Italian!", 'zero'), 'A', 'coffee',
         (1.8, 0), ('1.8M TONNES', '0')),
 'tour': ('my', 'fr', 'TOURISTS PER YEAR', 'N', ("Twenty five million tourists a year!", 'Twenty'), ("One hundred million! The most visited country on Earth!", 'One'), 'N', 'Earth',
          (25, 100), ('25 MILLION', '100 MILLION')),
 'ppl': ('id', 'fr', 'PEOPLE', 'A', ("Two hundred and eighty five million!", 'Two'), ("Sixty eight million French people.", 'Sixty'), 'A', 'million',
         (285, 68.6), ('285 MILLION', '68.6 MILLION')),
 'oly': ('id', 'gr', 'OLYMPICS HOSTED', 'N', ("Olympics hosted? None yet.", 'None'), ("Two! The first modern Olympics, in eighteen ninety six!", 'Two'), 'N', 'six',
         (0, 2), ('0', '2 GAMES')),
 'tow': ('my', 'ro', 'TALLEST BUILDING', 'A', ("Petronas Towers! Four hundred and fifty two metres!", 'Four'), ("My tallest tower is one hundred and thirty seven metres.", 'one'), 'A', 'metres',
         (452, 137), ('452 M', '137 M')),
 'ten': ('vn', 'ro', 'OLYMPIC PERFECT 10s', 'N', ("Perfect tens in Olympic gymnastics? Zero.", 'Zero'), ("Seven perfect tens! Nadia Comaneci, nineteen seventy six!", 'Seven'), 'N', 'six',
         (0, 7), ('0', '7')),
}
ORDER = ['isl', 'wc', 'cof', 'tour', 'ppl', 'oly', 'tow', 'ten']
AD_AFTER = 4                                     # half-time (2-2): the Sparkwit ad, then four more duels
NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']
TIE = 4
HOOK = [('ph', "Vietnam! Indonesia! Malaysia! Team Asia, let's go!", 'Team', 'TEAM ASIA!'), ('gr', "France! Italy! Romania! Team Europe, ready!", 'Team', 'TEAM EUROPE!')]
BATTLE = "Asia versus Europe. Four against four. Eight duels!"
TEASE = "Two all! Four more duels, right after this quick break!"
END = [('ph', "Four all?! It's a tie!"), ('gr', "Then let the comments decide!")]
CTA = "The most liked comment decides the winner! Comment your team, and subscribe!"

# ---------- map ----------
LON0, LON1, LAT0, LAT1 = -76.0, 76.0, -16.0, 58.0       # shifted lon range (centre 61.5°E: Europe left, Southeast Asia right)
P = 40
OCEAN = (0.04, 0.15, 0.34)                         # map pixels per degree
MW, MH = int((LON1 - LON0) * P), int((LAT1 - LAT0) * P)
def sx(lon): return ((lon - 61.5 + 180) % 360) - 180
def mxy(lon_s, lat): return (lon_s - LON0) * P, (LAT1 - lat) * P
GEO = {}
def load_geo():
    feats = json.load(open(os.path.join(DATA, 'countries_50m.geojson')))['features']
    polys = []
    for f in feats:
        nm = f['properties']['NAME']
        for r in rings(f['geometry']):
            if len(r) < 3: continue
            lon = np.array([p[0] for p in r], float); lat = np.array([p[1] for p in r], float)
            s_ = sx(lon); s_ = np.degrees(np.unwrap(np.radians(s_)))            # keep rings continuous across the seam
            polys.append((nm, s_, lat))
    GEO['polys'] = polys
    cent = {}
    for code, (_, nm, _) in C.items():
        rs = [(s_, la) for n, s_, la in polys if n == nm]
        big = max(rs, key=lambda q: abs(np.sum(q[0][:-1] * q[1][1:] - q[0][1:] * q[1][:-1])))
        cent[code] = (float(np.mean(big[0])), float(np.mean(big[1])))
        xs = np.concatenate([q[0] for q in rs]); ys = np.concatenate([q[1] for q in rs])
        cent[code + '_bb'] = (float(np.percentile(xs, 5)), float(np.percentile(xs, 95)), float(np.percentile(ys, 5)), float(np.percentile(ys, 95)))
    for code, (lo, la, bb) in {'ph': (122.5, 12.5, (117, 126.6, 5, 19.5)), 'vn': (107.4, 16.0, (102.1, 109.5, 8.5, 23.4)),
                                'id': (110.5, -7.3, (95, 141, -11, 6)), 'my': (102.3, 4.0, (99.6, 119.3, 0.8, 7.4)),
                                'gr': (22.0, 39.3, (19.4, 28.3, 34.8, 41.8)), 'fr': (2.4, 46.6, (-5, 8.5, 42.3, 51.2)),
                                'it': (12.6, 42.8, (6.6, 18.5, 36.6, 47.1)), 'ro': (24.9, 45.9, (20.2, 29.7, 43.6, 48.3))}.items():
        cent[code] = (sx(lo), la); cent[code + '_bb'] = (sx(bb[0]), sx(bb[1]), bb[2], bb[3])
    GEO['cent'] = cent
def team_of(nm):
    for code in ASIA:
        if C[code][1] == nm: return 'A'
    for code in NAM:
        if C[code][1] == nm: return 'N'
    return None
def ring_path(cr, s_, lat, off=0.0):
    x, y = mxy(s_[0] + off, lat[0]); cr.move_to(x, y)
    for a, b in zip(s_[1:], lat[1:]): x, y = mxy(a + off, b); cr.line_to(x, y)
    cr.close_path()
def build_map():
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, MW, MH); cr = cairo.Context(surf)
    cr.set_source_rgb(*OCEAN); cr.paint()
    cr.set_source_rgba(1, 1, 1, 0.07); cr.set_line_width(2)
    for lo in range(int(LON0) // 10 * 10, int(LON1) + 1, 10): x, _ = mxy(lo, 0); cr.move_to(x, 0); cr.line_to(x, MH); cr.stroke()
    for la in range(-40, 85, 10): _, y = mxy(0, la); cr.move_to(0, y); cr.line_to(MW, y); cr.stroke()
    for nm, s_, lat in GEO['polys']:
        tm = team_of(nm)
        col = (A_C if tm == 'A' else N_C if tm == 'N' else (0.78, 0.74, 0.6))
        for off in (-360, 0, 360):
            if s_.max() + off < LON0 - 5 or s_.min() + off > LON1 + 5: continue
            cr.new_path(); ring_path(cr, s_, lat, off)
            cr.set_source_rgb(*([c * 0.85 for c in col] if tm else col)); cr.fill_preserve(); cr.set_source_rgba(0.1, 0.1, 0.12, 0.6); cr.set_line_width(1.6); cr.stroke()
    GEO['map'] = surf
def country_path(cr, code):
    nm = C[code][1]
    for n, s_, lat in GEO['polys']:
        if n != nm: continue
        for off in (-360, 0, 360):
            if s_.max() + off < LON0 - 5 or s_.min() + off > LON1 + 5: continue
            ring_path(cr, s_, lat, off)

# ---------- voices: the same pipeline as the earlier videos (natural pauses kept, only lead/tail silence trimmed) ----------
import china as CH, time as _time
_WV = {}
def voice_line(text, voice, rate):
    if 'wv' not in _WV: _WV['wv'] = CH.WordVoice(os.path.join(OUT, 'wordvoice'))
    CH.VOICE, CH.RATE = voice, rate
    for k in range(6):
        try:
            a, words = _WV['wv'].get(text)
            if len(words): return a, words
        except Exception: pass
        _time.sleep(2 + 2 * k)
    raise RuntimeError('voice failed: ' + text)

# ---------- timeline ----------
SEGS = []
def envelope(sig):
    """Mouth-opening curve from the voice itself: RMS every 10 ms (25 ms window), scaled 0..1 per line."""
    hop, win = SR // 100, int(SR * 0.025); n = max(1, len(sig) // hop)
    rms = np.array([np.sqrt(np.mean(sig[i * hop:i * hop + win] ** 2)) if i * hop < len(sig) else 0 for i in range(n)])
    ref = np.percentile(rms, 95) + 1e-9; e = np.clip(rms / ref, 0, 1) ** 0.7
    e[e < 0.12] = 0                                                          # silence between words: mouth closes
    return e
def lip(s, t):
    """How open the speaker's mouth is at time t (mouth leads the sound by 30 ms, like real speech)."""
    e = s.get('env')
    if e is None or not len(e): return 0.0
    i = int((t + 0.03 - s['l0']) * 100)
    if i < 0 or i >= len(e): return 0.0
    return float(max(e[max(0, i - 1):i + 2]))
def draw_mouth(cr, x, y, r, o, mood='angry', look=0.0):
    """A countryball mouth: closed (line, smile or frown) between sounds, an open talking mouth on the voice."""
    mx, my = x + look * r * 0.1, y + r * 0.38; cr.save(); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if o < 0.08:
        cr.new_path()
        if mood == 'happy': cr.arc(mx, my - r * 0.1, r * 0.17, 0.25 * math.pi, 0.75 * math.pi)
        elif mood in ('sad', 'shock'): cr.arc(mx, my + r * 0.12, r * 0.14, 1.25 * math.pi, 1.75 * math.pi)
        else: cr.move_to(mx - r * 0.12, my); cr.line_to(mx + r * 0.12, my)
        cr.set_source_rgb(0, 0, 0); cr.set_line_width(max(2.5, r * 0.05)); cr.stroke(); cr.restore(); return
    w, h = r * (0.16 + 0.1 * o), r * (0.05 + 0.22 * o)
    cr.save(); cr.translate(mx, my); cr.scale(w, h); cr.new_path(); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0.28, 0.03, 0.06); cr.fill_preserve(); cr.save(); cr.clip()
    cr.new_path(); cr.arc(mx, my + h * 0.95, w * 0.75, 0, 2 * math.pi); cr.set_source_rgb(0.92, 0.38, 0.45); cr.fill(); cr.restore()
    cr.save(); cr.translate(mx, my); cr.scale(w, h); cr.new_path(); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
    cr.set_source_rgb(0, 0, 0); cr.set_line_width(max(2.5, r * 0.045)); cr.stroke(); cr.restore()
def build():
    os.makedirs(OUT, exist_ok=True); segs, audio, t = [], [], 0.0
    def say(key, who, txt, tail, **kw):
        nonlocal t
        v, r = (C[who][2], '+4%') if who else NARR
        sig, words = voice_line(txt, v, r); sig = sig.astype(float); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
        segs.append(dict(key=key, who=who, text=txt, t0=t, l0=t, l1=t + len(sig) / SR, words=[(t + a, t + b, x) for a, b, x in words], env=envelope(sig), **kw))
        audio.append((t, sig)); t += len(sig) / SR + tail; segs[-1]['t1'] = t
    say('h1', HOOK[0][0], HOOK[0][1], 0.1, kind='hook')
    say('h2', HOOK[1][0], HOOK[1][1], 0.1, kind='hook')
    say('battle', None, BATTLE, 0.4, kind='battle')
    for i, d in enumerate(ORDER, 1):
        a, n, ttl, win, la, ln, second, ww, vals, labs = DUELS[d]
        intro = f"{'Final duel' if i == len(ORDER) else 'Duel ' + NUMW[i]}: {ttl.lower()}!"
        say(f'd{i}c', None, intro, 0.1, kind='card', di=i)
        first, sec = (('N', ln), ('A', la)) if second == 'A' else (('A', la), ('N', ln))
        say(f'd{i}x', a if first[0] == 'A' else n, first[1][0], 0.15, kind='line', di=i, side=first[0])
        say(f'd{i}y', a if sec[0] == 'A' else n, sec[1][0], 1.3, kind='line', di=i, side=sec[0])
        if i == AD_AFTER:
            say('tease', None, TEASE, 0.5, kind='tease')
            import wave                                                      # real Sparkwit trailer, 10 s cut, with its own music
            td = os.path.join(DATA, '..', 'trailer'); nf = len([f for f in os.listdir(os.path.join(td, 'fr_' + MODE)) if f.endswith('.png')])
            with wave.open(os.path.join(td, 'cut.wav')) as wv: sig = np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768
            sig = sig / max(1e-6, np.abs(sig).max()) * 0.75
            t += 0.2; segs.append(dict(key='ad', kind='adclip', who=None, text='', t0=t - 0.2, l0=t, l1=t + nf / FPS, t1=t + nf / FPS + 0.3, words=[], nf=nf, dir=os.path.join(td, 'fr_' + MODE)))
            audio.append((t, sig)); t += nf / FPS + 0.3
    say('e1', END[0][0], END[0][1], 0.2, kind='end1')
    say('e2', END[1][0], END[1][1], 0.2, kind='end2')
    say('cta', None, CTA, 3.0, kind='cta')
    return segs, audio, t
def at(s, word, n=0):
    w = word.lower(); ex = [a for a, b, x in s['words'] if x.lower().strip('?!.,…') == w]
    pre = [a for a, b, x in s['words'] if x.lower().strip('?!.,…').startswith(w)]
    hits = ex if len(ex) > n else pre
    return hits[n] if len(hits) > n else s['l0']
def seg(key): return next(s for s in SEGS if s['key'] == key)
def duel_of(i): return DUELS[ORDER[i - 1]]
def win_time(i): s = seg(f'd{i}y'); return at(s, duel_of(i)[7])
def hits_before(t):
    """[(time, loser code, duel index)] for every comet that has landed by t."""
    out = []
    for i in range(1, len(ORDER) + 1):
        tw_ = win_time(i)
        if t >= tw_: d = duel_of(i); out.append((tw_, d[1] if d[3] == 'A' else d[0], i))
    return out
def wounds(code, t): return sum(1 for tw_, c, _ in hits_before(t) if c == code and t >= tw_ + 0.35)
def score_at(t):
    a = n = 0
    for i in range(1, len(ORDER) + 1):
        if t >= win_time(i): a += duel_of(i)[3] == 'A'; n += duel_of(i)[3] == 'N'
    return a, n
def value_time(i, side):
    for k in ('x', 'y'):
        s = seg(f'd{i}{k}')
        if s['side'] == side: d = duel_of(i); cue = d[4][1] if side == 'A' else d[5][1]; return at(s, cue)

# ---------- camera over the map ----------
def view_for(t, s):
    """(centre lon, centre lat, degrees visible across) the camera aims at for this segment."""
    whole = (0, 21, 150)                                              # the whole map: Europe and Southeast Asia
    if s['kind'] == 'line': return focus(s['who'])
    if s['kind'] in ('hook', 'battle', 'cta', 'end1', 'end2', 'ad', 'adclip', 'tease'): return whole
    d = duel_of(s['di']); cent = GEO['cent']
    xa0, xa1, ya0, ya1 = cent[d[0] + '_bb']; xn0, xn1, yn0, yn1 = cent[d[1] + '_bb']
    x0, x1 = min(xa0, xn0), max(xa1, xn1); y0, y1 = min(ya0, yn0), max(ya1, yn1)
    span = max(x1 - x0 + 18, (y1 - y0 + 14) * W / H, 40)
    return ((x0 + x1) / 2, (y0 + y1) / 2, span)
def focus(code):
    x0, x1, y0, y1 = GEO['cent'][code + '_bb']
    return ((x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0 + 8, (y1 - y0 + 6) * W / H, 18))
def both(ca, cb):
    a, b = GEO['cent'][ca + '_bb'], GEO['cent'][cb + '_bb']; x0, x1 = min(a[0], b[0]), max(a[1], b[1]); y0, y1 = min(a[2], b[2]), max(a[3], b[3])
    return ((x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0 + 16, (y1 - y0 + 12) * W / H))
def cam_at(t):
    s = next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1]); idx = SEGS.index(s)
    v1 = view_for(t, s); v0 = view_for(t, SEGS[idx - 1]) if idx else v1
    k = ease_io(prog(t, s['t0'], s['t0'] + 1.1)); v = tuple(lerp(a, b, k) for a, b in zip(v0, v1))
    if s['kind'] == 'battle': v = (v[0], v[1], v[2] * (1.25 - 0.25 * ease_io(prog(t, s['t0'], s['t1']))))
    if s['kind'] == 'line' and s['key'].endswith('y'):                # pull back so the comet's flight across the Atlantic is in shot
        tw_ = win_time(s['di']); kb = ease_io(prog(t, tw_ - 1.3, tw_ - 0.5)); v = tuple(lerp(a, b, kb) for a, b in zip(v, both(*duel_of(s['di'])[:2])))
    span = v[2] * (1 - 0.06 * prog(t, s['t0'], s['t1']))           # slow dolly-in
    return v[0] + 0.6 * math.sin(t * 0.9) + 0.3 * math.sin(t * 2.1), v[1] + 0.4 * math.sin(t * 1.3 + 1), span
def apply_cam(cr, t):
    lon, lat, span = cam_at(t); sc = W / (span * P); cx, cy = mxy(lon, lat)
    sh = 0.0
    for tw_, _, _ in hits_before(t): sh = max(sh, 1 - (t - tw_) / 0.55)
    sx_, sy_ = (sh * 26 * math.sin(t * 91), sh * 22 * math.cos(t * 73)) if sh > 0 else (0, 0)
    cr.translate(W / 2 + sx_, H / 2 + (120 if MODE == 'short' else 0) + sy_); cr.rotate(0.004 * math.sin(t * 0.8) + sh * 0.012 * math.sin(t * 57)); cr.scale(sc, sc); cr.translate(-cx, -cy)
    return sc

# ---------- drawing helpers ----------
def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
def vignette(cr, a=0.5):
    g = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.35, W / 2, H / 2, max(W, H) * 0.65); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()
def captions(cr, t, s, y):
    ws = s.get('words') or []
    if not ws or t < ws[0][0] - 0.05 or t > s['l1'] + 0.35: return
    groups, cur = [], []
    for wd in ws:
        cur.append(wd)
        if len(cur) == 4 or wd[2][-1:] in '.!?,…': groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = groups[0]
    for gr in groups:
        if t >= gr[0][0] - 0.05: g = gr
    ups = [x[2].upper() for x in g]; size = 64 if MODE == 'short' else 58; cr.select_font_face('Poppins Black'); cr.set_font_size(size); sp = cr.text_extents(' ').x_advance * 1.6
    ci = max([j for j, x in enumerate(g) if x[0] <= t + 0.02] or [0]); wds = [cr.text_extents(u).x_advance * 1.08 for u in ups]
    total = sum(wds) + sp * (len(ups) - 1); sc = min(1.0, (W - 80) / total); cr.save(); cr.translate(W / 2, y); cr.scale(sc, sc); x = -total / 2
    for j, (u, wd) in enumerate(zip(ups, wds)):
        if g[j][0] > t + 0.02: break
        cr.save(); cr.translate(x + wd / 2, 0)
        if j == ci: kk = 1 + 0.14 * math.sin(math.pi * clamp((t - g[j][0]) / 0.18)); cr.scale(kk, kk)
        ptext(cr, u, 0, 0, size, GOLD if j == ci else WHITE, 1, sw=10); cr.restore(); x += wd + sp
    cr.restore()
def front_x(t):
    a, n = score_at(t); return 0.5 - (a - n) * 1.6                                    # shifted lon of the front line (mid-Atlantic); the leader pushes it toward the other
def crater_xy(code, i):
    """A spot inside the loser's country for hit number i (deterministic, so the scar stays put)."""
    cx, cy = GEO['cent'][code]; x0, x1, y0, y1 = GEO['cent'][code + '_bb']
    k = (i * 5) % 6; rx, ry = min(2.5, (x1 - x0) * 0.15), min(2.0, (y1 - y0) * 0.15)
    dx, dy = rx * math.cos(k * 2.4), ry * math.sin(k * 2.4)
    return mxy(cx + dx, cy + dy)
def blast(cr, x, y, age, sc, seed):
    """Cartoon explosion where a comet lands: flash, fireball, flying debris, rising smoke."""
    if age > 2.2: return
    if age < 0.12: glow(cr, x, y, 420 / sc, (1, 1, 0.9), 0.9 * (1 - age / 0.12))
    kf = clamp(age / 0.45); fr = (50 + 190 * ease_out(kf)) / sc; fa = clamp(1 - (age - 0.25) / 0.6)
    if fa > 0:
        g = cairo.RadialGradient(x, y, 0, x, y, fr); g.add_color_stop_rgba(0, 1, 0.97, 0.75, fa); g.add_color_stop_rgba(0.35, 1, 0.7, 0.15, fa); g.add_color_stop_rgba(0.75, 0.9, 0.25, 0.05, fa * 0.8); g.add_color_stop_rgba(1, 0.4, 0.05, 0, 0)
        cr.new_path(); cr.arc(x, y, fr, 0, 2 * math.pi); cr.set_source(g); cr.fill()
    for q in range(18):                                                       # debris chunks with gravity
        a = (q * 2.39996 + seed) % (2 * math.pi); v = (260 + (q * 37 % 9) * 45) / sc; tt = min(age, 1.1)
        dx = math.cos(a) * v * tt; dy = -abs(math.sin(a)) * v * tt * 1.1 + 520 / sc * tt * tt
        al = clamp(1 - age / 1.1)
        if al <= 0: continue
        cr.new_path(); cr.arc(x + dx, y + dy, (7 - q % 3 * 2) / sc, 0, 2 * math.pi); cr.set_source_rgba(*((1, 0.6, 0.15) if q % 3 == 0 else (0.25, 0.2, 0.18)), al); cr.fill()
    for q in range(9):                                                        # smoke billows
        k = clamp((age - 0.15) / 2.0)
        if k <= 0: continue
        a = q / 9 * 2 * math.pi + seed; rr = (40 + 90 * k) / sc; d = (30 + 120 * k) / sc
        cr.new_path(); cr.arc(x + math.cos(a) * d, y + math.sin(a) * d * 0.6 - 140 * k / sc, rr, 0, 2 * math.pi); cr.set_source_rgba(0.3, 0.3, 0.33, 0.45 * (1 - k)); cr.fill()
def bandages(cr, x, y, r, n):
    """n sticking plasters on a ball that has taken hits."""
    spots = [(0.48, -0.55, 0.6), (-0.55, 0.4, -0.5), (0.2, 0.62, 0.3), (-0.3, -0.62, -0.7)]
    for j in range(min(n, len(spots))):
        bx, by, ang = spots[j]
        cr.save(); cr.translate(x + bx * r, y + by * r); cr.rotate(ang)
        for rot in (0.7, -0.7):
            cr.save(); cr.rotate(rot); rrect(cr, -r * 0.3, -r * 0.08, r * 0.6, r * 0.16, r * 0.07); cr.set_source_rgb(0.97, 0.84, 0.66); cr.fill_preserve()
            cr.set_source_rgba(0.45, 0.3, 0.2, 0.8); cr.set_line_width(max(1.5, r * 0.018)); cr.stroke()
            rrect(cr, -r * 0.09, -r * 0.08, r * 0.18, r * 0.16, r * 0.03); cr.set_source_rgb(0.9, 0.72, 0.55); cr.fill(); cr.restore()
        cr.restore()
def hurt_ball(cr, code, x, y, r, mood, squash, look, t, hit_t=None):
    """A ball with its wounds; if hit_t is given and recent, it recoils, flashes red and sees stars."""
    dx = 0.0; flash = 0.0
    if hit_t is not None and t >= hit_t:
        a = t - hit_t; dx = math.sin(a * 40) * 26 * max(0, 1 - a / 0.6) + (-1 if look > 0 else 1) * 40 * max(0, 1 - a / 0.9); flash = max(0, 1 - a / 0.5)
    ball(cr, code, x + dx, y, r, mood, squash, look)
    bandages(cr, x + dx, y, r, wounds(code, t))
    if flash > 0: cr.new_path(); cr.arc(x + dx, y, r, 0, 2 * math.pi); cr.set_source_rgba(1, 0.1, 0.05, 0.5 * flash); cr.fill()
    if hit_t is not None and hit_t <= t < hit_t + 1.6:
        a = t - hit_t
        if a < 0.5: emoji(cr, '💥', x + dx, y - r * 0.2, r * 1.6 * pop_k(t, hit_t, 0.2), clamp(1 - a / 0.5))
        for q in range(3):                                                    # dizzy stars
            ang = t * 5 + q * 2.09; emoji(cr, '⭐', x + dx + math.cos(ang) * r * 0.8, y - r * 1.15 + math.sin(ang) * r * 0.2, r * 0.3, clamp(1.6 - a))
def draw_map(cr, t, s):
    cr.set_source_rgb(*OCEAN); cr.paint()                                       # clear: open ocean beyond the map
    cr.save(); sc = apply_cam(cr, t)
    cr.set_source_surface(GEO['map'], 0, 0); cr.paint()
    if s.get('di'):
        d = duel_of(s['di'])
        for code, col in ((d[0], A_C), (d[1], N_C)):                          # pulsing highlight on the two duellists
            cr.new_path(); country_path(cr, code); cr.set_source_rgba(*[min(1, c * 1.25) for c in col], 0.55 + 0.25 * math.sin(t * 6)); cr.fill_preserve()
            cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(3 / sc); cr.stroke()
        tw_ = win_time(s['di'])
        if t >= tw_ - 0.9 and s['key'].endswith('y'):                         # comet from the winner to the loser
            wc, lc = (d[0], d[1]) if d[3] == 'A' else (d[1], d[0]); (x0, y0), (x1, y1) = [mxy(*GEO['cent'][c]) for c in (wc, lc)]
            k = clamp((t - (tw_ - 0.9)) / 0.9); col = A_C if d[3] == 'A' else N_C
            for q in range(14):
                kk = clamp(k - q * 0.025); x = lerp(x0, x1, kk); y = lerp(y0, y1, kk) - math.sin(math.pi * kk) * abs(x1 - x0) * 0.25
                cr.new_path(); cr.arc(x, y, (18 - q) / sc * 0.8, 0, 2 * math.pi); cr.set_source_rgba(*(col if q else (1, 1, 1)), 0.9 - q * 0.06); cr.fill()
            if t >= tw_:
                kb = clamp((t - tw_) / 0.6)
                for rr in range(3): cr.new_path(); cr.arc(x1, y1, (40 + 260 * kb + rr * 40) / sc, 0, 2 * math.pi); cr.set_source_rgba(1, 0.85, 0.4, (1 - kb) * 0.8); cr.set_line_width(6 / sc); cr.stroke()
                blast(cr, x1, y1, t - tw_, sc, s['di'])
    for tw_, code, i in hits_before(t):                                       # scorch marks stay where the blasts landed
        x, y = crater_xy(code, i); age = t - tw_; rr = 0.9 * P
        g = cairo.RadialGradient(x, y, 0, x, y, rr * 1.6); g.add_color_stop_rgba(0, 0.08, 0.05, 0.03, 0.85); g.add_color_stop_rgba(0.55, 0.15, 0.09, 0.05, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        cr.new_path(); cr.arc(x, y, rr * 1.6, 0, 2 * math.pi); cr.set_source(g); cr.fill()
        ember = clamp(1 - age / 4.0) * (0.6 + 0.4 * math.sin(t * 13 + i))
        if ember > 0: glow(cr, x, y, rr * 1.2, (1, 0.45, 0.1), 0.7 * ember)
        for q in range(3):                                                    # lingering smoke wisps
            ph = (t * 0.35 + q / 3 + i * 0.13) % 1; cr.new_path(); cr.arc(x + math.sin(q * 2 + t) * rr * 0.6, y - ph * rr * 4, rr * (0.5 + ph), 0, 2 * math.pi)
            cr.set_source_rgba(0.35, 0.35, 0.38, 0.22 * (1 - ph)); cr.fill()
    for code in ASIA + NAM:                                                    # every team country carries its small ball
        x, y = mxy(*GEO['cent'][code]); r = 22 / sc * (1.0 if MODE == 'short' else 0.9)
        ball(cr, code, x, y - abs(math.sin(t * 4 + x)) * 4 / sc, max(r, 6), 'angry', 0, -0.5 if code in ASIA else 0.5)
    cr.restore()
    vignette(cr, 0.45)

def hud(cr, t):
    a, n = score_at(t); top = 120 if MODE == 'short' else 24; wd = W - 60 if MODE == 'short' else 900; x0 = (W - wd) / 2
    rrect(cr, x0, top, wd, 120, 30); cr.set_source_rgba(*NAVY, 0.88); cr.fill()
    for xx, col, nm, sc_ in ((x0 + wd * 0.2, N_C, TN, n), (x0 + wd * 0.8, A_C, TA, a)):
        ptext(cr, nm, xx, top + 42, 32, col, 1, fam='Poppins ExtraBold', sw=0, shadow=False); ptext(cr, str(sc_), xx, top + 104, 58, WHITE, 1, sw=0, shadow=False)
    mx = x0 + wd * 0.5; ptext(cr, 'SCORE', mx, top + 50, 26, GOLD, 1, fam='Poppins ExtraBold', sw=0, shadow=False); ptext(cr, 'VS', mx, top + 100, 44, WHITE, 1, sw=0, shadow=False)
def speaker_balls(cr, t, s):
    d = duel_of(s['di']); speak = s['who'] if s['kind'] == 'line' else None
    y = H - (560 if MODE == 'short' else 230); r = 120 if MODE == 'short' else 105
    for side, code, col, x in (('N', d[1], N_C, 170 if MODE == 'short' else 190), ('A', d[0], A_C, W - (170 if MODE == 'short' else 190))):
        e = lip(s, t) if speak == code else 0.0
        won = t >= win_time(s['di']) and s['key'].endswith('y')
        mood = ('happy' if (d[3] == side) else 'shock') if won else 'angry'
        k = ease_out(prog(t, s['t0'], s['t0'] + 0.35)) if s['kind'] == 'card' else 1
        xx = lerp(-200 if side == 'N' else W + 200, x, k)
        hit = win_time(s['di']) if (s['key'].endswith('y') and d[3] != side) else None
        md = 'sad' if (hit is not None and t >= hit + 0.6) else mood
        hurt_ball(cr, code, xx, y - e * 14, r, md, 0.03 * e, 0.6 if side == 'N' else -0.6, t, hit)
        if speak == code: draw_mouth(cr, xx, y - e * 14, r, e, md, 0.6 if side == 'N' else -0.6)
        rrect(cr, xx - 130, y + r + 14, 260, 54, 27); cr.set_source_rgb(*col); cr.fill(); ptext(cr, C[code][0], xx, y + r + 52, fit(cr, C[code][0], 30, 240), WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
def stat_panel(cr, t, s):
    i = s['di']; d = duel_of(i); vals, labs = d[8], d[9]
    pw = W - 80 if MODE == 'short' else 820; px = (W - pw) / 2; py = (310 if MODE == 'short' else 175)
    rrect(cr, px, py, pw, 250, 30); cr.set_source_rgba(*NAVY, 0.82); cr.fill()
    ptext(cr, d[2], W / 2, py + 54, fit(cr, d[2], 52, pw - 60), WHITE, 1, sw=8)
    vmax = max(vals)
    for j, (side, col) in enumerate((('N', N_C), ('A', A_C))):
        tv = value_time(i, side)
        if tv is None or t < tv - 0.05: continue
        k = ease_out(prog(t, tv - 0.05, tv + 0.6)); v = vals[0 if side == 'A' else 1]; bw = max(10, (pw - 340) * (v / vmax) * k)
        yy = py + 110 + j * 70; rrect(cr, px + 40, yy, bw, 44, 22); cr.set_source_rgb(*col); cr.fill()
        ptext(cr, labs[0 if side == 'A' else 1], px + 40 + bw + 16, yy + 36, 38, WHITE, clamp(k * 2), fam='Poppins ExtraBold', anchor='l', sw=6)
    tw_ = win_time(i)
    if t >= tw_ and s['key'].endswith('y'):
        win = d[3]; col = A_C if win == 'A' else N_C; txt = (TA if win == 'A' else TN) + ' SCORES!'
        kk = prog(t, tw_, tw_ + 0.22); s_ = lerp(2.4, 1, ease_out(kk))
        cr.save(); cr.translate(W / 2, py + 330); cr.rotate(-0.04); cr.scale(s_, s_); rrect(cr, -330, -60, 660, 100, 24); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
        ptext(cr, txt, 0, 20, fit(cr, txt, 60, 620), WHITE, 1, sw=0, shadow=False); cr.restore()
        f = 1 - prog(t, tw_, tw_ + 0.3)
        if f > 0: cr.set_source_rgba(*col, 0.25 * f); cr.paint()
def card_overlay(cr, t, s):
    i = s['di']; d = duel_of(i); k = ease_out(prog(t, s['t0'], s['t0'] + 0.25))
    head = 'FINAL DUEL' if i == len(ORDER) else f'DUEL {i}'
    cr.save(); cr.translate(W / 2, (520 if MODE == 'short' else 330)); sc_ = lerp(2.2, 1, k); cr.scale(sc_, sc_)
    ptext(cr, head, 0, 0, 110 if MODE == 'short' else 100, GOLD, clamp(k * 3), sw=14); cr.restore()
    tt = s['l0'] + 0.6
    if t >= tt:
        kk = pop_k(t, tt, 0.25); cr.save(); cr.translate(W / 2, (660 if MODE == 'short' else 450)); cr.scale(kk, kk); ptext(cr, d[2], 0, 0, fit(cr, d[2], 90, W - 120), WHITE, 1, sw=12); cr.restore()

SPARK = {}
def draw_ad(cr, t, s):
    if 'icon' not in SPARK: SPARK['icon'] = cairo.ImageSurface.create_from_png(os.path.join(DATA, 'sparkwit-icon.png'))
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, 0.36, 0.2, 0.95); g.add_color_stop_rgb(0.6, 0.62, 0.25, 0.95); g.add_color_stop_rgb(1, 1, 0.35, 0.55); cr.set_source(g); cr.paint()
    for j in range(30):
        a = j / 30 * 2 * math.pi + t * 0.3; cx, cy = W / 2, H * 0.45; cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + 2600 * math.cos(a), cy + 2600 * math.sin(a)); cr.line_to(cx + 2600 * math.cos(a + 0.08), cy + 2600 * math.sin(a + 0.08)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.06); cr.fill()
    for q in range(24): emoji(cr, '✨', (q * 173) % W, (q * 271 + t * 60) % H, 40 + q % 3 * 14, 0.6)
    rrect(cr, 40, 40 if MODE == 'long' else 140, 300, 70, 35); cr.set_source_rgba(0, 0, 0, 0.35); cr.fill(); ptext(cr, 'QUICK BREAK', 190, (88 if MODE == 'long' else 188), 34, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    tk = at(s, 'Quick') - 0.1; tq = at(s, 'wit') - 0.1; ts = at(s, 'Sparkwit') - 0.15; tt = at(s, 'trivia') - 0.1; td = at(s, 'Download') - 0.1
    tb = at(s, 'bio' if MODE == 'short' else 'description') - 0.15
    cxl = W / 2 if MODE == 'short' else W * 0.3; cxr = W / 2 if MODE == 'short' else W * 0.72
    if tk <= t < at(s, 'How') - 0.1: slam(cr, 'QUICK BREAK!', W / 2, H * 0.42, 140, WHITE, t, tk); emoji(cr, '⏸️', W / 2, H * 0.55, 160 * pop_k(t, tk, 0.3), 1)
    if tq <= t < ts: slam(cr, 'HOW QUICK IS YOUR WIT?', W / 2, H * 0.32, 84, WHITE, t, tq, maxw=W - 100)
    if t >= ts:
        k = pop_k(t, ts, 0.4); ic = SPARK['icon']; sz = (300 if MODE == 'short' else 280) * k; sc = sz / 512
        cr.save(); cr.translate(cxl, H * (0.245 if MODE == 'short' else 0.36)); cr.rotate(0.08 * math.sin(t * 3)); cr.scale(sc, sc); rrect(cr, -256, -256, 512, 512, 110); cr.clip(); cr.translate(-256, -256); cr.set_source_surface(ic, 0, 0); cr.paint(); cr.restore()
        slam(cr, 'SPARKWIT', cxl, H * (0.375 if MODE == 'short' else 0.66), 130, WHITE, t, ts + 0.1)
    if t >= tt:
        kk = ease_out(prog(t, tt, tt + 0.45)); y0 = lerp(H + 400, H * (0.615 if MODE == 'short' else 0.5), kk)
        cr.save(); cr.translate(cxr, y0); cr.rotate(-0.05); sc2 = 1.0 if MODE == 'short' else 0.95; cr.scale(sc2, sc2)
        rrect(cr, -250, -330, 500, 660, 60); cr.set_source_rgb(0.08, 0.08, 0.14); cr.fill()
        rrect(cr, -228, -306, 456, 612, 44); g2 = cairo.LinearGradient(0, -306, 0, 306); g2.add_color_stop_rgb(0, 0.45, 0.3, 1); g2.add_color_stop_rgb(1, 0.85, 0.35, 0.8); cr.set_source(g2); cr.fill()
        ptext(cr, 'GEOGRAPHY · ×3', 0, -250, 30, (1, 0.85, 0.3), 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        rrect(cr, -200, -220, 400, 120, 22); cr.set_source_rgb(1, 1, 1); cr.fill(); ptext(cr, 'Most people?', 0, -150, 40, INK, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        for j, (lab, ok) in enumerate((('India', True), ('USA', False), ('Mexico', False))):
            yy = -60 + j * 95; pick = ok and t >= tt + 1.0
            rrect(cr, -200, yy - 38, 400, 76, 38); cr.set_source_rgb(*((0.2, 0.8, 0.45) if pick else (1, 1, 1))); cr.fill(); ptext(cr, lab, 0, yy + 13, 36, WHITE if pick else INK, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        bar = clamp(1 - (t - tt) / 4.0); rrect(cr, -200, 250, 400 * bar, 16, 8); cr.set_source_rgb(1, 0.85, 0.3); cr.fill(); cr.restore()
    if t >= td:
        k = pop_k(t, td, 0.3); pulse = 1 + 0.05 * math.sin(t * 8); cr.save(); cr.translate(cxl if MODE == 'long' else W / 2, H * (0.855 if MODE == 'short' else 0.8)); cr.scale(k * pulse, k * pulse)
        rrect(cr, -330, -70, 660, 130, 65); cr.set_source_rgb(0.12, 0.85, 0.45); cr.fill(); ptext(cr, 'DOWNLOAD FREE', 0, 22, 64, WHITE, 1, sw=0, shadow=False); cr.restore()
    if t >= tb:
        k = pop_k(t, tb, 0.3); lab = 'LINK IN BIO' if MODE == 'short' else 'LINK IN THE DESCRIPTION'
        chip(cr, lab, cxl if MODE == 'long' else W / 2, H * (0.93 if MODE == 'short' else 0.93), 50, WHITE, INK, k, 1)
    if t < td: captions(cr, t, s, H - (180 if MODE == 'short' else 60))
    f = 1 - prog(t, s['t0'], s['t0'] + 0.15)
    if f > 0: cr.set_source_rgba(1, 1, 1, 0.7 * f); cr.paint()

def draw_adclip(cr, t, s):
    i = min(s['nf'], max(1, int((t - s['l0']) * FPS) + 1))
    img = cairo.ImageSurface.create_from_png(os.path.join(s['dir'], f'{i:04d}.png')); cr.set_source_surface(img, 0, 0); cr.paint()
    top = 140 if MODE == 'short' else 34
    rrect(cr, 40, top, 330, 70, 35); cr.set_source_rgba(0, 0, 0, 0.55); cr.fill(); ptext(cr, 'QUICK BREAK', 205, top + 48, 34, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    k = pop_k(t, s['l0'] + 0.8, 0.3) if t >= s['l0'] + 0.8 else 0
    if k > 0:
        lab = 'DOWNLOAD SPARKWIT · LINK IN BIO' if MODE == 'short' else 'DOWNLOAD SPARKWIT · LINK IN THE DESCRIPTION'
        y = H - (330 if MODE == 'short' else 70); pulse = 1 + 0.04 * math.sin(t * 7)
        cr.save(); cr.translate(W / 2, y); cr.scale(k * pulse, k * pulse); tw0 = 0
        cr.select_font_face('Poppins Black'); cr.set_font_size(46); wd = cr.text_extents(lab).x_advance + 90
        rrect(cr, -wd / 2, -50, wd, 92, 46); cr.set_source_rgb(0.12, 0.85, 0.45); cr.fill(); ptext(cr, lab, 0, 16, 46, WHITE, 1, sw=0, shadow=False); cr.restore()
        emoji(cr, '👆' if MODE == 'short' else '👇', W / 2 + wd / 2 * k + 30, y + 8 * math.sin(t * 8), 80 * k, 1)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.15)
    if f > 0: cr.set_source_rgba(1, 1, 1, 0.7 * f); cr.paint()
    fo = prog(t, s['l1'] - 0.05, s['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()
def hook_overlay(cr, t, s):
    code = s['who']; col = A_C if code in ASIA else N_C; hk = next(h for h in HOOK if h[0] == code)
    y = H - (620 if MODE == 'short' else 300); r = 200 if MODE == 'short' else 160; x = W / 2 if MODE == 'short' else (W * 0.7 if code in ASIA else W * 0.3)
    e = lip(s, t)
    ball(cr, code, x, y - e * 16, r, 'angry', 0.03 * e, 0); draw_mouth(cr, x, y - e * 16, r, e, 'angry', 0)
    rrect(cr, x - 150, y + r + 16, 300, 60, 30); cr.set_source_rgb(*col); cr.fill(); ptext(cr, C[code][0], x, y + r + 58, 36, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    team = ASIA if code in ASIA else NAM; mates = [c for c in team if c != code]
    for j, c in enumerate(mates):
        tn = at(s, C[c][1]) - 0.08
        if t >= tn: kk = pop_k(t, tn, 0.3); xx = W / 2 + (j - 1) * 300; ball(cr, c, xx, 470 + 8 * math.sin(t * 6 + j), 105 * kk, 'angry', 0, 0); chip(cr, C[c][0], xx, 600, 28, WHITE, col, kk, 1)
    tl = at(s, hk[2])
    if t >= tl - 0.1: slam(cr, hk[3], W / 2, (780 if MODE == 'short' else 470), 130 if MODE == 'short' else 120, col, t, tl - 0.1, maxw=W - 80)
def battle_overlay(cr, t, s):
    tw_ = at(s, 'Four') - 0.1; tv = at(s, 'versus') - 0.1
    slam(cr, TA, W * (0.5 if MODE == 'short' else 0.76), (560 if MODE == 'short' else 300), 140 if MODE == 'short' else 112, A_C, t, s['t0'] + 0.05)
    if t >= tv: slam(cr, 'vs', W / 2, (680 if MODE == 'short' else 300), 90, GOLD, t, tv)
    if t >= tv + 0.3: slam(cr, TN, W * (0.5 if MODE == 'short' else 0.24), (800 if MODE == 'short' else 300), 140 if MODE == 'short' else 112, N_C, t, tv + 0.3, maxw=W - 80)
    if t >= tw_: slam(cr, '4 vs 4 · 8 DUELS', W / 2, (960 if MODE == 'short' else 470), 70, WHITE, t, tw_, maxw=W - 80)
def tease_overlay(cr, t, s):
    cr.set_source_rgba(0, 0, 0, 0.35); cr.paint()
    yb = 520
    ptext(cr, '2 — 2', W / 2, yb, 170, WHITE, pop_k(t, s['l0']), sw=16)
    tm = at(s, 'Four') - 0.1
    if t >= tm: slam(cr, 'HALF TIME', W / 2, yb + 160, 110, GOLD, t, tm)
    if t >= at(s, 'duels') - 0.1:
        kk = pop_k(t, at(s, 'duels') - 0.1, 0.3); cr.save(); cr.translate(W / 2, yb + 290); cr.scale(kk, kk); cr.rotate(-0.03)
        rrect(cr, -330, -66, 660, 104, 26); cr.set_source_rgb(0.75, 0.1, 0.1); cr.fill(); ptext(cr, '4 MORE DUELS', 0, 18, 66, WHITE, 1, sw=0, shadow=False); cr.restore()
    ta = at(s, 'after') - 0.1
    if t >= ta: ptext(cr, 'AFTER THIS QUICK BREAK', W / 2, yb + 440, fit(cr, 'AFTER THIS QUICK BREAK', 58, W - 160), WHITE, pop_k(t, ta), sw=9); emoji(cr, '⏩', W / 2, yb + 530, 90 * pop_k(t, ta), 1)
    for side, team in (('N', NAM), ('A', ASIA)):
        for j, code in enumerate(team):
            x = (110 if side == 'N' else W - 110) + (j % 2) * (150 if side == 'N' else -150); y = H - 640 + (j // 2) * 170
            hurt_ball(cr, code, x, y, 72, 'angry', 0, 0.5 if side == 'N' else -0.5, t)
def end_overlay(cr, t, s):
    if s['kind'] in ('end1', 'end2'):
        code = s['who']; y = H - 640; r = 210
        e = lip(s, t); md = 'shock' if s['kind'] == 'end1' else 'happy'
        hurt_ball(cr, code, W / 2, y - e * 16, r, md, 0.03 * e, 0, t); draw_mouth(cr, W / 2, y - e * 16, r, e, md, 0)
        if s['kind'] == 'end1':
            tt = at(s, 'Four')
            if t >= tt: ptext(cr, f'{TIE} — {TIE}', W / 2, 640, 150, WHITE, pop_k(t, tt), sw=16)
        else:
            tc = at(s, 'comments') - 0.1
            if t >= tc: emoji(cr, '💬', W / 2 + 260, y - 220, 140 * pop_k(t, tc), 1)
        return
    cr.set_source_rgba(0, 0, 0, 0.45); cr.paint()
    slam(cr, "IT'S A TIE!", W / 2, 470, 140, GOLD, t, s['t0'])
    ptext(cr, f'{TA}  {TIE} — {TIE}  {TN}', W / 2, 590, fit(cr, f'{TA}  {TIE} — {TIE}  {TN}', 54, W - 80), WHITE, 1, sw=9)
    tl = at(s, 'liked') - 0.15
    if t >= tl: kk = pop_k(t, tl); cr.save(); cr.translate(W / 2, 700); cr.scale(kk, kk); ptext(cr, 'MOST-LIKED COMMENT WINS!', 0, 0, 60, WHITE, 1, sw=9); cr.restore()
    tc = at(s, 'Comment') - 0.1
    if t >= tc:
        for j, (team, nm, col) in enumerate(((NAM, 'TEAM EUROPE', N_C), (ASIA, 'TEAM ASIA', A_C))):
            k = pop_k(t, tc + j * 0.25, 0.3); x = W * (0.27 + 0.46 * j); y = 1000
            cr.save(); cr.translate(x, y); cr.scale(k, k); rrect(cr, -240, -150, 480, 300, 34); cr.set_source_rgba(*col, 0.35); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(7); cr.stroke()
            for q, c in enumerate(team): hurt_ball(cr, c, -165 + q * 110, -40 - abs(math.sin(t * 5 + q + j)) * 10, 50, 'angry', 0, 0, t)
            ptext(cr, nm, 0, 100, fit(cr, nm, 44, 440), WHITE, 1, sw=7); cr.restore()
    ts_ = at(s, 'subscribe') - 0.1
    if t >= ts_: S.subscribe(cr, t, ts_, W / 2 - 60, 1380, 1.0)

# ---------- frame ----------
TMP = {}
def frame_core(cr, t):
    s = next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1])
    if s['kind'] == 'ad': draw_ad(cr, t, s); return
    if s['kind'] == 'adclip': draw_adclip(cr, t, s); return
    draw_map(cr, t, s)
    if s['kind'] == 'hook': hook_overlay(cr, t, s)
    elif s['kind'] == 'battle': battle_overlay(cr, t, s)
    elif s['kind'] == 'tease': tease_overlay(cr, t, s)
    elif s['kind'] in ('end1', 'end2', 'cta'): end_overlay(cr, t, s)
    else:
        speaker_balls(cr, t, s)
        if s['kind'] == 'card': card_overlay(cr, t, s)
        else: stat_panel(cr, t, s)
    if s['kind'] not in ('hook', 'battle') and not (s['kind'] == 'cta' and MODE == 'long'): hud(cr, t)
    if s['kind'] != 'cta': captions(cr, t, s, H - (190 if MODE == 'short' else 70))
    fo = prog(t, SEGS[-1]['t1'] - 0.6, SEGS[-1]['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()
def frame(cr, t):
    idx = next((n for n, x in enumerate(SEGS) if x['t0'] <= t < x['t1']), len(SEGS) - 1); s = SEGS[idx]; dt = t - s['t0']
    if idx > 0 and dt < 0.14 and s['kind'] in ('card', 'ad', 'adclip', 'end1', 'battle', 'tease'):      # whip-pan into big moments
        if 'surf' not in TMP: TMP['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        sf = TMP['surf']; c2 = cairo.Context(sf); c2.set_operator(cairo.OPERATOR_CLEAR); c2.paint(); c2.set_operator(cairo.OPERATOR_OVER); frame_core(c2, t); sf.flush()
        k = 1 - dt / 0.14; sgn = -1 if idx % 2 else 1; cr.set_source_rgb(0, 0, 0); cr.paint()
        for q in range(6): cr.set_source_surface(sf, sgn * k * (W * 0.24 - q * W * 0.04), 0); cr.paint_with_alpha(0.22 if q < 5 else 1.0 - 0.6 * k)
        return
    frame_core(cr, t)

def render_chunk(args):
    i0, i1, path = args
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): cr.identity_matrix(); cr.reset_clip(); frame(cr, i / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait(); return path

def main():
    global SEGS
    codes = set(C)
    for c in codes: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(DATA, 'flags', c + '.png'))
    load_geo(); build_map()
    SEGS, audio, dur = build()
    for s in SEGS: print(f"{s['key']:7} {s['t0']:7.2f}-{s['t1']:7.2f}")
    print('dur', round(dur, 2))
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); cr.reset_clip(); frame(cr, float(ts)); surf.write_to_png(f'{OUT}/pv_{ts}.png')
        return
    n = int(dur * SR); v = np.zeros(n)
    for t0, sig in audio: i = int(t0 * SR); v[i:i + len(sig)] += sig[:n - i]
    ev = [('boom', 0.0)]
    for s in SEGS:
        if s['kind'] in ('card', 'ad', 'adclip', 'battle', 'tease'): ev.append(('whoosh', max(0, s['t0'] - 0.25)))
        if s['kind'] == 'line' and s['key'].endswith('y'): tw_ = win_time(s['di']); ev += [('whoosh', tw_ - 0.9), ('boom', tw_), ('boom', tw_ + 0.14), ('ding', tw_ + 0.4)]
    S.W, S.H, S.SR = W, H, SR   # one sample rate for voices and mix (was 44.1k vs 48k)
    S.write_wav(f'{OUT}/mix.wav', S.sfx_track(dur, ev, v, 0.0))
    nfr = int(dur * FPS); workers = os.cpu_count() or 4; b = np.linspace(0, nfr, workers * 3 + 1).astype(int)
    parts = [(int(x), int(y), f'{OUT}/part{k:02d}.mp4') for k, (x, y) in enumerate(zip(b[:-1], b[1:]))]
    with Pool(workers) as p: done = p.map(render_chunk, parts)
    open(f'{OUT}/parts.txt', 'w').write(''.join(f"file '{os.path.abspath(d)}'\n" for d in done))
    name = 'asia-vs-europe-4v4.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/{name}'], check=True)
    for d in done: os.remove(d)
    print('done')
if __name__ == '__main__':
    main()
