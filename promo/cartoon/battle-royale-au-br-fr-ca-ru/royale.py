# GeoBall Wars: BATTLE ROYALE - Australia vs Brazil vs France vs Canada vs Russia (9:16 Short).
#   python3 royale.py <data_dir> <out_dir> [--preview t,...]
# Five countries on one world map. Each round every survivor says its number (shown on the spoken word); the round leader
# fires a comet at last place: blast, crater, camera shake, the loser is greyed out with bandages. Before the final, a
# Sparkwit ad break ("the final showdown is right after this quick break"). Word-synced voices, natural pauses kept.
import os, sys, json, math, subprocess, cairo, numpy as np
from multiprocessing import Pool
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, chip, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, ease_io, hexc, SR
from canada import rings
import china as CH, time as _time

DATA, OUT = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
NAVY = (0.03, 0.05, 0.14); OCEAN = (0.04, 0.15, 0.34); GREY = (0.42, 0.42, 0.46)
NARR = ('en-US-GuyNeural', '+8%')
# code: (ON-SCREEN NAME, Natural Earth name, voice, colour)
C = {'au': ('AUSTRALIA', 'Australia', 'en-AU-WilliamNeural', hexc('#FFB81C')[:3]),
     'br': ('BRAZIL', 'Brazil', 'pt-BR-AntonioNeural', hexc('#12B05A')[:3]),
     'fr': ('FRANCE', 'France', 'fr-FR-RemyMultilingualNeural', hexc('#2F6BFF')[:3]),
     'ca': ('CANADA', 'Canada', 'en-CA-LiamNeural', hexc('#E8283C')[:3]),
     'ru': ('RUSSIA', 'Russia', 'bg-BG-BorislavNeural', hexc('#8E5CFF')[:3])}
ALL = ['au', 'br', 'fr', 'ca', 'ru']
# Sources: coastline CIA World Factbook; life expectancy World Bank 2023 (Russia 73.2), CIA 2023 est. (Brazil 76.1), ABS 2021-23
# (Australia ~83.1), Statistics Canada 2023 (81.7); Paris 2024 medal table (IOC); gold mine production 2024 USGS MCS 2025.
# round: (title, spoken card, [(code, line, cue word, value, label)], out code, leader code, narrator out-line, bar baseline)
ROUNDS = [
 ('COASTLINE', "Round one: coastline!", [
    ('fr', "Almost five thousand kilometres of coast!", 'five', 4853, '4,853 KM'),
    ('br', "Seven and a half thousand kilometres!", 'Seven', 7491, '7,491 KM'),
    ('au', "Twenty five thousand kilometres, mate!", 'Twenty', 25760, '25,760 KM'),
    ('ru', "Over thirty seven thousand!", 'thirty', 37653, '37,653 KM'),
    ('ca', "Two hundred and two thousand! Sorry, eh!", 'Two', 202080, '202,080 KM')], 'fr', 'ca', "France, you're out!", 0),
 ('LIFE EXPECTANCY', "Round two: life expectancy!", [
    ('ru', "Russians live to about seventy three.", 'seventy', 73.2, '~73 YEARS'),
    ('br', "Brazilians, about seventy six!", 'seventy', 76.1, '~76 YEARS'),
    ('ca', "Canadians, about eighty two!", 'eighty', 81.7, '~82 YEARS'),
    ('au', "Aussies live to eighty three, mate!", 'eighty', 83.1, '~83 YEARS')], 'ru', 'au', "Russia, you're out!", 60),
 ('OLYMPIC GOLDS IN PARIS', "Round three: Olympic golds in Paris!", [
    ('br', "Three gold medals in Paris!", 'Three', 3, '3 GOLDS'),
    ('ca', "Nine golds in Paris!", 'Nine', 9, '9 GOLDS'),
    ('au', "Eighteen golds, mate! Oi oi oi!", 'Eighteen', 18, '18 GOLDS')], 'br', 'au', "Brazil, you're out!", 0),
 ('GOLD MINING', "Final round: gold mining!", [
    ('ca', "Two hundred tonnes of gold a year!", 'Two', 200, '200 TONNES'),
    ('au', "Two hundred and ninety tonnes, mate!", 'Two', 290, '290 TONNES')], 'ca', 'au', "Canada, you're out! Australia wins it all!", 0),
]
AD_BEFORE_FINAL = True
HOOK1 = ('au', "G'day! Five giants, one map. Only one survives!")
HOOK2 = "Australia! Brazil! France! Canada! Russia! Lose a round, and you're out!"
TEASE = "Australia versus Canada! The final showdown is right after this quick break!"
END = [('au', "Too easy, mate! Last one standing!"), ('ca', "Sorry… good game, eh.")]
CTA = "Australia survives! Do you agree? Comment your country, and subscribe!"
RANKING = ['au', 'ca', 'br', 'ru', 'fr']                       # final order (1st..5th), follows the eliminations

# ---------- world map (centred on 10°E) ----------
LON0, LON1, LAT0, LAT1 = -172.0, 182.0, -50.0, 82.0
P = 22
MW, MH = int((LON1 - LON0) * P), int((LAT1 - LAT0) * P)
def sx(lon): return ((lon - 10 + 180) % 360) - 180
def mxy(lon_s, lat): return (lon_s - LON0) * P, (LAT1 - lat) * P
GEO = {}
NM2CODE = {v[1]: k for k, v in C.items()}
def load_geo():
    feats = json.load(open(os.path.join(DATA, 'countries_50m.geojson')))['features']
    polys = []
    for f in feats:
        nm = f['properties']['NAME']
        for r in rings(f['geometry']):
            if len(r) < 3: continue
            lon = np.array([p[0] for p in r], float); lat = np.array([p[1] for p in r], float)
            s_ = np.degrees(np.unwrap(np.radians(sx(lon)))); polys.append((nm, s_, lat))
    GEO['polys'] = polys
    GEO['cent'] = {'ca': (sx(-100), 58), 'ru': (sx(95), 62), 'au': (sx(134), -25), 'br': (sx(-52), -11), 'fr': (sx(2.4), 46.6)}
    GEO['bb'] = {'ca': (sx(-138), sx(-55), 43, 72), 'ru': (sx(30), sx(178), 44, 76), 'au': (sx(113), sx(154), -40, -11),
                 'br': (sx(-74), sx(-34), -34, 5), 'fr': (sx(-5), sx(8.5), 42.3, 51.2)}
def ring_path(cr, s_, lat, off=0.0):
    x, y = mxy(s_[0] + off, lat[0]); cr.move_to(x, y)
    for a, b in zip(s_[1:], lat[1:]): x, y = mxy(a + off, b); cr.line_to(x, y)
    cr.close_path()
def build_map():
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, MW, MH); cr = cairo.Context(surf)
    cr.set_source_rgb(*OCEAN); cr.paint()
    cr.set_source_rgba(1, 1, 1, 0.07); cr.set_line_width(2)
    for lo in range(-170, 181, 10): x, _ = mxy(lo, 0); cr.move_to(x, 0); cr.line_to(x, MH); cr.stroke()
    for la in range(-50, 85, 10): _, y = mxy(0, la); cr.move_to(0, y); cr.line_to(MW, y); cr.stroke()
    for nm, s_, lat in GEO['polys']:
        code = NM2CODE.get(nm); col = C[code][3] if code else (0.78, 0.74, 0.6)
        for off in (-360, 0, 360):
            if s_.max() + off < LON0 - 5 or s_.min() + off > LON1 + 5: continue
            cr.new_path(); ring_path(cr, s_, lat, off)
            cr.set_source_rgb(*([c * 0.88 for c in col] if code else col)); cr.fill_preserve(); cr.set_source_rgba(0.1, 0.1, 0.12, 0.6); cr.set_line_width(1.6); cr.stroke()
    GEO['map'] = surf
def country_path(cr, code):
    nm = C[code][1]
    for n, s_, lat in GEO['polys']:
        if n != nm: continue
        for off in (-360, 0, 360):
            if s_.max() + off < LON0 - 5 or s_.min() + off > LON1 + 5: continue
            ring_path(cr, s_, lat, off)

# ---------- voices: proven pipeline (natural pauses kept, only lead/tail silence trimmed) ----------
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
def build():
    os.makedirs(OUT, exist_ok=True); segs, audio, t = [], [], 0.0
    def say(key, who, txt, tail, **kw):
        nonlocal t
        v, r = (C[who][2], '+4%') if who else NARR
        sig, words = voice_line(txt, v, r); sig = sig.astype(float); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
        segs.append(dict(key=key, who=who, text=txt, t0=t, l0=t, l1=t + len(sig) / SR, words=[(t + a, t + b, x) for a, b, x in words], **kw))
        audio.append((t, sig)); t += len(sig) / SR + tail; segs[-1]['t1'] = t
    say('h1', HOOK1[0], HOOK1[1], 0.15, kind='hook')
    say('h2', None, HOOK2, 0.4, kind='roll')
    for r, (ttl, card, lines, out, lead, outline, base) in enumerate(ROUNDS):
        if r == len(ROUNDS) - 1 and AD_BEFORE_FINAL:
            say('tease', None, TEASE, 0.5, kind='tease')
            import wave
            td = os.path.join(DATA, '..', 'trailer'); fd = os.path.join(td, 'fr_short'); nf = len([f for f in os.listdir(fd) if f.endswith('.png')])
            with wave.open(os.path.join(td, 'cut.wav')) as wv: sig = np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768
            sig = sig / max(1e-6, np.abs(sig).max()) * 0.75
            t += 0.2; segs.append(dict(key='ad', kind='adclip', who=None, text='', t0=t - 0.2, l0=t, l1=t + nf / FPS, t1=t + nf / FPS + 0.3, words=[], nf=nf, dir=fd))
            audio.append((t, sig)); t += nf / FPS + 0.3
        say(f'r{r}c', None, card, 0.15, kind='card', rd=r)
        for j, (code, line, cue, val, lab) in enumerate(lines):
            say(f'r{r}l{j}', code, line, 0.2, kind='line', rd=r, li=j)
        say(f'r{r}o', None, outline, 1.4, kind='out', rd=r)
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
def out_time(r): return at(seg(f'r{r}o'), 'out')
def value_time(r, j): s = seg(f'r{r}l{j}'); return at(s, ROUNDS[r][2][j][2])
def outs_before(t):
    """[(time, loser, leader, round)] for every elimination blast that has landed by t."""
    return [(out_time(r), ROUNDS[r][3], ROUNDS[r][4], r) for r in range(len(ROUNDS)) if t >= out_time(r)]
def alive(t): dead = {o[1] for o in outs_before(t)}; return [c for c in ALL if c not in dead]
def is_out(code, t): return any(o[1] == code for o in outs_before(t))

# ---------- camera ----------
def union(codes, padx=16, pady=12):
    bbs = [GEO['bb'][c] for c in codes]; x0, x1 = min(b[0] for b in bbs), max(b[1] for b in bbs); y0, y1 = min(b[2] for b in bbs), max(b[3] for b in bbs)
    return ((x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0 + padx, (y1 - y0 + pady) * W / H, 34))
def view_for(t, s):
    k = s['kind']
    if k in ('hook', 'roll', 'cta', 'end1', 'end2', 'adclip'): return (5, 16, 340)
    if k == 'tease': return union(['au', 'ca'])
    r = s['rd']
    if k == 'card': return union([c[0] for c in ROUNDS[r][2]])
    if k == 'line': return union([s['who']], 14, 10)
    if k == 'out': return union([ROUNDS[r][3], ROUNDS[r][4]])
def cam_at(t):
    s = next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1]); idx = SEGS.index(s)
    v1 = view_for(t, s); v0 = view_for(t, SEGS[idx - 1]) if idx else v1
    k = ease_io(prog(t, s['t0'], s['t0'] + 1.0)); v = tuple(lerp(a, b, k) for a, b in zip(v0, v1))
    span = v[2] * (1 - 0.06 * prog(t, s['t0'], s['t1']))
    return v[0] + 0.6 * math.sin(t * 0.9) + 0.3 * math.sin(t * 2.1), v[1] + 0.4 * math.sin(t * 1.3 + 1), span
def apply_cam(cr, t):
    lon, lat, span = cam_at(t); sc = W / (span * P); cx, cy = mxy(lon, lat)
    sh = 0.0
    for tw_, _, _, _ in outs_before(t): sh = max(sh, 1 - (t - tw_) / 0.6)
    ox, oy = (sh * 28 * math.sin(t * 91), sh * 24 * math.cos(t * 73)) if sh > 0 else (0, 0)
    cr.translate(W / 2 + ox, H / 2 + 60 + oy); cr.rotate(0.004 * math.sin(t * 0.8) + sh * 0.012 * math.sin(t * 57)); cr.scale(sc, sc); cr.translate(-cx, -cy)
    return sc

# ---------- drawing helpers ----------
def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
def vignette(cr, a=0.5):
    g = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.35, W / 2, H / 2, max(W, H) * 0.65); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()
def mouth(s, t):
    e = 0.0
    for a_, b_, _ in s['words']:
        if a_ - 0.02 <= t <= b_ + 0.05: e = max(e, math.sin(math.pi * clamp((t - a_) / max(0.12, min(0.3, b_ - a_)))))
    return e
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
    ups = [x[2].upper() for x in g]; size = 64; cr.select_font_face('Poppins Black'); cr.set_font_size(size); sp = cr.text_extents(' ').x_advance * 1.6
    ci = max([j for j, x in enumerate(g) if x[0] <= t + 0.02] or [0]); wds = [cr.text_extents(u).x_advance * 1.08 for u in ups]
    total = sum(wds) + sp * (len(ups) - 1); sc = min(1.0, (W - 80) / total); cr.save(); cr.translate(W / 2, y); cr.scale(sc, sc); x = -total / 2
    for j, (u, wd) in enumerate(zip(ups, wds)):
        if g[j][0] > t + 0.02: break
        cr.save(); cr.translate(x + wd / 2, 0)
        if j == ci: kk = 1 + 0.14 * math.sin(math.pi * clamp((t - g[j][0]) / 0.18)); cr.scale(kk, kk)
        ptext(cr, u, 0, 0, size, GOLD if j == ci else WHITE, 1, sw=10); cr.restore(); x += wd + sp
    cr.restore()
def blast(cr, x, y, age, sc, seed):
    """Cartoon explosion where a comet lands: flash, fireball, flying debris, rising smoke."""
    if age > 2.2: return
    if age < 0.12: glow(cr, x, y, 420 / sc, (1, 1, 0.9), 0.9 * (1 - age / 0.12))
    kf = clamp(age / 0.45); fr = (50 + 190 * ease_out(kf)) / sc; fa = clamp(1 - (age - 0.25) / 0.6)
    if fa > 0:
        g = cairo.RadialGradient(x, y, 0, x, y, fr); g.add_color_stop_rgba(0, 1, 0.97, 0.75, fa); g.add_color_stop_rgba(0.35, 1, 0.7, 0.15, fa); g.add_color_stop_rgba(0.75, 0.9, 0.25, 0.05, fa * 0.8); g.add_color_stop_rgba(1, 0.4, 0.05, 0, 0)
        cr.new_path(); cr.arc(x, y, fr, 0, 2 * math.pi); cr.set_source(g); cr.fill()
    for q in range(18):
        a = (q * 2.39996 + seed) % (2 * math.pi); v = (260 + (q * 37 % 9) * 45) / sc; tt = min(age, 1.1)
        dx = math.cos(a) * v * tt; dy = -abs(math.sin(a)) * v * tt * 1.1 + 520 / sc * tt * tt; al = clamp(1 - age / 1.1)
        if al <= 0: continue
        cr.new_path(); cr.arc(x + dx, y + dy, (7 - q % 3 * 2) / sc, 0, 2 * math.pi); cr.set_source_rgba(*((1, 0.6, 0.15) if q % 3 == 0 else (0.25, 0.2, 0.18)), al); cr.fill()
    for q in range(9):
        k = clamp((age - 0.15) / 2.0)
        if k <= 0: continue
        a = q / 9 * 2 * math.pi + seed; rr = (40 + 90 * k) / sc; d = (30 + 120 * k) / sc
        cr.new_path(); cr.arc(x + math.cos(a) * d, y + math.sin(a) * d * 0.6 - 140 * k / sc, rr, 0, 2 * math.pi); cr.set_source_rgba(0.3, 0.3, 0.33, 0.45 * (1 - k)); cr.fill()
def bandages(cr, x, y, r, n):
    spots = [(0.48, -0.55, 0.6), (-0.55, 0.4, -0.5), (0.2, 0.62, 0.3)]
    for j in range(min(n, len(spots))):
        bx, by, ang = spots[j]; cr.save(); cr.translate(x + bx * r, y + by * r); cr.rotate(ang)
        for rot in (0.7, -0.7):
            cr.save(); cr.rotate(rot); rrect(cr, -r * 0.28, -r * 0.075, r * 0.56, r * 0.15, r * 0.07); cr.set_source_rgb(0.97, 0.84, 0.66); cr.fill_preserve()
            cr.set_source_rgba(0.45, 0.3, 0.2, 0.8); cr.set_line_width(max(1.5, r * 0.018)); cr.stroke()
            rrect(cr, -r * 0.08, -r * 0.075, r * 0.16, r * 0.15, r * 0.03); cr.set_source_rgb(0.9, 0.72, 0.55); cr.fill(); cr.restore()
        cr.restore()
def country_ball(cr, code, x, y, r, mood, squash, look, t, hit_t=None):
    """A ball; eliminated balls are greyed and bandaged; a fresh hit recoils, flashes red and sees stars."""
    dx = 0.0; flash = 0.0
    if hit_t is not None and t >= hit_t:
        a = t - hit_t; dx = math.sin(a * 40) * 26 * max(0, 1 - a / 0.6); flash = max(0, 1 - a / 0.5)
    dead = is_out(code, t) and (hit_t is None or t >= hit_t + 0.35)
    ball(cr, code, x + dx, y, r, 'sad' if dead else mood, squash, look)
    if dead:
        cr.new_path(); cr.arc(x + dx, y, r, 0, 2 * math.pi); cr.set_source_rgba(0.25, 0.25, 0.3, 0.45); cr.fill(); bandages(cr, x + dx, y, r, 2)
    if flash > 0: cr.new_path(); cr.arc(x + dx, y, r, 0, 2 * math.pi); cr.set_source_rgba(1, 0.1, 0.05, 0.5 * flash); cr.fill()
    if hit_t is not None and hit_t <= t < hit_t + 1.6:
        a = t - hit_t
        if a < 0.5: emoji(cr, '💥', x + dx, y - r * 0.2, r * 1.6 * pop_k(t, hit_t, 0.2), clamp(1 - a / 0.5))
        for q in range(3):
            ang = t * 5 + q * 2.09; emoji(cr, '⭐', x + dx + math.cos(ang) * r * 0.8, y - r * 1.15 + math.sin(ang) * r * 0.2, r * 0.3, clamp(1.6 - a))
def crater_xy(code):
    cx, cy = GEO['cent'][code]; return mxy(cx + (3 if code == 'ru' else 0), cy)

# ---------- map layer ----------
def draw_map(cr, t, s):
    cr.set_source_rgb(*OCEAN); cr.paint()
    cr.save(); sc = apply_cam(cr, t)
    cr.set_source_surface(GEO['map'], 0, 0); cr.paint()
    for tw_, code, lead, r in outs_before(t):                                 # knocked-out land turns ashen, with a scorch mark
        k = clamp((t - tw_ - 0.3) / 0.8); cr.new_path(); country_path(cr, code); cr.set_source_rgba(0.2, 0.2, 0.24, 0.72 * k); cr.fill()
        x, y = crater_xy(code); rr = (2.2 if code in ('ru', 'ca', 'au', 'br') else 0.9) * P
        g = cairo.RadialGradient(x, y, 0, x, y, rr * 1.6); g.add_color_stop_rgba(0, 0.08, 0.05, 0.03, 0.85); g.add_color_stop_rgba(0.55, 0.15, 0.09, 0.05, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        cr.new_path(); cr.arc(x, y, rr * 1.6, 0, 2 * math.pi); cr.set_source(g); cr.fill()
        ember = clamp(1 - (t - tw_) / 4.0) * (0.6 + 0.4 * math.sin(t * 13 + r))
        if ember > 0: glow(cr, x, y, rr * 1.2, (1, 0.45, 0.1), 0.7 * ember)
        for q in range(3):
            ph = (t * 0.35 + q / 3 + r * 0.13) % 1; cr.new_path(); cr.arc(x + math.sin(q * 2 + t) * rr * 0.6, y - ph * rr * 4, rr * (0.5 + ph), 0, 2 * math.pi)
            cr.set_source_rgba(0.35, 0.35, 0.38, 0.22 * (1 - ph)); cr.fill()
    if s['kind'] == 'line':                                                   # pulsing highlight on the speaker's land
        cr.new_path(); country_path(cr, s['who']); col = C[s['who']][3]; cr.set_source_rgba(*[min(1, c * 1.25) for c in col], 0.45 + 0.25 * math.sin(t * 6)); cr.fill_preserve()
        cr.set_source_rgba(1, 1, 1, 0.9); cr.set_line_width(3 / sc); cr.stroke()
    if s['kind'] == 'out':                                                    # comet from the round leader to last place
        r = s['rd']; loser, lead = ROUNDS[r][3], ROUNDS[r][4]; tw_ = out_time(r)
        (x0, y0), (x1, y1) = mxy(*GEO['cent'][lead]), crater_xy(loser)
        if t >= tw_ - 0.9:
            k = clamp((t - (tw_ - 0.9)) / 0.9); col = C[lead][3]
            for q in range(14):
                kk = clamp(k - q * 0.025); x = lerp(x0, x1, kk); y = lerp(y0, y1, kk) - math.sin(math.pi * kk) * math.hypot(x1 - x0, y1 - y0) * 0.25
                cr.new_path(); cr.arc(x, y, (20 - q) / sc * 0.8, 0, 2 * math.pi); cr.set_source_rgba(*(col if q else (1, 1, 1)), 0.9 - q * 0.06); cr.fill()
        if t >= tw_:
            kb = clamp((t - tw_) / 0.6)
            for rr in range(3): cr.new_path(); cr.arc(x1, y1, (40 + 260 * kb + rr * 40) / sc, 0, 2 * math.pi); cr.set_source_rgba(1, 0.85, 0.4, (1 - kb) * 0.8); cr.set_line_width(6 / sc); cr.stroke()
            blast(cr, x1, y1, t - tw_, sc, r * 3 + 1)
    for code in ALL:                                                          # small ball on every contender's land
        x, y = mxy(*GEO['cent'][code]); r = max(6, 22 / sc)
        if is_out(code, t): ball(cr, code, x, y, r, 'sad', 0, 0); cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgba(0.2, 0.2, 0.25, 0.55); cr.fill()
        else: ball(cr, code, x, y - abs(math.sin(t * 4 + x)) * 4 / sc, r, 'angry', 0, 0)
    cr.restore()
    vignette(cr, 0.45)

# ---------- overlays ----------
def alive_bar(cr, t):
    """Top HUD: who is still alive, and the round."""
    top = 110; rrect(cr, 30, top, W - 60, 150, 32); cr.set_source_rgba(*NAVY, 0.88); cr.fill()
    s = next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1]); r = s.get('rd')
    lab = 'BATTLE ROYALE' if r is None else ('FINAL ROUND' if r == len(ROUNDS) - 1 else f'ROUND {r + 1} OF {len(ROUNDS)}')
    ptext(cr, lab, W / 2, top + 38, 30, GOLD, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    for j, code in enumerate(ALL):
        x = 130 + j * (W - 260) / 4; dead = is_out(code, t)
        ball(cr, code, x, top + 92, 34, 'sad' if dead else 'angry', 0, 0)
        if dead:
            cr.new_path(); cr.arc(x, top + 92, 34, 0, 2 * math.pi); cr.set_source_rgba(0.1, 0.1, 0.12, 0.6); cr.fill()
            for d in (1, -1): cr.move_to(x - 26, top + 92 - 26 * d); cr.line_to(x + 26, top + 92 + 26 * d)
            cr.set_source_rgb(0.95, 0.15, 0.15); cr.set_line_width(8); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
def stat_panel(cr, t, r, s):
    ttl, card, lines, out, lead, outline, base = ROUNDS[r]
    n = len(lines); pw = W - 80; px = 40; py = 290; ph = 96 + n * 64
    rrect(cr, px, py, pw, ph, 30); cr.set_source_rgba(*NAVY, 0.84); cr.fill()
    ptext(cr, ttl, W / 2, py + 56, fit(cr, ttl, 50, pw - 60), WHITE, 1, sw=8)
    vmax = max(l[3] for l in lines); tw_ = out_time(r)
    for j, (code, line, cue, val, lab) in enumerate(lines):
        yy = py + 84 + j * 64; tv = value_time(r, j)
        ball(cr, code, px + 46, yy + 24, 24, 'sad' if (code == out and t >= tw_) else 'angry', 0, 0)
        if t < tv - 0.05: continue
        k = ease_out(prog(t, tv - 0.05, tv + 0.6)); frac = (val - base) / (vmax - base); bw = max(12, (pw - 400) * frac * k)
        col = (0.85, 0.15, 0.15) if (code == out and t >= tw_) else C[code][3]
        rrect(cr, px + 82, yy + 4, bw, 40, 20); cr.set_source_rgb(*col); cr.fill()
        ptext(cr, lab, px + 82 + bw + 14, yy + 36, 34, WHITE, clamp(k * 2), fam='Poppins ExtraBold', anchor='l', sw=6)
        if code == out and t >= tw_:
            kk = pop_k(t, tw_, 0.25); cr.save(); cr.translate(px + pw - 70, yy + 24); cr.scale(kk, kk); cr.rotate(-0.1)
            rrect(cr, -54, -24, 108, 48, 12); cr.set_source_rgb(0.85, 0.1, 0.1); cr.fill(); ptext(cr, 'OUT', 0, 14, 34, WHITE, 1, sw=0, shadow=False); cr.restore()
def speaker(cr, t, s):
    code = s['who']; e = mouth(s, t); x, y, r = W / 2, H - 560, 175
    k = ease_out(prog(t, s['t0'], s['t0'] + 0.3)); xx = lerp(W + 250, x, k)
    g = cairo.RadialGradient(xx, y, 0, xx, y, 330); g.add_color_stop_rgba(0, *C[code][3], 0.45); g.add_color_stop_rgba(1, *C[code][3], 0); cr.set_source(g); cr.paint()
    country_ball(cr, code, xx, y - e * 28, r, 'angry', 0.05 * e, 0, t)
    rrect(cr, xx - 150, y + r + 14, 300, 58, 29); cr.set_source_rgb(*C[code][3]); cr.fill(); ptext(cr, C[code][0], xx, y + r + 55, fit(cr, C[code][0], 34, 270), WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
def card_overlay(cr, t, s):
    r = s['rd']; k = ease_out(prog(t, s['t0'], s['t0'] + 0.25)); head = 'FINAL ROUND' if r == len(ROUNDS) - 1 else f'ROUND {r + 1}'
    cr.save(); cr.translate(W / 2, 560); sc_ = lerp(2.2, 1, k); cr.scale(sc_, sc_); ptext(cr, head, 0, 0, 120, GOLD, clamp(k * 3), sw=14); cr.restore()
    tt = s['l0'] + 0.55
    if t >= tt: kk = pop_k(t, tt, 0.25); cr.save(); cr.translate(W / 2, 700); cr.scale(kk, kk); ttl = ROUNDS[r][0]; ptext(cr, ttl, 0, 0, fit(cr, ttl, 90, W - 120), WHITE, 1, sw=12); cr.restore()
    cs = [l[0] for l in ROUNDS[r][2]]                                         # the survivors line up
    for j, code in enumerate(cs):
        x = W / 2 + (j - (len(cs) - 1) / 2) * min(200, (W - 200) / max(1, len(cs) - 1) if len(cs) > 1 else 0)
        kk = pop_k(t, s['t0'] + 0.15 + j * 0.08, 0.3); country_ball(cr, code, x, H - 560 + 8 * math.sin(t * 6 + j), 90 * kk, 'angry', 0, 0, t)
def out_overlay(cr, t, s):
    r = s['rd']; loser, lead = ROUNDS[r][3], ROUNDS[r][4]; tw_ = out_time(r)
    stat_panel(cr, t, r, s)
    for code, x, look in ((lead, 230, 0.6), (loser, W - 230, -0.6)):
        hit = tw_ if code == loser else None
        country_ball(cr, code, x, H - 560, 150, ('happy' if code == lead and t >= tw_ else 'angry'), 0, look, t, hit)
        rrect(cr, x - 130, H - 560 + 166, 260, 54, 27); cr.set_source_rgb(*C[code][3]); cr.fill(); ptext(cr, C[code][0], x, H - 560 + 204, fit(cr, C[code][0], 30, 240), WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    if t >= tw_:
        last = r == len(ROUNDS) - 1; txt = f'{C[loser][0]} IS OUT!'
        kk = prog(t, tw_, tw_ + 0.22); s_ = lerp(2.4, 1, ease_out(kk))
        cr.save(); cr.translate(W / 2, 850); cr.rotate(-0.04); cr.scale(s_, s_); rrect(cr, -400, -64, 800, 108, 26); cr.set_source_rgb(0.82, 0.1, 0.1); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
        ptext(cr, txt, 0, 22, fit(cr, txt, 66, 740), WHITE, 1, sw=0, shadow=False); cr.restore()
        if last:
            tw2 = at(s, 'Australia') - 0.1
            if t >= tw2: slam(cr, 'AUSTRALIA WINS!', W / 2, 1060, 96, C['au'][3], t, tw2, maxw=W - 80)
        f = 1 - prog(t, tw_, tw_ + 0.3)
        if f > 0: cr.set_source_rgba(1, 0.5, 0.2, 0.3 * f); cr.paint()
def hook_overlay(cr, t, s):
    e = mouth(s, t); y = H - 620
    country_ball(cr, 'au', W / 2, y - e * 30, 220, 'angry', 0.05 * e, 0, t)
    rrect(cr, W / 2 - 160, y + 236, 320, 62, 31); cr.set_source_rgb(*C['au'][3]); cr.fill(); ptext(cr, 'AUSTRALIA', W / 2, y + 279, 36, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    tf = at(s, 'Five') - 0.1
    if t >= tf: slam(cr, '5 GIANTS · 1 MAP', W / 2, 430, 100, WHITE, t, tf, maxw=W - 80)
    ts_ = at(s, 'Only') - 0.1
    if t >= ts_: slam(cr, 'ONLY 1 SURVIVES', W / 2, 580, 110, GOLD, t, ts_, maxw=W - 80)
def roll_overlay(cr, t, s):
    for j, code in enumerate(ALL):                                            # each contender pops in on its name
        tn = at(s, C[code][1]) - 0.08
        if t < tn: continue
        x = (190, 540, 890, 365, 715)[j]; y = (H - 900) if j < 3 else (H - 560)
        kk = pop_k(t, tn, 0.3); country_ball(cr, code, x, y + 6 * math.sin(t * 6 + j), 112 * kk, 'angry', 0, 0, t)
        chip(cr, C[code][0], x, y + 140, 30, WHITE, C[code][3], kk, 1)
    tl = at(s, 'Lose') - 0.1
    if t >= tl: slam(cr, 'LOSE A ROUND =', W / 2, 470, 96, WHITE, t, tl, maxw=W - 80)
    to = at(s, 'out') - 0.1
    if t >= to: slam(cr, "YOU'RE OUT!", W / 2, 610, 130, (0.95, 0.2, 0.2), t, to, maxw=W - 80); emoji(cr, '💥', W / 2 + 400, 560, 120 * pop_k(t, to), 1)
def tease_overlay(cr, t, s):
    cr.set_source_rgba(0, 0, 0, 0.35); cr.paint()
    ta = at(s, 'Australia') - 0.1; tc = at(s, 'Canada') - 0.1
    if t >= ta: slam(cr, 'AUSTRALIA', W / 2, 470, 120, C['au'][3], t, ta, maxw=W - 80)
    if t >= tc: slam(cr, 'vs', W / 2, 580, 80, GOLD, t, tc - 0.05); slam(cr, 'CANADA', W / 2, 690, 120, C['ca'][3], t, tc, maxw=W - 80)
    tf = at(s, 'final') - 0.1
    if t >= tf: slam(cr, 'FINAL SHOWDOWN', W / 2, 840, 96, WHITE, t, tf, maxw=W - 80)
    tq = at(s, 'after') - 0.1
    if t >= tq: ptext(cr, 'AFTER THIS QUICK BREAK', W / 2, 960, fit(cr, 'AFTER THIS QUICK BREAK', 56, W - 160), GOLD, pop_k(t, tq), sw=9); emoji(cr, '⏩', W / 2, 1050, 90 * pop_k(t, tq), 1)
    for code, x, look in (('au', 250, 0.6), ('ca', W - 250, -0.6)):
        country_ball(cr, code, x, H - 520, 170, 'angry', 0, look, t)
def end_overlay(cr, t, s):
    if s['kind'] in ('end1', 'end2'):
        code = s['who']; e = mouth(s, t); y = H - 640
        country_ball(cr, code, W / 2, y - e * 30, 220, 'happy' if code == 'au' else 'sad', 0.05 * e, 0, t)
        if code == 'au':
            tw_ = at(s, 'Last') - 0.1
            if t >= tw_: emoji(cr, '👑', W / 2, y - 270, 200 * pop_k(t, tw_), 1); slam(cr, 'LAST ONE STANDING', W / 2, 560, 96, GOLD, t, tw_, maxw=W - 80)
        return
    cr.set_source_rgba(0, 0, 0, 0.5); cr.paint()
    slam(cr, 'AUSTRALIA WINS!', W / 2, 420, 120, C['au'][3], t, s['t0'], maxw=W - 80)
    ptext(cr, 'FINAL RANKING', W / 2, 540, 50, WHITE, 1, sw=8)
    for j, code in enumerate(RANKING):                                        # ranking ladder, 1st biggest
        y = 650 + j * 128; r = 54 if j else 64; kk = pop_k(t, s['t0'] + 0.2 + j * 0.12, 0.3)
        cr.save(); cr.translate(0, 0)
        rrect(cr, 150, y - 52, W - 300, 104, 30); cr.set_source_rgba(*C[code][3], 0.35 * kk); cr.fill()
        ptext(cr, f'#{j + 1}', 215, y + 18, 50, GOLD if j == 0 else WHITE, kk, sw=7)
        ball(cr, code, 340, y, r * kk, 'happy' if j == 0 else 'sad', 0, 0)
        ptext(cr, C[code][0], 430, y + 18, 52, WHITE, kk, anchor='l', sw=8)
        if j == 0: emoji(cr, '👑', 340, y - 70, 70 * kk, 1)
        cr.restore()
    tl = at(s, 'agree') - 0.15
    if t >= tl: kk = pop_k(t, tl); cr.save(); cr.translate(W / 2, 1330); cr.scale(kk, kk); ptext(cr, 'DO YOU AGREE?', 0, 0, 72, WHITE, 1, sw=10); emoji(cr, '🤔', 360, -24, 100, 1); cr.restore()
    tc = at(s, 'Comment') - 0.1
    if t >= tc: chip(cr, 'COMMENT YOUR COUNTRY 👇'.replace(' 👇', ''), W / 2, 1450, 46, INK, WHITE, pop_k(t, tc, 0.3), 1); emoji(cr, '👇', W / 2 + 380, 1450, 80 * pop_k(t, tc, 0.3), 1)
    ts_ = at(s, 'subscribe') - 0.1
    if t >= ts_: S.subscribe(cr, t, ts_, W / 2 - 60, 1600, 1.0)
def draw_adclip(cr, t, s):
    i = min(s['nf'], max(1, int((t - s['l0']) * FPS) + 1))
    img = cairo.ImageSurface.create_from_png(os.path.join(s['dir'], f'{i:04d}.png')); cr.set_source_surface(img, 0, 0); cr.paint()
    rrect(cr, 40, 140, 330, 70, 35); cr.set_source_rgba(0, 0, 0, 0.55); cr.fill(); ptext(cr, 'QUICK BREAK', 205, 188, 34, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    k = pop_k(t, s['l0'] + 0.8, 0.3) if t >= s['l0'] + 0.8 else 0
    if k > 0:
        lab = 'DOWNLOAD SPARKWIT · LINK IN BIO'; y = H - 330; pulse = 1 + 0.04 * math.sin(t * 7)
        cr.save(); cr.translate(W / 2, y); cr.scale(k * pulse, k * pulse); cr.select_font_face('Poppins Black'); cr.set_font_size(46); wd = cr.text_extents(lab).x_advance + 90
        rrect(cr, -wd / 2, -50, wd, 92, 46); cr.set_source_rgb(0.12, 0.85, 0.45); cr.fill(); ptext(cr, lab, 0, 16, 46, WHITE, 1, sw=0, shadow=False); cr.restore()
        emoji(cr, '👆', W / 2 + wd / 2 * k + 30, y + 8 * math.sin(t * 8), 80 * k, 1)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.15)
    if f > 0: cr.set_source_rgba(1, 1, 1, 0.7 * f); cr.paint()
    fo = prog(t, s['l1'] - 0.05, s['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()

# ---------- frame ----------
TMP = {}
def frame_core(cr, t):
    s = next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1])
    if s['kind'] == 'adclip': draw_adclip(cr, t, s); return
    draw_map(cr, t, s); k = s['kind']
    if k == 'hook': hook_overlay(cr, t, s)
    elif k == 'roll': roll_overlay(cr, t, s)
    elif k == 'tease': tease_overlay(cr, t, s)
    elif k in ('end1', 'end2', 'cta'): end_overlay(cr, t, s)
    elif k == 'card': card_overlay(cr, t, s)
    elif k == 'line': stat_panel(cr, t, s['rd'], s); speaker(cr, t, s)
    elif k == 'out': out_overlay(cr, t, s)
    if k not in ('hook', 'cta'): alive_bar(cr, t)
    if k != 'cta': captions(cr, t, s, H - 190)
    fo = prog(t, SEGS[-1]['t1'] - 0.6, SEGS[-1]['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()
def frame(cr, t):
    idx = next((n for n, x in enumerate(SEGS) if x['t0'] <= t < x['t1']), len(SEGS) - 1); s = SEGS[idx]; dt = t - s['t0']
    if idx > 0 and dt < 0.14 and s['kind'] in ('card', 'adclip', 'end1', 'tease', 'roll'):      # whip-pan into big moments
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
    for c in C: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(DATA, 'flags', c + '.png'))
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
        if s['kind'] in ('card', 'adclip', 'tease', 'roll'): ev.append(('whoosh', max(0, s['t0'] - 0.25)))
        if s['kind'] == 'out': tw_ = out_time(s['rd']); ev += [('whoosh', tw_ - 0.9), ('boom', tw_), ('boom', tw_ + 0.14), ('ding', tw_ + 0.4)]
    S.W, S.H, S.SR = W, H, SR   # one sample rate for voices and mix
    S.write_wav(f'{OUT}/mix.wav', S.sfx_track(dur, ev, v, 0.0))
    nfr = int(dur * FPS); workers = os.cpu_count() or 4; b = np.linspace(0, nfr, workers * 3 + 1).astype(int)
    parts = [(int(x), int(y), f'{OUT}/part{k:02d}.mp4') for k, (x, y) in enumerate(zip(b[:-1], b[1:]))]
    with Pool(workers) as p: done = p.map(render_chunk, parts)
    open(f'{OUT}/parts.txt', 'w').write(''.join(f"file '{os.path.abspath(d)}'\n" for d in done))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/battle-royale-australia-brazil-france-canada-russia.mp4'], check=True)
    for d in done: os.remove(d)
    print('done')
if __name__ == '__main__':
    main()
