# GeoBall Wars channel trailer (16:9, ~45 s) for the "channel trailer for people who haven't subscribed" slot.
# Word-synced like the interview Short: every caption word, pop-up and cut lands on the word that names it.
# Usage: python3 chtrailer.py <data_dir> <logo.png> <out_dir> [--preview t1,t2,...]
import os, sys, math, cairo, numpy as np
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, chip, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, hexc, SR
from cashow import tts, load, tighten
W, H, FPS = 1920, 1080, 30
NARR = ('en-US-GuyNeural', '+8%')
VO = {'ca': ('en-CA-LiamNeural', '+10%'), 'in': ('en-IN-PrabhatNeural', '+8%'), 'au': ('en-AU-WilliamNeural', '+10%'), 'ph': ('fil-PH-AngeloNeural', '+8%'), None: NARR}
COLS = {'ca': hexc('#E8333F')[:3], 'in': hexc('#FF8C2B')[:3], 'au': hexc('#2E5BFF')[:3], 'ph': hexc('#3D7BFF')[:3]}
SEG = [('ca', 'k1', "Sorry… but I'm here to win, eh!", 0.05),
       ('in', 'k2', "Bhai, today I win everything!", 0.05),
       ('au', 'k3', "Not again, mate!", 0.15),
       (None, 'logo', "Welcome to GeoBall Wars!", 0.5),
       (None, 'facts', "Countries battle with real facts. Size. People. Coastline. Food. Even Christmas!", 0.3),
       ('ph', 'q1', "I start Christmas in September!", 0.1),
       ('ca', 'q2', "Sorry… two hundred thousand kilometres of coast!", 0.1),
       ('in', 'q3', "One point four six billion people!", 0.3),
       (None, 'twist', "Every battle ends with a twist… and YOU pick the winner!", 0.6),
       (None, 'series', "Philippines versus the World. Canada versus the World. And epic team battles!", 0.4),
       (None, 'end', "New battles every week. Subscribe, and comment who should fight next!", 3.0)]
LOGO = None

def build(out):
    segs, audio, t = [], [], 0.0
    for who, key, txt, tail in SEG:
        v, r = VO[who]; p = f'{out}/{key}.mp3'; words = tts(txt, v, r, p); sig = load(p)
        sig, words = tighten(sig, words); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
        segs.append(dict(who=who, key=key, text=txt, t0=t, l0=t, l1=t + len(sig) / SR, words=[(t + a, t + b, x) for a, b, x in words]))
        audio.append((t, sig)); t += len(sig) / SR + tail; segs[-1]['t1'] = t
    return segs, audio, t
def at(s, word, n=0):
    hits = [a for a, b, x in s['words'] if x.lower().strip('?!.,…').startswith(word.lower())]
    return hits[n] if len(hits) > n else s['l0']
def talking(t, s):
    e = 0.0
    for a, b, _ in s['words']:
        if a - 0.02 <= t <= b + 0.05: e = max(e, math.sin(math.pi * clamp((t - a) / max(0.12, min(0.3, b - a)))))
    return e

# ---------- backgrounds ----------
def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
def vignette(cr, a=0.6):
    g = cairo.RadialGradient(W / 2, H / 2, 380, W / 2, H / 2, 1150); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()
def stage(cr, t, colL=None, colR=None, ray=(1, 1, 1)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.03, 0.04, 0.14); g.add_color_stop_rgb(1, 0.08, 0.05, 0.2); cr.set_source(g); cr.paint()
    for j in range(36):
        a = j / 36 * 2 * math.pi + t * 0.12; cr.new_path(); cr.move_to(W / 2, H / 2); cr.line_to(W / 2 + 2600 * math.cos(a), H / 2 + 2600 * math.sin(a)); cr.line_to(W / 2 + 2600 * math.cos(a + 0.07), H / 2 + 2600 * math.sin(a + 0.07)); cr.close_path(); cr.set_source_rgba(*ray, 0.05); cr.fill()
    if colL: glow(cr, 0, H * 0.6, 1000, colL, 0.45)
    if colR: glow(cr, W, H * 0.6, 1000, colR, 0.45)
    for q in range(60): cr.new_path(); cr.arc((q * 331) % W, (q * 197) % H, 1.5 + q % 3, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.25 + 0.3 * math.sin(t * 2 + q)); cr.fill()

def captions(cr, t, s, y=1000):
    ws = s['words']
    if not ws or t < ws[0][0] - 0.05 or t > s['l1'] + 0.35: return
    groups, cur = [], []
    for wd in ws:
        cur.append(wd)
        if len(cur) == 5 or wd[2][-1:] in '.!?,…': groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = groups[0]
    for gr in groups:
        if t >= gr[0][0] - 0.05: g = gr
    ups = [x[2].upper() for x in g]; size = 64; cr.select_font_face('Poppins Black'); cr.set_font_size(size); sp = cr.text_extents(' ').x_advance * 1.6
    ci = max([j for j, x in enumerate(g) if x[0] <= t + 0.02] or [0]); wds = [cr.text_extents(u).x_advance * 1.08 for u in ups]
    total = sum(wds) + sp * (len(ups) - 1); sc = min(1.0, 1700 / total); cr.save(); cr.translate(W / 2, y); cr.scale(sc, sc); x = -total / 2
    for j, (u, wd) in enumerate(zip(ups, wds)):
        if g[j][0] > t + 0.02: break
        cr.save(); cr.translate(x + wd / 2, 0)
        if j == ci: kk = 1 + 0.14 * math.sin(math.pi * clamp((t - g[j][0]) / 0.18)); cr.scale(kk, kk)
        ptext(cr, u, 0, 0, size, GOLD if j == ci else WHITE, 1, sw=11); cr.restore(); x += wd + sp
    cr.restore()

# ---------- scenes ----------
NAME = {'ca': 'CANADA', 'in': 'INDIA', 'au': 'AUSTRALIA', 'ph': 'PHILIPPINES'}
QPOP = {'q1': ('september', '🎄', 'CHRISTMAS IN SEPTEMBER'), 'q2': ('two', '🏖️', '200,000 KM OF COAST'), 'q3': ('one', '👥', '1.46 BILLION PEOPLE')}
XPOS = {'k1': -420, 'k2': 420, 'k3': 0, 'q1': -380, 'q2': 380, 'q3': -380}
def sc_closeup(cr, t, s):
    who = s['who']; col = COLS[who]; z = 1 + 0.12 * math.exp(-(t - s['t0']) * 8) + 0.04 * prog(t, s['t0'], s['t1'])
    sh = (math.sin(t * 80) * 14 * math.exp(-(t - s['t0']) * 6))
    cr.save(); cr.translate(W / 2 + sh, H / 2); cr.scale(z, z); cr.translate(-W / 2, -H / 2)
    stage(cr, t, col, col, col); e = talking(t, s)
    mood = 'shock' if who == 'au' else ('happy' if s['key'][0] == 'q' else 'angry')
    ball(cr, who, W / 2 + XPOS[s['key']], 540 - e * 30, 300, mood, 0.05 * e, 0)
    cr.restore()
    x = W / 2 + XPOS[s['key']]; rrect(cr, x - 170, 900 - 120, 340, 70, 35); cr.set_source_rgb(*col); cr.fill(); ptext(cr, NAME[who], x, 900 - 72, 40, WHITE, 1, sw=0, shadow=False)
    if s['key'] in QPOP:
        word, em, lab = QPOP[s['key']]; tq = at(s, word) - 0.1; side = -1 if XPOS[s['key']] > 0 else 1
        if t >= tq:
            k = pop_k(t, tq, 0.3); emoji(cr, em, W / 2 + side * 420, 380, 220 * k, 1, rot=0.1 * math.sin(t * 5)); chip(cr, lab, W / 2 + side * 420, 640, 54, GOLD, INK, k, 1)
    if who == 'au':
        for j, c in enumerate(('ca', 'in')): ball(cr, c, 260 + j * 1400, 560, 150, 'angry', 0, 0.5 if j == 0 else -0.5)
    vignette(cr)
def logo_circle(cr):
    r = LOGO.get_width() / 2; cr.new_path(); cr.arc(0, 0, r * 0.985, 0, 2 * math.pi); cr.clip(); cr.translate(-r, -LOGO.get_height() / 2); cr.set_source_surface(LOGO, 0, 0); cr.paint()
def sc_logo(cr, t, s):
    stage(cr, t, (1, 0.75, 0.2), (0.3, 0.5, 1))
    tl = at(s, 'GeoBall') - 0.25; k = pop_k(t, tl, 0.45) if t >= tl else 0
    if k > 0:
        for j in range(24):
            a = j / 24 * 2 * math.pi + t * 0.4; r1 = 900 * min(1, k)
            cr.new_path(); cr.move_to(W / 2, 470); cr.line_to(W / 2 + r1 * math.cos(a), 470 + r1 * math.sin(a)); cr.line_to(W / 2 + r1 * math.cos(a + 0.06), 470 + r1 * math.sin(a + 0.06)); cr.close_path(); cr.set_source_rgba(1, 0.85, 0.3, 0.18); cr.fill()
        sx = math.sin(t * 70) * 16 * math.exp(-(t - tl) * 5); sz = 0.78 * k
        cr.save(); cr.translate(W / 2 + sx, 470); cr.scale(sz, sz); logo_circle(cr); cr.restore()
    tw_ = at(s, 'Welcome') - 0.1
    if t >= tw_ and t < tl: slam(cr, 'WELCOME TO', W / 2, 520, 130, WHITE, t, tw_)
    f = 1 - prog(t, tl + 0.2, tl + 0.5)
    if t >= tl + 0.2 and f > 0: cr.set_source_rgba(1, 1, 1, 0.6 * f); cr.paint()
    vignette(cr, 0.5)
TILES = [('size', '📏', 'SIZE'), ('people', '👥', 'PEOPLE'), ('coastline', '🏖️', 'COASTLINE'), ('food', '🍛', 'FOOD'), ('christmas', '🎄', 'CHRISTMAS')]
def sc_facts(cr, t, s):
    stage(cr, t, hexc('#3D7BFF')[:3], hexc('#FF4D5E')[:3])
    tr = at(s, 'real') - 0.1
    ball(cr, 'ph', 330, 720 - abs(math.sin(t * 5)) * 12, 150, 'angry', 0, 0.6); ball(cr, 'jp', W - 330, 720 - abs(math.sin(t * 5 + 1)) * 12, 150, 'angry', 0, -0.6)
    tb = at(s, 'battle') - 0.1
    if t >= tb: emoji(cr, '⚡', W / 2, 720, 160 * pop_k(t, tb, 0.3), 1, rot=0.2 * math.sin(t * 8))
    if t >= tr: slam(cr, 'REAL FACTS', W / 2, 200, 120, GOLD, t, tr)
    for j, (word, em, lab) in enumerate(TILES):
        tj = at(s, word) - 0.08
        if t < tj: continue
        k = pop_k(t, tj, 0.3); x = 330 + j * 315; cr.save(); cr.translate(x, 420); cr.scale(k, k)
        rrect(cr, -140, -95, 280, 190, 30); cr.set_source_rgba(0.05, 0.06, 0.15, 0.9); cr.fill_preserve(); cr.set_source_rgb(*GOLD[:3]); cr.set_line_width(5); cr.stroke()
        emoji(cr, em, 0, -25, 90, 1); ptext(cr, lab, 0, 62, fit(cr, lab, 40, 250), WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False); cr.restore()
    vignette(cr, 0.5)
def sc_twist(cr, t, s):
    stage(cr, t, hexc('#22B357')[:3], hexc('#FF8C2B')[:3])
    for c, x, lk in (('pk', 520, 0.6), ('in', W - 520, -0.6)): ball(cr, c, x, 640 - abs(math.sin(t * 6 + x)) * 14, 190, 'angry', 0, lk)
    tt = at(s, 'twist') - 0.1
    if t >= tt: slam(cr, '4 — 4', W / 2, 330, 200, WHITE, t, tt); emoji(cr, '😱', W / 2, 640, 150 * pop_k(t, tt, 0.3), 1)
    ty = at(s, 'YOU') - 0.1
    if t >= ty:
        cr.set_source_rgba(0, 0, 0, 0.35 * clamp((t - ty) * 4)); cr.paint()
        slam(cr, 'YOU PICK THE WINNER!', W / 2, 520, 150, GOLD, t, ty, maxw=1700)
        for j in range(6):                                   # comment bubbles flying in
            tj = ty + 0.25 + j * 0.15
            if t < tj: continue
            k = pop_k(t, tj, 0.25); x = 260 + (j % 3) * 700; y = 830 + (j // 3) * 110
            cr.save(); cr.translate(x, y); cr.scale(k, k); rrect(cr, -120, -45, 240, 90, 30); cr.set_source_rgb(1, 1, 1); cr.fill()
            emoji(cr, '💬', -70, 0, 56, 1); ball(cr, ('pk', 'in', 'ph', 'au', 'ca', 'us')[j], 50, 0, 34, 'happy', 0, 0); cr.restore()
    vignette(cr, 0.5)
CARDS = [('philippines', 'PHILIPPINES vs THE WORLD', hexc('#3D7BFF')[:3], ['ph'], ['es', 'fr', 'jp']),
         ('canada', 'CANADA vs THE WORLD', hexc('#E8333F')[:3], ['ca'], ['in', 'kr', 'jp']),
         ('team', 'EPIC TEAM BATTLES', hexc('#FFC233')[:3], ['au', 'ph'], ['us', 'ca'])]
def sc_series(cr, t, s):
    stage(cr, t, (0.4, 0.3, 1), (1, 0.3, 0.5))
    for j, (word, title, col, a_, b_) in enumerate(CARDS):
        tj = at(s, word) - 0.12
        if t < tj: continue
        k = ease_out(prog(t, tj, tj + 0.35)); x = 330 + j * 630; y = lerp(1300, 470, k)
        cr.save(); cr.translate(x, y); cr.rotate(0.03 * (j - 1))
        rrect(cr, -290, -300, 580, 600, 40); cr.set_source_rgba(*col, 0.25); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(8); cr.stroke()
        ptext(cr, title, 0, -210, fit(cr, title, 54, 520), WHITE, 1, sw=8)
        apos = [(-160, 30)] if len(a_) == 1 else [(-200, -10), (-130, 90)]
        bpos = [(130, -20), (215, 45), (130, 120)] if len(b_) == 3 else [(130, -10), (200, 90)]
        for (bx, by), c in zip(apos, a_): ball(cr, c, bx, by, 100 if len(a_) == 1 else 70, 'angry', 0, 0.6)
        ptext(cr, 'VS', 0, 60, 64, GOLD, 1, sw=9)
        for (bx, by), c in zip(bpos, b_): ball(cr, c, bx, by, 58 if len(b_) == 3 else 70, 'angry', 0, -0.6)
        cr.restore()
    vignette(cr, 0.5)
def sc_end(cr, t, s):
    stage(cr, t, (1, 0.75, 0.2), (0.3, 0.5, 1))
    k0 = ease_out(prog(t, s['t0'], s['t0'] + 0.5))
    cr.save(); cr.translate(W / 2, 330); sz = 0.42 * k0 + 0.01; cr.scale(sz, sz); logo_circle(cr); cr.restore()
    tw_ = at(s, 'week') - 0.1
    if t >= tw_: chip(cr, 'NEW BATTLES EVERY WEEK', W / 2, 640, 56, GOLD, INK, pop_k(t, tw_), 1)
    ts = at(s, 'Subscribe') - 0.1
    if t >= ts: S.subscribe(cr, t, ts, W / 2 - 60, 790, 1.0)
    tc = at(s, 'comment') - 0.1
    if t >= tc: chip(cr, 'COMMENT WHO SHOULD FIGHT NEXT', W / 2, 930, 50, WHITE, INK, pop_k(t, tc), 1)
    codes = ['au', 'ph', 'us', 'ca', 'in', 'pk', 'jp', 'gb', 'fr', 'ru', 'id', 'gr']          # ball parade
    for j, c in enumerate(codes):
        x = (j * 190 + t * 140) % (W + 300) - 150; ball(cr, c, x, 1040 - abs(math.sin(t * 6 + j)) * 18, 60, 'happy', 0, 0)
    vignette(cr, 0.4)

SCENE = {'k1': sc_closeup, 'k2': sc_closeup, 'k3': sc_closeup, 'q1': sc_closeup, 'q2': sc_closeup, 'q3': sc_closeup, 'logo': sc_logo, 'facts': sc_facts, 'twist': sc_twist, 'series': sc_series, 'end': sc_end}
def frame(cr, t, segs):
    s = next((x for x in segs if x['t0'] <= t < x['t1']), segs[-1])
    SCENE[s['key']](cr, t, s)
    if s['key'] != 'end' or t < at(s, 'Subscribe') - 0.1: captions(cr, t, s)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.1)
    if f > 0 and s is not segs[0]: cr.set_source_rgba(1, 1, 1, 0.45 * f); cr.paint()
    fo = prog(t, segs[-1]['t1'] - 0.5, segs[-1]['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()

def main():
    global LOGO
    data, logo, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    for c in ('au', 'ph', 'us', 'ca', 'in', 'pk', 'jp', 'gb', 'fr', 'ru', 'id', 'gr', 'es', 'kr'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
    LOGO = cairo.ImageSurface.create_from_png(logo)
    segs, audio, dur = build(out)
    for s in segs: print(f"{s['key']:6} {s['t0']:6.2f}-{s['t1']:6.2f}")
    print('dur', round(dur, 2))
    S.W, S.H, S.SR = W, H, SR; draw = lambda cr, t: frame(cr, t, segs)
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); draw(cr, float(ts)); surf.write_to_png(f'{out}/pv_{ts}.png')
        return
    n = int(dur * SR); v = np.zeros(n)
    for t0, sig in audio: i = int(t0 * SR); v[i:i + len(sig)] += sig[:n - i]
    sl = {s['key']: s for s in segs}
    ev = [('boom', 0.0)] + [('whoosh', max(0, s['t0'] - 0.25)) for s in segs[1:]] + [('boom', at(sl['logo'], 'GeoBall') - 0.25), ('ding', at(sl['logo'], 'GeoBall'))] + \
         [('pop', at(sl['facts'], w)) for w, _, _ in TILES] + [('boom', at(sl[q], QPOP[q][0]) - 0.1) for q in QPOP] + [('boom', at(sl['twist'], 'twist')), ('boom', at(sl['twist'], 'YOU'))] + \
         [('whoosh', at(sl['series'], w) - 0.15) for w, *_ in CARDS] + [('pop', at(sl['end'], 'Subscribe') + 1.2), ('ding', at(sl['end'], 'Subscribe') + 1.3)]
    S.write_wav(f'{out}/trailer.wav', S.sfx_track(dur, ev, v, 0.0))
    S.render(f'{out}/geoball-wars-channel-trailer.mp4', dur, draw, f'{out}/trailer.wav'); print('done')
if __name__ == '__main__':
    main()
