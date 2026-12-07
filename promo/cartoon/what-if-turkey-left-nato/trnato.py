# GeoBall Wars explainer (16:9): WHAT IF TURKEY LEFT NATO?  Neutral, sourced, no side taken.
#   python3 trnato.py <data_dir> <out_dir> [--preview t,...]
# Vector map drawn live every frame (sharp at any zoom), handheld camera flying between views, word-synced voices
# (natural pauses kept), on-screen facts popping on the spoken word, a Sparkwit ad before the summary.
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
W, H, FPS = 1920, 1080, 30
NAVY = (0.03, 0.05, 0.14); OCEAN = (0.05, 0.14, 0.3); LAND = (0.78, 0.74, 0.6)
NATO_C = hexc('#3A6FD8')[:3]; TR_C = hexc('#E30A17')[:3]; NB_C = hexc('#FF9F1C')[:3]; RED = (0.85, 0.1, 0.1)
NARR = ('en-US-GuyNeural', '+6%')
VOICE = {'tr': 'tr-TR-AhmetNeural', 'us': 'en-US-EricNeural', 'gr': 'el-GR-NestorasNeural', 'fr': 'fr-FR-RemyMultilingualNeural'}
NAMES = {'tr': 'TURKEY', 'us': 'USA', 'gr': 'GREECE', 'fr': 'FRANCE'}
NATO = ['Albania', 'Belgium', 'Bulgaria', 'Canada', 'Croatia', 'Czechia', 'Denmark', 'Estonia', 'Finland', 'France', 'Germany', 'Greece', 'Hungary', 'Iceland',
        'Italy', 'Latvia', 'Lithuania', 'Luxembourg', 'Montenegro', 'Netherlands', 'North Macedonia', 'Norway', 'Poland', 'Portugal', 'Romania', 'Slovakia',
        'Slovenia', 'Spain', 'Sweden', 'United Kingdom', 'United States of America', 'Turkey']
NEIGH = {'Syria': 'Syria', 'Iraq': 'Iraq', 'Iran': 'Iran'}
# Sources: NATO (treaty Art. 5 & 13, Ankara Summit 7-8 July 2026, Türkiye 2nd-largest army); IISS-based ~355,000 active (Turkey),
# ~1.3 million (USA); Montreux Convention 1936; Incirlik (US Air Force 39th Air Base Wing); Kürecik radar (NATO BMD, 2012);
# LANDCOM HQ Izmir; France left NATO's integrated military command 1966, returned 2009; Euronews: no expulsion mechanism.
# beat: (key, speaker or None for narrator, text, tail seconds, camera view, chapter)
VIEWS = {'atl': (-35, 47, 190), 'eur': (16, 47, 78), 'tr': (34, 39.5, 30), 'trw': (38, 37.5, 44), 'str': (27.6, 40.6, 11), 'fr': (5, 46, 40)}
BEATS = [
 ('h1', 'tr', "What if I left NATO?", 0.25, 'tr', None),
 ('h2', 'us', "Wait… can you even do that?", 0.25, 'tr', None),
 ('h3', None, "Thirty two countries. One alliance. One giant what if. Let's find out!", 0.6, 'atl', None),
 ('s1a', None, "First, can NATO kick a member out? No! The treaty has no rule for that.", 0.3, 'eur', 'CAN TURKEY BE KICKED OUT?'),
 ('s1b', None, "But Article Thirteen lets any member leave. It just has to give one year's notice to the United States.", 0.3, 'eur', None),
 ('s1c', 'tr', "So nobody can kick me out. Only I can leave!", 0.3, 'tr', None),
 ('s1d', None, "And in seventy seven years, no member has ever left.", 0.7, 'eur', None),
 ('s2a', None, "Turkey joined in nineteen fifty two, together with Greece.", 0.2, 'trw', 'TURKEY IN NATO'),
 ('s2b', 'gr', "Same day, neighbour!", 0.3, 'trw', None),
 ('s2c', None, "And in July twenty twenty six, Turkey hosted the NATO summit in Ankara.", 0.7, 'tr', None),
 ('s3a', None, "Turkey has NATO's second biggest army. Only the USA has more troops.", 0.2, 'tr', "NATO'S 2ND BIGGEST ARMY"),
 ('s3b', 'tr', "About three hundred and fifty five thousand active soldiers!", 0.2, 'tr', None),
 ('s3c', 'us', "I've got about one point three million.", 0.3, 'tr', None),
 ('s3d', None, "If Turkey left, NATO would lose its second biggest army.", 0.7, 'tr', None),
 ('s4a', None, "Now the straits. The Bosphorus and the Dardanelles link the Black Sea to the Mediterranean.", 0.2, 'str', 'THE STRAITS'),
 ('s4b', 'tr', "And they run right through me!", 0.3, 'str', None),
 ('s4c', None, "Warships passing here follow the Montreux Convention of nineteen thirty six. That treaty is not part of NATO, so leaving would not change it.", 0.7, 'str', None),
 ('s5a', None, "But NATO allies would lose some key places.", 0.2, 'trw', 'KEY BASES'),
 ('s5b', None, "Incirlik air base, used by the US Air Force.", 0.2, 'trw', None),
 ('s5c', None, "The Kurecik radar, part of NATO's missile defence.", 0.2, 'trw', None),
 ('s5d', None, "And NATO's land command headquarters in Izmir.", 0.2, 'trw', None),
 ('s5e', 'us', "Hmm… that's a lot to lose.", 0.7, 'trw', None),
 ('s6a', None, "Turkey would lose something big too: Article Five.", 0.2, 'eur', 'ARTICLE 5'),
 ('s6b', None, "The promise that an attack on one member is an attack on all of them.", 0.3, 'eur', None),
 ('s6c', None, "Turkey borders eight countries, including Syria, Iraq and Iran.", 0.3, 'trw', None),
 ('s6d', 'tr', "Without Article Five, I'd stand alone.", 0.7, 'trw', None),
 ('tease', None, "So who would lose more, Turkey or NATO? The answer, right after this quick break!", 0.5, 'eur', None),
 ('s7a', None, "Turkey would lose Article Five, and its seat at the NATO table.", 0.3, 'eur', 'WHO LOSES MORE?'),
 ('s7b', None, "NATO would lose its second biggest army, Incirlik and Kurecik, and its gateway to the Middle East.", 0.3, 'eur', None),
 ('s7c', None, "Both sides lose. That's why it has never happened.", 0.7, 'eur', None),
 ('s8a', None, "Fun fact: France left NATO's military command in nineteen sixty six, but stayed a member, and came back in two thousand nine.", 0.2, 'fr', 'FUN FACT'),
 ('s8b', 'fr', "I came back, oui!", 0.6, 'fr', None),
 ('e1', 'tr', "Don't worry, I'm still here!", 0.3, 'eur', None),
 ('cta', None, "What do you think would happen? Tell us in the comments, and subscribe!", 3.0, 'atl', None),
]
AD_AT = 'tease'
PLACES = {'ankara': (32.86, 39.93, 'ANKARA', -1), 'incirlik': (35.43, 37.0, 'INCIRLIK AIR BASE', 1), 'kurecik': (37.8, 38.2, 'KÜRECIK RADAR', -1), 'izmir': (27.14, 38.42, 'IZMIR · LANDCOM', -1)}
SHIP_PATH = [(31.5, 42.4), (29.6, 41.5), (29.05, 41.15), (28.7, 40.9), (27.9, 40.75), (27.0, 40.45), (26.55, 40.2), (26.15, 40.0), (25.6, 39.8)]

# ---------- geometry ----------
KX = math.cos(math.radians(42))
GEO = {}
def load_geo():
    feats = json.load(open(os.path.join(DATA, 'countries_50m.geojson')))['features']
    polys = []
    for f in feats:
        nm = f['properties']['NAME']
        for r in rings(f['geometry']):
            if len(r) < 3: continue
            a = np.array(r, float); a = a[:, :2]
            if nm != 'Russia' and nm != 'United States of America' and nm != 'Canada' and (a[:, 0].max() < -40 and a[:, 1].min() < 10): pass
            polys.append((nm, a[:, 0] * KX, -a[:, 1], (a[:, 0].min() * KX, a[:, 0].max() * KX, -a[:, 1].max(), -a[:, 1].min())))
    GEO['polys'] = polys
def colour_of(nm, t):
    if nm == 'Turkey': return TR_C
    if nm in NEIGH and t >= GEO.get('neigh_t', {}).get(nm, 1e9): return NB_C
    if nm in NATO: return NATO_C
    return LAND

# ---------- voices ----------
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
    chap = None
    for key, who, txt, tail, view, ch in BEATS:
        if ch: chap = ch
        if key == AD_AT: pass
        v, r = (VOICE[who], '+4%') if who else NARR
        sig, words = voice_line(txt, v, r); sig = sig.astype(float); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
        segs.append(dict(key=key, who=who, text=txt, t0=t, l0=t, l1=t + len(sig) / SR, words=[(t + a, t + b, x) for a, b, x in words], view=view, chap=None if key in ('tease', 'e1', 'cta') else chap, newchap=bool(ch), kind='beat'))
        audio.append((t, sig)); t += len(sig) / SR + tail; segs[-1]['t1'] = t
        if key == AD_AT:
            import wave
            td = os.path.join(DATA, '..', 'trailer'); fd = os.path.join(td, 'fr_long'); nf = len([f for f in os.listdir(fd) if f.endswith('.png')])
            with wave.open(os.path.join(td, 'cut.wav')) as wv: sig = np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768
            sig = sig / max(1e-6, np.abs(sig).max()) * 0.75
            t += 0.2; segs.append(dict(key='ad', kind='adclip', who=None, text='', t0=t - 0.2, l0=t, l1=t + nf / FPS, t1=t + nf / FPS + 0.3, words=[], nf=nf, dir=fd, view='eur', chap=None, newchap=False))
            audio.append((t, sig)); t += nf / FPS + 0.3
    return segs, audio, t
def at(s, word, n=0):
    w = word.lower(); ex = [a for a, b, x in s['words'] if x.lower().strip('?!.,…:') == w]
    pre = [a for a, b, x in s['words'] if x.lower().strip('?!.,…:').startswith(w)]
    hits = ex if len(ex) > n else pre
    return hits[n] if len(hits) > n else s['l0']
def seg(key): return next(s for s in SEGS if s['key'] == key)
def cur(t): return next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1])
def after(key, word, t, n=0): return t >= at(seg(key), word, n)

# ---------- camera ----------
def cam_at(t):
    s = cur(t); idx = SEGS.index(s)
    v1 = VIEWS[s['view']]; v0 = VIEWS[SEGS[idx - 1]['view']] if idx else v1
    k = ease_io(prog(t, s['t0'], s['t0'] + 1.2)); v = tuple(lerp(a, b, k) for a, b in zip(v0, v1))
    span = v[2] * (1 - 0.05 * prog(t, s['t0'], s['t1']))
    return v[0] + 0.25 * math.sin(t * 0.9) * span / 40, v[1] + 0.18 * math.sin(t * 1.3 + 1) * span / 40, span
def apply_cam(cr, t):
    lon, lat, span = cam_at(t); sc = W / (span * KX); cr.translate(W / 2, H / 2 + 20); cr.rotate(0.003 * math.sin(t * 0.8)); cr.scale(sc, sc); cr.translate(-lon * KX, lat)
    return sc, (lon * KX - W / 2 / sc, lon * KX + W / 2 / sc, -lat - H / 2 / sc - 5, -lat + H / 2 / sc + 5)
def mp(lon, lat): return lon * KX, -lat

# ---------- drawing helpers ----------
def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
def vignette(cr, a=0.5):
    g = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.4, W / 2, H / 2, max(W, H) * 0.7); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()
def mouth(s, t):
    e = 0.0
    for a_, b_, _ in s['words']:
        if a_ - 0.02 <= t <= b_ + 0.05: e = max(e, math.sin(math.pi * clamp((t - a_) / max(0.12, min(0.3, b_ - a_)))))
    return e
def captions(cr, t, s, y):
    ws = s.get('words') or []
    if not ws or t < ws[0][0] - 0.05 or t > s['l1'] + 0.35: return
    groups, cur_ = [], []
    for wd in ws:
        cur_.append(wd)
        if len(cur_) == 5 or wd[2][-1:] in '.!?,…:': groups.append(cur_); cur_ = []
    if cur_: groups.append(cur_)
    g = groups[0]
    for gr in groups:
        if t >= gr[0][0] - 0.05: g = gr
    ups = [x[2].upper() for x in g]; size = 56; cr.select_font_face('Poppins Black'); cr.set_font_size(size); sp = cr.text_extents(' ').x_advance * 1.6
    ci = max([j for j, x in enumerate(g) if x[0] <= t + 0.02] or [0]); wds = [cr.text_extents(u).x_advance * 1.08 for u in ups]
    total = sum(wds) + sp * (len(ups) - 1); sc = min(1.0, (W - 700) / total); cr.save(); cr.translate(W / 2, y); cr.scale(sc, sc); x = -total / 2
    for j, (u, wd) in enumerate(zip(ups, wds)):
        if g[j][0] > t + 0.02: break
        cr.save(); cr.translate(x + wd / 2, 0)
        if j == ci: kk = 1 + 0.14 * math.sin(math.pi * clamp((t - g[j][0]) / 0.18)); cr.scale(kk, kk)
        ptext(cr, u, 0, 0, size, GOLD if j == ci else WHITE, 1, sw=10); cr.restore(); x += wd + sp
    cr.restore()
def card(cr, x, y, w, h, a=0.88):
    rrect(cr, x, y, w, h, 28); cr.set_source_rgba(*NAVY, a); cr.fill()
def stamp(cr, txt, x, y, t, t0, col=RED, size=70, rot=-0.1):
    if t < t0: return
    k = prog(t, t0, t0 + 0.22); s_ = lerp(2.6, 1, ease_out(k))
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s_, s_); cr.select_font_face('Poppins Black'); cr.set_font_size(size); wd = cr.text_extents(txt).x_advance + 60
    rrect(cr, -wd / 2, -size * 0.85, wd, size * 1.35, 16); cr.set_source_rgba(*col, 0.15); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(8); cr.stroke()
    ptext(cr, txt, 0, size * 0.3, size, col, clamp(k * 3), sw=0, shadow=False); cr.restore()
def item(cr, txt, x, y, t, t0, col=WHITE, size=44, icon=None, anchor='l'):
    if t < t0: return
    k = pop_k(t, t0, 0.3); cr.save(); cr.translate(x, y); cr.scale(k, k)
    if icon: emoji(cr, icon, -36, -14, 54, 1)
    ptext(cr, txt, 10 if icon else 0, 0, size, col, 1, fam='Poppins ExtraBold', anchor=anchor, sw=7); cr.restore()

# ---------- map ----------
def draw_map(cr, t, s):
    cr.set_source_rgb(*OCEAN); cr.paint()
    cr.save(); sc, (vx0, vx1, vy0, vy1) = apply_cam(cr, t)
    cr.set_source_rgba(1, 1, 1, 0.06); cr.set_line_width(1.5 / sc)
    for lo in range(-180, 181, 10): cr.move_to(lo * KX, -85); cr.line_to(lo * KX, 85)
    for la in range(-80, 81, 10): cr.move_to(-180 * KX, -la); cr.line_to(180 * KX, -la)
    cr.stroke()
    pulse = 0.5 + 0.5 * math.sin(t * 4)
    for nm, xs, ys, (bx0, bx1, by0, by1) in GEO['polys']:
        if bx1 < vx0 or bx0 > vx1 or by1 < vy0 or by0 > vy1: continue
        cr.new_path(); cr.move_to(xs[0], ys[0])
        for a, b in zip(xs[1:], ys[1:]): cr.line_to(a, b)
        cr.close_path(); col = colour_of(nm, t)
        if nm == 'Turkey': col = tuple(min(1, c * (0.9 + 0.2 * pulse)) for c in col)
        if nm == 'France' and s['key'] in ('s8a', 's8b'): col = tuple(min(1, c * 1.3) for c in hexc('#2F6BFF')[:3])
        if nm == 'Greece' and s['key'] in ('s2a', 's2b') and after('s2a', 'Greece', t): col = hexc('#0D5EAF')[:3] if pulse < 0.5 else hexc('#3A86FF')[:3]
        cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgba(0.08, 0.08, 0.1, 0.65); cr.set_line_width(1.4 / sc); cr.stroke()
    overlays_on_map(cr, t, s, sc)
    cr.restore(); vignette(cr, 0.5)
def pin(cr, key, t, t0, sc, col=GOLD):
    if t < t0: return
    lon, lat, lab, up = PLACES[key]; x, y = mp(lon, lat); k = pop_k(t, t0, 0.35); r = 16 / sc * k
    for q in range(3):
        ph = ((t - t0) * 0.8 + q / 3) % 1; cr.new_path(); cr.arc(x, y, r * (1 + 3 * ph), 0, 2 * math.pi); cr.set_source_rgba(*col[:3], 0.6 * (1 - ph)); cr.set_line_width(3 / sc); cr.stroke()
    cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source_rgb(*col[:3]); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(3 / sc); cr.stroke()
    cr.save(); cr.translate(x, y + (40 if up > 0 else -30) / sc); cr.scale(1 / sc, 1 / sc); chip(cr, lab, 0, 10 if up > 0 else -10, 30, INK, WHITE, k, 1); cr.restore()
def overlays_on_map(cr, t, s, sc):
    k = s['key']
    if k == 's2c': pin(cr, 'ankara', t, at(s, 'Ankara') - 0.1, sc)
    if k.startswith('s4'):                                                    # the straits glow, ships sail through
        for nm, cue, pts in (('Bosphorus', 'Bosphorus', SHIP_PATH[1:4]), ('Dardanelles', 'Dardanelles', SHIP_PATH[5:8])):
            if not after('s4a', cue, t): continue
            kk = clamp((t - at(seg('s4a'), cue)) / 0.5)
            for wdt, a in ((22, 0.25), (8, 0.9)):
                cr.new_path(); x, y = mp(*pts[0]); cr.move_to(x, y)
                for p in pts[1:]: x, y = mp(*p); cr.line_to(x, y)
                cr.set_source_rgba(1, 0.85, 0.3, a * kk); cr.set_line_width(wdt / sc); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            x, y = mp(*pts[1]); cr.save(); cr.translate(x + (40 if nm == 'Bosphorus' else -40) / sc, y); cr.scale(1 / sc, 1 / sc); chip(cr, nm.upper(), 0, 0, 34, GOLD, INK, kk, 1); cr.restore()
        if after('s4a', 'Black', t) or k != 's4a':
            L = len(SHIP_PATH) - 1
            for q in range(3):
                u = ((t * 0.07 + q / 3) % 1) * L; i = int(u); f = u - i; a, b = SHIP_PATH[i], SHIP_PATH[min(i + 1, L)]
                x, y = mp(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); cr.save(); cr.translate(x, y); cr.scale(1 / sc, 1 / sc); emoji(cr, '🚢', 0, 0, 54, 1); cr.restore()
        for lab, lon, lat, cue in (('BLACK SEA', 31.8, 42.4, 'Black'), ('AEGEAN SEA', 24.6, 39.4, 'Mediterranean')):
            if after('s4a', cue, t) or k != 's4a': x, y = mp(lon, lat); cr.save(); cr.translate(x, y); cr.scale(1 / sc, 1 / sc); ptext(cr, lab, 0, 0, 34, (0.7, 0.85, 1), 0.9, fam='Poppins ExtraBold', sw=6); cr.restore()
    if k.startswith('s5'):
        pin(cr, 'incirlik', t, at(seg('s5b'), 'Incirlik') - 0.1, sc)
        pin(cr, 'kurecik', t, at(seg('s5c'), 'Kurecik') - 0.1, sc)
        pin(cr, 'izmir', t, at(seg('s5d'), 'Izmir') - 0.1, sc)
    if k in ('s6a', 's6b', 's6c', 's6d'):                                      # the Article 5 shield over Turkey
        cx, cy = mp(35, 39); r = 9.5
        broken = k == 's6d' and after('s6d', 'stand', t)
        a = 0.35 if not broken else 0.35 * (1 - clamp((t - at(seg('s6d'), 'stand')) / 0.8))
        if a > 0.01:
            g = cairo.RadialGradient(cx, cy, r * 0.2, cx, cy, r); g.add_color_stop_rgba(0, 0.3, 0.6, 1, 0.05); g.add_color_stop_rgba(1, 0.3, 0.6, 1, a)
            cr.new_path(); cr.arc(cx, cy, r, 0, 2 * math.pi); cr.set_source(g); cr.fill_preserve(); cr.set_source_rgba(0.6, 0.85, 1, a * 2); cr.set_line_width(4 / sc); cr.stroke()
        if broken:
            ka = clamp((t - at(seg('s6d'), 'stand')) / 0.4)
            for q in range(7):
                ang = q * 0.9 + 0.3; cr.new_path(); cr.move_to(cx + math.cos(ang) * r * 0.2, cy + math.sin(ang) * r * 0.2)
                cr.line_to(cx + math.cos(ang + 0.2) * r * (0.2 + 0.8 * ka), cy + math.sin(ang + 0.2) * r * (0.2 + 0.8 * ka)); cr.set_source_rgba(1, 1, 1, 0.9 * (1 - ka * 0.5)); cr.set_line_width(4 / sc); cr.stroke()
        if k == 's6b' and after('s6b', 'all', t):                              # one for all: lines from allies to Turkey
            ka = clamp((t - at(seg('s6b'), 'all')) / 0.6)
            for lon, lat in ((-77, 39), (2.3, 48.9), (13.4, 52.5), (-0.1, 51.5), (21, 52.2), (12.5, 41.9), (-3.7, 40.4), (23.7, 38), (10.7, 59.9), (24.9, 60.2)):
                x0, y0 = mp(lon, lat); cr.new_path(); cr.move_to(x0, y0); cr.line_to(lerp(x0, cx, ka), lerp(y0, cy, ka)); cr.set_source_rgba(0.6, 0.85, 1, 0.8); cr.set_line_width(3 / sc); cr.stroke()
    if k == 's1c' or k.startswith('s3'): pass

# ---------- overlays (screen space) ----------
def speaker(cr, t, s):
    who = s['who']
    if not who: return
    e = mouth(s, t); left = who != 'tr'; x = 250 if left else W - 250; y = H - 300; r = 150
    k = ease_out(prog(t, s['t0'], s['t0'] + 0.3)); xx = lerp(-250 if left else W + 250, x, k)
    col = {'tr': TR_C, 'us': NATO_C, 'gr': hexc('#0D5EAF')[:3], 'fr': hexc('#2F6BFF')[:3]}[who]
    g = cairo.RadialGradient(xx, y, 0, xx, y, 300); g.add_color_stop_rgba(0, *col, 0.45); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
    mood = {'h1': 'angry', 'h2': 'shock', 's1c': 'happy', 's2b': 'happy', 's3b': 'angry', 's3c': 'happy', 's4b': 'happy', 's5e': 'shock', 's6d': 'sad', 's8b': 'happy', 'e1': 'happy'}.get(s['key'], 'angry')
    ball(cr, who, xx, y - e * 26, r, mood, 0.05 * e, 0.5 if left else -0.5)
    rrect(cr, xx - 120, y + r + 12, 240, 54, 27); cr.set_source_rgb(*col); cr.fill(); ptext(cr, NAMES[who], xx, y + r + 50, 32, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
def chapter_tag(cr, t, s):
    if not s.get('chap'): return
    first = next(x for x in SEGS if x.get('chap') == s['chap']); k = pop_k(t, first['t0'], 0.3)
    n = [x['chap'] for x in SEGS if x.get('newchap')].index(s['chap']) + 1
    cr.save(); cr.translate(40, 40); cr.scale(k, k); txt = f"{n} · {s['chap']}"; cr.select_font_face('Poppins Black'); cr.set_font_size(34); wd = cr.text_extents(txt).x_advance + 60
    rrect(cr, 0, 0, wd, 66, 33); cr.set_source_rgba(*TR_C, 0.95); cr.fill(); ptext(cr, txt, wd / 2, 46, 34, WHITE, 1, sw=0, shadow=False); cr.restore()
    if s['newchap'] and t < s['t0'] + 1.3:                                    # big chapter title as it starts
        kk = pop_k(t, s['t0'], 0.3); a = clamp((s['t0'] + 1.3 - t) / 0.3)
        cr.save(); cr.translate(W / 2, 250); cr.scale(kk, kk); ptext(cr, s['chap'], 0, 0, fit(cr, s['chap'], 96, W - 200), GOLD, a, sw=14); cr.restore()
def beat_overlay(cr, t, s):
    k = s['key']
    if k == 'h1':
        slam(cr, 'WHAT IF TURKEY LEFT NATO?', W / 2, 200, 110, WHITE, t, s['t0'] + 0.05, maxw=W - 160)
    if k == 'h2':
        ptext(cr, 'WHAT IF TURKEY LEFT NATO?', W / 2, 200, fit(cr, 'WHAT IF TURKEY LEFT NATO?', 110, W - 160), WHITE, 1, sw=14); emoji(cr, '😳', W / 2, 360, 120 * pop_k(t, s['t0']), 1)
    if k == 'h3':
        if after('h3', 'Thirty', t): slam(cr, '32 COUNTRIES', W * 0.3, 190, 90, NATO_C, t, at(s, 'Thirty') - 0.1)
        if after('h3', 'alliance', t): slam(cr, '1 ALLIANCE', W * 0.72, 190, 90, WHITE, t, at(s, 'alliance') - 0.1)
        if after('h3', 'what', t): slam(cr, 'WHAT IF TURKEY LEFT?', W / 2, 330, 110, GOLD, t, at(s, 'what') - 0.1, maxw=W - 160)
    if k in ('s1a', 's1b', 's1d'):                                            # the treaty card
        x0, y0, w, h = W / 2 - 430, 150, 860, 560
        rrect(cr, x0, y0, w, h, 24); cr.set_source_rgb(0.96, 0.92, 0.82); cr.fill_preserve(); cr.set_source_rgb(0.55, 0.42, 0.25); cr.set_line_width(6); cr.stroke()
        ptext(cr, 'THE NORTH ATLANTIC TREATY · 1949', W / 2, y0 + 70, 40, (0.3, 0.2, 0.1), 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        for j in range(6): rrect(cr, x0 + 70, y0 + 120 + j * 44, w - 140 - (j % 3) * 90, 14, 7); cr.set_source_rgba(0.35, 0.25, 0.15, 0.25); cr.fill()
        if k == 's1a': stamp(cr, 'NO EXPULSION RULE', W / 2, y0 + 430, t, at(s, 'No', 0) - 0.05, size=66)
        if k in ('s1b', 's1d'):
            tt = at(seg('s1b'), 'Thirteen') - 0.1
            if t >= tt: kk = pop_k(t, tt, 0.3); cr.save(); cr.translate(W / 2, y0 + 405); cr.scale(kk, kk); rrect(cr, -330, -50, 660, 76, 20); cr.set_source_rgb(*NATO_C); cr.fill(); ptext(cr, 'ARTICLE 13: ANY MEMBER CAN LEAVE', 0, 2, fit(cr, 'ARTICLE 13: ANY MEMBER CAN LEAVE', 38, 620), WHITE, 1, sw=0, shadow=False); cr.restore()
            to = at(seg('s1b'), 'one') - 0.1
            if t >= to: stamp(cr, "1 YEAR'S NOTICE", W / 2, y0 + 505, t, to, col=(0.1, 0.45, 0.2), size=52, rot=0.04)
        if k == 's1d':
            ts = at(s, 'seventy') - 0.1; tn = at(s, 'no') - 0.1
            card(cr, W / 2 - 430, y0 + h + 20, 860, 120, 0.92)
            if t >= ts: ptext(cr, '77 YEARS', W / 2 - 230, y0 + h + 100, 58, GOLD, pop_k(t, ts), sw=8)
            if t >= tn: ptext(cr, '·   0 MEMBERS LEFT', W / 2 + 160, y0 + h + 100, 50, WHITE, pop_k(t, tn), sw=8)
    if k == 's1c': ptext(cr, 'ONLY I CAN LEAVE', W / 2, 220, 96, GOLD, pop_k(t, at(s, 'Only')) if after('s1c', 'Only', t) else 0, sw=12)
    if k in ('s2a', 's2b'):
        card(cr, W / 2 - 360, 130, 720, 150)
        if after('s2a', 'nineteen', t): ptext(cr, '1952', W / 2 - 170, 238, 96, GOLD, pop_k(t, at(seg('s2a'), 'nineteen')), sw=10)
        if after('s2a', 'Greece', t): ptext(cr, 'TURKEY + GREECE', W / 2 + 150, 225, 44, WHITE, pop_k(t, at(seg('s2a'), 'Greece')), fam='Poppins ExtraBold', sw=7)
    if k == 's2c':
        tj = at(s, 'July') - 0.1
        if t >= tj: card(cr, W / 2 - 420, 130, 840, 130); ptext(cr, 'NATO SUMMIT · ANKARA · JULY 2026', W / 2, 215, fit(cr, 'NATO SUMMIT · ANKARA · JULY 2026', 54, 780), GOLD, pop_k(t, tj), sw=8)
    if k.startswith('s3'):                                                    # active troops bar chart
        x0, y0, w = 560, 140, 800; card(cr, x0, y0, w, 300)
        ptext(cr, 'ACTIVE TROOPS', x0 + w / 2, y0 + 58, 44, WHITE, 1, sw=7)
        rows = (('us', 'USA', 1.3, '~1.3 MILLION', ('s3c', 'one')), ('tr', 'TURKEY', 0.355, '~355,000', ('s3b', 'three')))
        for j, (code, nm, v, lab, (bk, cue)) in enumerate(rows):
            yy = y0 + 100 + j * 90; ball(cr, code, x0 + 60, yy + 30, 30, 'angry', 0, 0)
            t_ = at(seg(bk), cue) - 0.05
            if t < t_: continue
            kk = ease_out(prog(t, t_, t_ + 0.6)); bw = max(14, (w - 380) * v / 1.3 * kk)
            rrect(cr, x0 + 110, yy + 8, bw, 46, 23); cr.set_source_rgb(*(NATO_C if code == 'us' else TR_C)); cr.fill()
            ptext(cr, lab, x0 + 125 + bw, yy + 44, 38, WHITE, clamp(kk * 2), fam='Poppins ExtraBold', anchor='l', sw=6)
        if k == 's3a' and after('s3a', 'second', t): stamp(cr, '#2 IN NATO', W / 2, 520, t, at(s, 'second') - 0.05, col=GOLD[:3], size=64, rot=-0.06)
        if k == 's3d' and after('s3d', 'lose', t): stamp(cr, 'NATO −355,000 TROOPS', W / 2, 540, t, at(s, 'lose') - 0.05, size=60)
    if k == 's4c':
        tm = at(s, 'Montreux') - 0.1
        if t >= tm:
            kk = pop_k(t, tm, 0.3); cr.save(); cr.translate(W / 2, 200); cr.scale(kk, kk); card(cr, -440, -80, 880, 170)
            ptext(cr, 'MONTREUX CONVENTION · 1936', 0, -8, 52, GOLD, 1, sw=8); ptext(cr, 'Turkey regulates warship passage', 0, 56, 36, WHITE, 1, fam='Poppins ExtraBold', sw=6); cr.restore()
        tn = at(s, 'not') - 0.05
        if t >= tn: stamp(cr, 'NOT PART OF NATO', W / 2, 420, t, tn, col=GOLD[:3], size=56, rot=0.05)
    if k == 's5a': slam(cr, 'WHAT NATO WOULD LOSE', W / 2, 220, 90, WHITE, t, at(s, 'lose') - 0.1, maxw=W - 200)
    if k == 's6a':
        ta = at(s, 'Article') - 0.1
        if t >= ta: slam(cr, 'ARTICLE 5', W / 2, 230, 130, (0.6, 0.85, 1), t, ta); emoji(cr, '🛡️', W / 2 + 330, 190, 120 * pop_k(t, ta), 1)
    if k == 's6b':
        ptext(cr, 'ARTICLE 5', W / 2, 150, 70, (0.6, 0.85, 1), 1, sw=10)
        if after('s6b', 'attack', t): ptext(cr, 'AN ATTACK ON ONE', W / 2, 250, 76, WHITE, pop_k(t, at(s, 'attack')), sw=10)
        if after('s6b', 'all', t): ptext(cr, '= AN ATTACK ON ALL', W / 2, 345, 76, GOLD, pop_k(t, at(s, 'all')), sw=10)
    if k == 's6c':
        if after('s6c', 'eight', t): ptext(cr, '8 NEIGHBOURS', W / 2, 200, 90, WHITE, pop_k(t, at(s, 'eight')), sw=12)
    if k == 'tease':
        cr.set_source_rgba(0, 0, 0, 0.4); cr.paint()
        slam(cr, 'WHO WOULD LOSE MORE?', W / 2, 300, 110, WHITE, t, s['t0'] + 0.05, maxw=W - 200)
        if after('tease', 'Turkey', t): ball(cr, 'tr', W / 2 - 330, 560, 130 * pop_k(t, at(s, 'Turkey')), 'shock', 0, 0.4)
        if after('tease', 'NATO', t):
            kk = pop_k(t, at(s, 'NATO')); rrect(cr, W / 2 + 200, 470, 260 * kk, 180 * kk, 30); cr.set_source_rgb(*NATO_C); cr.fill(); ptext(cr, 'NATO', W / 2 + 200 + 130 * kk, 590, 70 * kk + 1, WHITE, kk, sw=0, shadow=False)
        ptext(cr, 'VS', W / 2, 590, 80, GOLD, 1 if after('tease', 'NATO', t) else 0, sw=10)
        if after('tease', 'answer', t): ptext(cr, 'ANSWER AFTER THIS QUICK BREAK', W / 2, 820, fit(cr, 'ANSWER AFTER THIS QUICK BREAK', 60, W - 300), GOLD, pop_k(t, at(s, 'answer')), sw=9); emoji(cr, '⏩', W / 2, 920, 90, 1)
    if k in ('s7a', 's7b', 's7c'):                                            # the summary board
        cr.set_source_rgba(0, 0, 0, 0.35); cr.paint()
        for side, x0, col, ttl in ((0, 150, TR_C, 'TURKEY WOULD LOSE'), (1, W / 2 + 40, NATO_C, 'NATO WOULD LOSE')):
            card(cr, x0, 150, W / 2 - 190, 560, 0.92); rrect(cr, x0, 150, W / 2 - 190, 90, 28); cr.set_source_rgb(*col); cr.fill(); ptext(cr, ttl, x0 + (W / 2 - 190) / 2, 212, 50, WHITE, 1, sw=0, shadow=False)
        sa, sb = seg('s7a'), seg('s7b')
        item(cr, 'Article 5 protection', 210, 320, t, at(sa, 'Five') - 0.1, icon='🛡️')
        item(cr, 'Its seat at the NATO table', 210, 420, t, at(sa, 'seat') - 0.1, icon='🪑')
        item(cr, 'Its 2nd biggest army', W / 2 + 100, 320, t, at(sb, 'army') - 0.1, icon='🪖')
        item(cr, 'Incirlik & Kürecik', W / 2 + 100, 420, t, at(sb, 'Incirlik') - 0.1, icon='📡')
        item(cr, 'Its gateway to the Middle East', W / 2 + 100, 520, t, at(sb, 'gateway') - 0.1, icon='🧭', size=40)
        if k == 's7c' and after('s7c', 'Both', t): stamp(cr, 'BOTH SIDES LOSE', W / 2, 650, t, at(s, 'Both') - 0.05, col=GOLD[:3], size=70, rot=-0.04)
    if k in ('s8a', 's8b'):
        card(cr, W / 2 - 470, 120, 940, 170)
        if after('s8a', 'sixty', t): item(cr, '1966: LEFT THE MILITARY COMMAND', W / 2, 185, t, at(seg('s8a'), 'sixty') - 0.1, col=WHITE, size=44, anchor='c')
        if after('s8a', 'two', t): item(cr, '2009: BACK IN', W / 2, 255, t, at(seg('s8a'), 'two') - 0.1, col=GOLD, size=48, anchor='c')
        if after('s8a', 'member', t) and not after('s8a', 'two', t): stamp(cr, 'STILL A MEMBER', W / 2, 400, t, at(seg('s8a'), 'member') - 0.05, col=(0.1, 0.6, 0.3), size=56)
    if k == 'e1':
        ts = at(s, 'still') - 0.1
        if t >= ts: slam(cr, 'STILL IN NATO ✓'.replace(' ✓', ''), W / 2, 230, 110, GOLD, t, ts); emoji(cr, '✅', W / 2 + 470, 200, 110 * pop_k(t, ts), 1)
    if k == 'cta':
        cr.set_source_rgba(0, 0, 0, 0.5); cr.paint()
        slam(cr, 'WHAT DO YOU THINK?', W / 2, 330, 120, WHITE, t, s['t0'] + 0.05, maxw=W - 200)
        tc = at(s, 'comments') - 0.1
        if t >= tc: chip(cr, 'TELL US IN THE COMMENTS', W / 2, 500, 56, WHITE, INK, pop_k(t, tc, 0.3), 1); emoji(cr, '💬', W / 2 + 470, 490, 100 * pop_k(t, tc), 1)
        ts_ = at(s, 'subscribe') - 0.1
        if t >= ts_: S.subscribe(cr, t, ts_, W / 2 - 60, 700, 1.0)
        for j, code in enumerate(('tr', 'us', 'gr', 'fr')): ball(cr, code, 330 + j * 420, 920, 80, 'happy', 0, 0)
def draw_adclip(cr, t, s):
    i = min(s['nf'], max(1, int((t - s['l0']) * FPS) + 1))
    img = cairo.ImageSurface.create_from_png(os.path.join(s['dir'], f'{i:04d}.png')); cr.set_source_surface(img, 0, 0); cr.paint()
    rrect(cr, 40, 34, 330, 70, 35); cr.set_source_rgba(0, 0, 0, 0.55); cr.fill(); ptext(cr, 'QUICK BREAK', 205, 82, 34, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    k = pop_k(t, s['l0'] + 0.8, 0.3) if t >= s['l0'] + 0.8 else 0
    if k > 0:
        lab = 'DOWNLOAD SPARKWIT · LINK IN THE DESCRIPTION'; y = H - 70; pulse = 1 + 0.04 * math.sin(t * 7)
        cr.save(); cr.translate(W / 2, y); cr.scale(k * pulse, k * pulse); cr.select_font_face('Poppins Black'); cr.set_font_size(46); wd = cr.text_extents(lab).x_advance + 90
        rrect(cr, -wd / 2, -50, wd, 92, 46); cr.set_source_rgb(0.12, 0.85, 0.45); cr.fill(); ptext(cr, lab, 0, 16, 46, WHITE, 1, sw=0, shadow=False); cr.restore()
        emoji(cr, '👇', W / 2 + wd / 2 * k + 30, y + 8 * math.sin(t * 8), 80 * k, 1)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.15)
    if f > 0: cr.set_source_rgba(1, 1, 1, 0.7 * f); cr.paint()
    fo = prog(t, s['l1'] - 0.05, s['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()

# ---------- frame ----------
TMP = {}
def frame_core(cr, t):
    s = cur(t)
    if s['kind'] == 'adclip': draw_adclip(cr, t, s); return
    draw_map(cr, t, s); beat_overlay(cr, t, s); speaker(cr, t, s); chapter_tag(cr, t, s)
    if s['key'] != 'cta': captions(cr, t, s, H - 60)
    fo = prog(t, SEGS[-1]['t1'] - 0.6, SEGS[-1]['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()
def frame(cr, t):
    idx = next((n for n, x in enumerate(SEGS) if x['t0'] <= t < x['t1']), len(SEGS) - 1); s = SEGS[idx]; dt = t - s['t0']
    if idx > 0 and dt < 0.14 and (s.get('newchap') or s['kind'] == 'adclip' or s['key'] in ('tease', 'cta')):
        if 'surf' not in TMP: TMP['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        sf = TMP['surf']; c2 = cairo.Context(sf); c2.set_operator(cairo.OPERATOR_CLEAR); c2.paint(); c2.set_operator(cairo.OPERATOR_OVER); frame_core(c2, t); sf.flush()
        k = 1 - dt / 0.14; sgn = -1 if idx % 2 else 1; cr.set_source_rgb(0, 0, 0); cr.paint()
        for q in range(6): cr.set_source_surface(sf, sgn * k * (W * 0.2 - q * W * 0.033), 0); cr.paint_with_alpha(0.22 if q < 5 else 1.0 - 0.6 * k)
        return
    frame_core(cr, t)
def render_chunk(args):
    i0, i1, path = args
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): cr.identity_matrix(); cr.reset_clip(); frame(cr, i / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait(); return path
def setup():
    global SEGS
    for c in ('tr', 'us', 'gr', 'fr'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(DATA, 'flags', c + '.png'))
    load_geo()
    SEGS, audio, dur = build()
    s6c = seg('s6c'); GEO['neigh_t'] = {nm: at(s6c, nm) - 0.05 for nm in NEIGH}
    return audio, dur
def main():
    audio, dur = setup()
    for s in SEGS: print(f"{s['key']:6} {s['t0']:7.2f}-{s['t1']:7.2f} {s.get('chap') or ''}")
    print('dur', round(dur, 2))
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); cr.reset_clip(); frame(cr, float(ts)); surf.write_to_png(f'{OUT}/pv_{ts}.png')
        return
    n = int(dur * SR); v = np.zeros(n)
    for t0, sig in audio: i = int(t0 * SR); v[i:i + len(sig)] += sig[:n - i]
    ev = [('boom', 0.0)]
    for s in SEGS:
        if s.get('newchap') or s['kind'] == 'adclip' or s['key'] in ('tease', 'cta'): ev.append(('whoosh', max(0, s['t0'] - 0.25)))
    for key, word in (('s1a', 'No'), ('s1b', 'one'), ('s3a', 'second'), ('s3d', 'lose'), ('s4c', 'not'), ('s6d', 'stand'), ('s7c', 'Both'), ('h3', 'what')):
        ev.append(('boom', at(seg(key), word)))
    for key, word in (('s5b', 'Incirlik'), ('s5c', 'Kurecik'), ('s5d', 'Izmir'), ('s7a', 'Five'), ('s7a', 'seat'), ('s7b', 'army'), ('s7b', 'Incirlik'), ('s7b', 'gateway'), ('s2c', 'Ankara')):
        ev.append(('ding', at(seg(key), word)))
    S.W, S.H, S.SR = W, H, SR
    S.write_wav(f'{OUT}/mix.wav', S.sfx_track(dur, ev, v, 0.0))
    nfr = int(dur * FPS); workers = os.cpu_count() or 4; b = np.linspace(0, nfr, workers * 3 + 1).astype(int)
    parts = [(int(x), int(y), f'{OUT}/part{k:02d}.mp4') for k, (x, y) in enumerate(zip(b[:-1], b[1:]))]
    with Pool(workers) as p: done = p.map(render_chunk, parts)
    open(f'{OUT}/parts.txt', 'w').write(''.join(f"file '{os.path.abspath(d)}'\n" for d in done))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/what-if-turkey-left-nato-16x9.mp4'], check=True)
    for d in done: os.remove(d)
    print('done')
if __name__ == '__main__':
    main()
