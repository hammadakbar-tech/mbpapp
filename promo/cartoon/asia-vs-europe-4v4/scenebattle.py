# GeoBall Wars: TEAM ASIA (PH, VN, ID, MY) vs TEAM EUROPE (GR, FR, IT, RO), scene battle, 9:16 Short. No maps.
#   python3 scenebattle.py <data_dir> <out_dir> [--preview t,...]
# Opens with a twist (the island king loses at islands), then a themed high-quality scene for every duel with parallax,
# soft-focus backgrounds, camera push-ins on the speaker, lip-synced voices, fireballs, bandages, a Sparkwit ad at half-time
# (2-2) and a 4-4 tie decided by the most-liked comment.
import os, sys, math, subprocess, cairo, numpy as np
from multiprocessing import Pool
DATA, OUT = sys.argv[1], sys.argv[2]
_argv = sys.argv; sys.argv = ['asia4eu4.py', 'short', DATA, os.path.join(os.path.dirname(OUT.rstrip('/')), 'a4e4')]
import asia4eu4 as E                                   # proven helpers: voices, lip-sync, mouths, blasts, bandages, captions
sys.argv = _argv
import season as S, warballs as B, scenes as SC
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, chip, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, ease_io, hexc, SR

W, H, FPS = 1080, 1920, 30
A_C, N_C = E.A_C, E.N_C; NAVY = (0.03, 0.05, 0.14)
C = E.C; ASIA, NAM = E.ASIA, E.NAM
SCENE_OF = {'wc': 'stadium', 'cof': 'coffee', 'tour': 'paris', 'ppl': 'crowd', 'oly': 'temple', 'tow': 'skyline', 'ten': 'arena'}
ORDER = ['wc', 'cof', 'tour', 'ppl', 'oly', 'tow', 'ten']          # duels 2..8 (duel 1, islands, is the twist opening)
DUELS = E.DUELS
NUMW = E.NUMW
BEATS_HEAD = [
 ('h1', 'gr', "Six thousand islands! I'm the island king of the world!", 0.25, 'islands', 'hook1'),
 ('h2', 'ph', "Seven thousand six hundred and forty one.", 0.35, 'islands', 'hook2'),
 ('h3', 'gr', "Wait… what?!", 0.3, 'islands', 'hook3'),
 ('s1', None, "Duel one goes to Asia! Team Asia versus Team Europe!", 0.2, 'faceoff', 'title'),
 ('roll', None, "Philippines, Vietnam, Indonesia, Malaysia! Versus Greece, France, Italy, Romania! Eight duels. Let's go!", 0.3, 'faceoff', 'roll'),
]
TEASE = "Two all! Four more duels, right after this quick break!"
END = [('ph', "Four all?! It's a tie!"), ('gr', "Then let the comments decide!")]
CTA = "The most liked comment decides the winner! Comment your team, and subscribe!"
AD_AFTER = 4                                                        # after duel 4 (score 2-2)
TIE = 4

# ---------- timeline ----------
SEGS = []
def build():
    os.makedirs(OUT, exist_ok=True); segs, audio, t = [], [], 0.0
    def say(key, who, txt, tail, scene, kind, **kw):
        nonlocal t
        v, r = (C[who][2], '+4%') if who else E.NARR
        sig, words = E.voice_line(txt, v, r); sig = sig.astype(float); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
        segs.append(dict(key=key, who=who, text=txt, t0=t, l0=t, l1=t + len(sig) / SR, words=[(t + a, t + b, x) for a, b, x in words],
                         env=E.envelope(sig), scene=scene, kind=kind, **kw))
        audio.append((t, sig)); t += len(sig) / SR + tail; segs[-1]['t1'] = t
    for key, who, txt, tail, scene, kind in BEATS_HEAD: say(key, who, txt, tail, scene, kind)
    for i, d in enumerate(ORDER, 2):
        a, n, ttl, win, la, ln, second, ww, vals, labs = DUELS[d]; sc = SCENE_OF[d]
        say(f'd{i}c', None, f"{'Final duel' if i == 8 else 'Duel ' + NUMW[i]}: {ttl.lower().replace('10s', 'tens')}!", 0.1, sc, 'card', di=i)
        first, sec = (('N', ln), ('A', la)) if second == 'A' else (('A', la), ('N', ln))
        say(f'd{i}x', a if first[0] == 'A' else n, first[1][0], 0.15, sc, 'line', di=i, side=first[0])
        say(f'd{i}y', a if sec[0] == 'A' else n, sec[1][0], 1.3, sc, 'line', di=i, side=sec[0])
        if i == AD_AFTER:
            say('tease', None, TEASE, 0.5, 'faceoff', 'tease')
            import wave
            td = os.path.join(DATA, '..', 'trailer'); fd = os.path.join(td, 'fr_short'); nf = len([f for f in os.listdir(fd) if f.endswith('.png')])
            with wave.open(os.path.join(td, 'cut.wav')) as wv: sig = np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768
            sig = sig / max(1e-6, np.abs(sig).max()) * 0.75
            t += 0.2; segs.append(dict(key='ad', kind='adclip', who=None, text='', t0=t - 0.2, l0=t, l1=t + nf / FPS, t1=t + nf / FPS + 0.3, words=[], nf=nf, dir=fd, scene='faceoff'))
            audio.append((t, sig)); t += nf / FPS + 0.3
    say('e1', END[0][0], END[0][1], 0.2, 'faceoff', 'end1'); say('e2', END[1][0], END[1][1], 0.2, 'faceoff', 'end2'); say('cta', None, CTA, 3.0, 'faceoff', 'cta')
    return segs, audio, t
def at(s, word, n=0):
    w = word.lower(); ex = [a for a, b, x in s['words'] if x.lower().strip('?!.,…') == w]
    pre = [a for a, b, x in s['words'] if x.lower().strip('?!.,…').startswith(w)]
    hits = ex if len(ex) > n else pre
    return hits[n] if len(hits) > n else s['l0']
def seg(key): return next(s for s in SEGS if s['key'] == key)
def cur(t): return next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1])
def duel(i): return DUELS[ORDER[i - 2]]
def win_time(i):
    if i == 1: return at(seg('h2'), 'one')
    return at(seg(f'd{i}y'), duel(i)[7])
def results(t):
    """[(time, winner side, loser code, duel index)] for every hit that has landed by t."""
    out = []
    if t >= win_time(1): out.append((win_time(1), 'A', 'gr', 1))
    for i in range(2, 9):
        tw_ = win_time(i)
        if t >= tw_: d = duel(i); out.append((tw_, d[3], d[1] if d[3] == 'A' else d[0], i))
    return out
def score(t): r = results(t); return sum(1 for x in r if x[1] == 'A'), sum(1 for x in r if x[1] == 'N')
def wounds(code, t): return sum(1 for tw_, _, c, _ in results(t) if c == code and t >= tw_ + 0.35)
def value_time(i, side):
    for k in ('x', 'y'):
        s = seg(f'd{i}{k}')
        if s['side'] == side: d = duel(i); return at(s, d[4][1] if side == 'A' else d[5][1])

# ---------- camera: zoom + pan per shot, handheld sway, impact shake ----------
def shot(s, t):
    k = s['kind']
    if k == 'hook1': return 1.18, -150
    if k == 'hook2': return 1.05, 60
    if k == 'hook3': return 1.3, -200
    if k == 'line':
        right = s['side'] == 'A'; return 1.14, 150 if right else -150
    if k == 'card': return 1.0, 0
    return 1.0, 0
def cam(t):
    s = cur(t); idx = SEGS.index(s); z1, p1 = shot(s, t); z0, p0 = shot(SEGS[idx - 1], t) if idx else (z1, p1)
    if idx and SEGS[idx - 1]['scene'] != s['scene']: z0, p0 = z1 * 1.08, p1
    k = ease_io(prog(t, s['t0'], s['t0'] + 0.7)); z = lerp(z0, z1, k) * (1 + 0.04 * prog(t, s['t0'], s['t1'])); p = lerp(p0, p1, k)
    sh = 0.0
    for tw_, *_ in results(t): sh = max(sh, 1 - (t - tw_) / 0.55)
    ox, oy = 10 * math.sin(t * 0.9) + sh * 30 * math.sin(t * 91), 8 * math.sin(t * 1.3 + 1) + sh * 26 * math.cos(t * 73)
    return z, p, ox, oy, sh
BG = {}
def draw_scene(cr, t, s):
    """Background drawn at half resolution then scaled up: a soft, out-of-focus plate behind sharp characters."""
    z, p, ox, oy, sh = cam(t)
    if 'surf' not in BG: BG['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 2, H // 2)
    sf = BG['surf']; c2 = cairo.Context(sf); c2.scale(0.5, 0.5)
    c2.translate(W / 2 + ox, H * 0.62 + oy); c2.scale(z, z); c2.translate(-W / 2, -H * 0.62)
    c2.rectangle(-W, -H, 3 * W, 3 * H); c2.set_source_rgb(0, 0, 0); c2.fill()
    if s['scene'] == 'faceoff': SC.faceoff(c2, t, -p * 0.5, A_C, N_C)
    else: SC.SCENES[s['scene']](c2, t, -p)
    sf.flush(); cr.save(); cr.scale(2, 2); cr.set_source_surface(sf, 0, 0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint(); cr.restore()
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.75); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55); cr.set_source(g); cr.paint()
    if sh > 0: cr.set_source_rgba(1, 0.6, 0.3, 0.25 * sh); cr.paint()
    return z, p, ox, oy

# ---------- characters ----------
def fighter(cr, t, code, x, y, r, mood, look, s=None, hit_t=None):
    """A ball on the ground: contact shadow, wounds, a fresh hit (recoil, red flash, stars), lip-synced mouth if speaking."""
    e = E.lip(s, t) if (s is not None and s.get('who') == code) else 0.0
    sh = cairo.RadialGradient(x, y + r * 0.95, 0, x, y + r * 0.95, r); sh.add_color_stop_rgba(0, 0, 0, 0, 0.45); sh.add_color_stop_rgba(1, 0, 0, 0, 0)
    cr.save(); cr.translate(x, y + r * 0.95); cr.scale(1, 0.22); cr.translate(-x, -(y + r * 0.95)); cr.set_source(sh); cr.arc(x, y + r * 0.95, r, 0, 2 * math.pi); cr.fill(); cr.restore()
    dx, flash = 0.0, 0.0
    if hit_t is not None and t >= hit_t:
        a = t - hit_t; dx = math.sin(a * 40) * 26 * max(0, 1 - a / 0.6) + (-1 if look > 0 else 1) * 50 * max(0, 1 - a / 0.9); flash = max(0, 1 - a / 0.5)
    yy = y - e * 18
    ball(cr, code, x + dx, yy, r, mood, 0.03 * e, look); E.bandages(cr, x + dx, yy, r, wounds(code, t))
    if s is not None and s.get('who') == code: E.draw_mouth(cr, x + dx, yy, r, e, mood, look)
    if flash > 0: cr.new_path(); cr.arc(x + dx, yy, r, 0, 2 * math.pi); cr.set_source_rgba(1, 0.1, 0.05, 0.5 * flash); cr.fill()
    if hit_t is not None and hit_t <= t < hit_t + 1.6:
        a = t - hit_t
        if a < 0.5: emoji(cr, '💥', x + dx, yy - r * 0.2, r * 1.6 * pop_k(t, hit_t, 0.2), clamp(1 - a / 0.5))
        for q in range(3):
            ang = t * 5 + q * 2.09; emoji(cr, '⭐', x + dx + math.cos(ang) * r * 0.8, yy - r * 1.15 + math.sin(ang) * r * 0.2, r * 0.3, clamp(1.6 - a))
    return x + dx, yy
def name_chip(cr, code, x, y, k=1):
    col = A_C if code in ASIA else N_C; chip(cr, C[code][0], x, y, 32, col, WHITE, k, 1)
def fireball(cr, t, tw_, x0, y0, x1, y1, col):
    if not (tw_ - 0.8 <= t < tw_ + 2.0): return
    k = clamp((t - (tw_ - 0.8)) / 0.8)
    if t < tw_:
        for q in range(16):
            kk = clamp(k - q * 0.022); x = lerp(x0, x1, kk); y = lerp(y0, y1, kk) - math.sin(math.pi * kk) * 260
            cr.new_path(); cr.arc(x, y, 30 - q * 1.5, 0, 2 * math.pi); cr.set_source_rgba(*(col if q else (1, 1, 0.85)), 0.9 - q * 0.05); cr.fill()
        E.glow(cr, lerp(x0, x1, k), lerp(y0, y1, k) - math.sin(math.pi * k) * 260, 120, (1, 0.8, 0.4), 0.6)
    else: E.blast(cr, x1, y1, t - tw_, 1.0, 7)

# ---------- overlays ----------
def hud(cr, t):
    a, n = score(t); top = 110; x0 = 30; wd = W - 60
    rrect(cr, x0, top, wd, 120, 30); cr.set_source_rgba(*NAVY, 0.85); cr.fill()
    for xx, col, nm, sc_ in ((x0 + wd * 0.2, N_C, 'TEAM EUROPE', n), (x0 + wd * 0.8, A_C, 'TEAM ASIA', a)):
        ptext(cr, nm, xx, top + 42, 32, col, 1, fam='Poppins ExtraBold', sw=0, shadow=False); ptext(cr, str(sc_), xx, top + 104, 58, WHITE, 1, sw=0, shadow=False)
    ptext(cr, 'SCORE', W / 2, top + 50, 26, GOLD, 1, fam='Poppins ExtraBold', sw=0, shadow=False); ptext(cr, 'VS', W / 2, top + 100, 44, WHITE, 1, sw=0, shadow=False)
def stat_panel(cr, t, i):
    d = duel(i); vals, labs = d[8], d[9]; pw = W - 80; px = 40; py = 270
    rrect(cr, px, py, pw, 250, 30); cr.set_source_rgba(*NAVY, 0.82); cr.fill()
    ptext(cr, d[2], W / 2, py + 54, fit(cr, d[2], 52, pw - 60), WHITE, 1, sw=8)
    vmax = max(vals)
    for j, (side, col) in enumerate((('N', N_C), ('A', A_C))):
        code = d[1] if side == 'N' else d[0]; yy = py + 110 + j * 70
        ball(cr, code, px + 46, yy + 22, 24, 'angry', 0, 0)
        tv = value_time(i, side)
        if tv is None or t < tv - 0.05: continue
        k = ease_out(prog(t, tv - 0.05, tv + 0.6)); v = vals[0 if side == 'A' else 1]; bw = max(12, (pw - 400) * (v / vmax) * k)
        rrect(cr, px + 82, yy, bw, 44, 22); cr.set_source_rgb(*col); cr.fill()
        ptext(cr, labs[0 if side == 'A' else 1], px + 82 + bw + 16, yy + 36, 38, WHITE, clamp(k * 2), fam='Poppins ExtraBold', anchor='l', sw=6)
    tw_ = win_time(i)
    if t >= tw_:
        win = d[3]; col = A_C if win == 'A' else N_C; txt = ('TEAM ASIA' if win == 'A' else 'TEAM EUROPE') + ' SCORES!'
        kk = prog(t, tw_, tw_ + 0.22); s_ = lerp(2.4, 1, ease_out(kk))
        cr.save(); cr.translate(W / 2, py + 330); cr.rotate(-0.04); cr.scale(s_, s_); rrect(cr, -340, -60, 680, 100, 24); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
        ptext(cr, txt, 0, 20, fit(cr, txt, 58, 640), WHITE, 1, sw=0, shadow=False); cr.restore()
GROUND = 1470
def duel_frame(cr, t, s):
    i = s['di']; d = duel(i); a_code, n_code = d[0], d[1]
    stat_panel(cr, t, i)
    tw_ = win_time(i); won = s['key'].endswith('y') and t >= tw_
    k = ease_out(prog(t, s['t0'], s['t0'] + 0.4)) if s['kind'] == 'card' else 1
    pos = {}
    for side, code, x, look in (('N', n_code, 250, 0.6), ('A', a_code, W - 250, -0.6)):
        spk = s.get('who') == code; r = 185 if spk else 160
        xx = lerp(-260 if side == 'N' else W + 260, x, k)
        mood = ('happy' if d[3] == side else 'shock') if won else 'angry'
        hit = tw_ if (s['key'].endswith('y') and d[3] != side) else None
        if hit is not None and t >= hit + 0.6: mood = 'sad'
        pos[side] = fighter(cr, t, code, xx, GROUND - r, r, mood, look, s, hit)
        name_chip(cr, code, xx, GROUND + 40, k)
    if s['key'].endswith('y'):
        w_, l_ = (pos['A'], pos['N']) if d[3] == 'A' else (pos['N'], pos['A'])
        fireball(cr, t, tw_, w_[0], w_[1], l_[0], l_[1], A_C if d[3] == 'A' else N_C)
    if s['kind'] == 'card':
        kk = ease_out(prog(t, s['t0'], s['t0'] + 0.25)); head = 'FINAL DUEL' if i == 8 else f'DUEL {i}'
        cr.save(); cr.translate(W / 2, 700); cr.scale(lerp(2.2, 1, kk), lerp(2.2, 1, kk)); ptext(cr, head, 0, 0, 120, GOLD, clamp(kk * 3), sw=14); cr.restore()
        tt = s['l0'] + 0.5
        if t >= tt: kp = pop_k(t, tt, 0.25); cr.save(); cr.translate(W / 2, 830); cr.scale(kp, kp); ptext(cr, d[2], 0, 0, fit(cr, d[2], 88, W - 120), WHITE, 1, sw=12); cr.restore()
def hook_frame(cr, t, s):
    h1, h2, h3 = seg('h1'), seg('h2'), seg('h3'); tw1 = win_time(1)
    gx = 300 if s['kind'] != 'hook1' else 420; gr_r = 230 if s['kind'] != 'hook2' else 190
    gmood = 'shock' if t >= tw1 else 'angry'
    ks = ease_out(prog(t, h2['t0'], h2['t0'] + 0.45)) if t >= h2['t0'] else 0
    g_pos = fighter(cr, t, 'gr', gx if s['kind'] != 'hook2' else lerp(420, 280, ks), GROUND - gr_r, gr_r, gmood, 0.6, s, tw1 if s['kind'] != 'hook1' else None)
    name_chip(cr, 'gr', g_pos[0], GROUND + 40)
    p_pos = None
    if t >= h2['t0']:
        px_ = lerp(W + 260, W - 270, ks); pr = 200 if s['kind'] == 'hook2' else 170
        p_pos = fighter(cr, t, 'ph', px_, GROUND - pr, pr, 'happy' if t >= tw1 else 'angry', -0.6, s)
        name_chip(cr, 'ph', px_, GROUND + 40)
    # the crown: on Greece, then it jumps to the Philippines on the twist
    gx0, gy0 = g_pos[0], g_pos[1] - gr_r - 40
    if t < tw1 or p_pos is None: cx, cy, rot = gx0, gy0 + 6 * math.sin(t * 4), -0.15
    else:
        k = ease_io(clamp((t - tw1) / 0.6)); tx, ty = p_pos[0], p_pos[1] - (200 if s['kind'] == 'hook2' else 170) - 40
        cx, cy, rot = lerp(gx0, tx, k), lerp(gy0, ty, k) - math.sin(math.pi * k) * 260, -0.15 + k * 6.28
    emoji(cr, '👑', cx, cy, 150, 1, rot=rot)
    if s['key'] == 'h1':
        t6 = at(s, 'Six') - 0.1; tk = at(s, 'king') - 0.1
        if t >= t6: chip(cr, '6,000 ISLANDS', W / 2, 330, 60, N_C, WHITE, pop_k(t, t6, 0.3), 1)
        if t >= tk: slam(cr, 'ISLAND KING!', W / 2, 520, 120, GOLD, t, tk, maxw=W - 80)
    if s['key'] == 'h2':
        ts_ = at(s, 'Seven') - 0.1
        chip(cr, '6,000 ISLANDS', W / 2, 330, 60, N_C, WHITE, 1, 1)
        if t >= ts_: slam(cr, '7,641 ISLANDS', W / 2, 470, 120, A_C, t, ts_, maxw=W - 80)
        if t >= tw1:
            kk = prog(t, tw1, tw1 + 0.22); s_ = lerp(2.6, 1, ease_out(kk)); cr.save(); cr.translate(W / 2, 640); cr.rotate(-0.08); cr.scale(s_, s_)
            rrect(cr, -200, -62, 400, 104, 20); cr.set_source_rgb(0.85, 0.1, 0.1); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke(); ptext(cr, 'TWIST!', 0, 22, 76, WHITE, 1, sw=0, shadow=False); cr.restore()
    if s['key'] == 'h3':
        slam(cr, '7,641 > 6,000', W / 2, 400, 110, WHITE, t, s['t0'])
        emoji(cr, '😱', g_pos[0] + 200, g_pos[1] - 240, 130 * pop_k(t, s['t0'] + 0.1), 1)
    if t >= tw1 and p_pos is not None: fireball(cr, t, tw1, p_pos[0], p_pos[1], g_pos[0], g_pos[1], A_C)
def team_rows(cr, t, s, pop_on_names=True):
    for team, y, side in ((NAM, 640, 'N'), (ASIA, 1330, 'A')):
        for j, code in enumerate(team):
            x = 150 + j * 260; tn = at(s, C[code][1]) - 0.08 if pop_on_names else s['t0']
            if t < tn: continue
            kk = pop_k(t, tn, 0.3); fighter(cr, t, code, x, y + 8 * math.sin(t * 6 + j), 105 * kk, 'angry', 0.5 if side == 'N' else -0.5)
            name_chip(cr, code, x, y + 150, kk)
def title_frame(cr, t, s):
    if s['key'] == 's1':
        ta = at(s, 'Asia') - 0.1
        if t >= ta: chip(cr, 'DUEL 1: TEAM ASIA', W / 2, 360, 54, A_C, WHITE, pop_k(t, ta, 0.3), 1)
        tt = at(s, 'Team', 0) - 0.1
        if t >= tt: slam(cr, 'TEAM ASIA', W / 2, 800, 140, A_C, t, tt, maxw=W - 80)
        tv = at(s, 'versus') - 0.1
        if t >= tv: slam(cr, 'vs', W / 2, 920, 90, GOLD, t, tv)
        te = at(s, 'Europe') - 0.1
        if t >= te: slam(cr, 'TEAM EUROPE', W / 2, 1060, 130, N_C, t, te, maxw=W - 80)
    else:
        team_rows(cr, t, s)
        tv = at(s, 'Versus') - 0.1
        if t >= tv: slam(cr, 'VS', W / 2, 1010, 120, WHITE, t, tv)
        te = at(s, 'Eight') - 0.1
        if t >= te: slam(cr, '8 DUELS!', W / 2, 400, 120, GOLD, t, te)
def tease_frame(cr, t, s):
    cr.set_source_rgba(0, 0, 0, 0.3); cr.paint()
    ptext(cr, '2 — 2', W / 2, 520, 170, WHITE, pop_k(t, s['l0']), sw=16)
    tm = at(s, 'Four') - 0.1
    if t >= tm: slam(cr, 'HALF TIME', W / 2, 680, 110, GOLD, t, tm)
    td = at(s, 'duels') - 0.1
    if t >= td:
        kk = pop_k(t, td, 0.3); cr.save(); cr.translate(W / 2, 810); cr.scale(kk, kk); cr.rotate(-0.03)
        rrect(cr, -330, -66, 660, 104, 26); cr.set_source_rgb(0.75, 0.1, 0.1); cr.fill(); ptext(cr, '4 MORE DUELS', 0, 18, 66, WHITE, 1, sw=0, shadow=False); cr.restore()
    ta = at(s, 'after') - 0.1
    if t >= ta: ptext(cr, 'AFTER THIS QUICK BREAK', W / 2, 960, fit(cr, 'AFTER THIS QUICK BREAK', 58, W - 160), WHITE, pop_k(t, ta), sw=9); emoji(cr, '⏩', W / 2, 1050, 90 * pop_k(t, ta), 1)
    for side, team in (('N', NAM), ('A', ASIA)):
        for j, code in enumerate(team):
            x = (110 if side == 'N' else W - 110) + (j % 2) * (150 if side == 'N' else -150); y = H - 600 + (j // 2) * 170
            fighter(cr, t, code, x, y, 72, 'angry', 0.5 if side == 'N' else -0.5)
def end_frame(cr, t, s):
    if s['kind'] in ('end1', 'end2'):
        code = s['who']; md = 'shock' if s['kind'] == 'end1' else 'happy'
        fighter(cr, t, code, W / 2, GROUND - 230, 230, md, 0, s); name_chip(cr, code, W / 2, GROUND + 40)
        if s['kind'] == 'end1':
            tt = at(s, 'Four')
            if t >= tt: ptext(cr, f'{TIE} — {TIE}', W / 2, 620, 170, WHITE, pop_k(t, tt), sw=16)
        else:
            tc = at(s, 'comments') - 0.1
            if t >= tc: emoji(cr, '💬', W / 2 + 270, GROUND - 520, 150 * pop_k(t, tc), 1)
        return
    cr.set_source_rgba(0, 0, 0, 0.4); cr.paint()
    slam(cr, "IT'S A TIE!", W / 2, 470, 140, GOLD, t, s['t0'])
    ptext(cr, f'TEAM ASIA  {TIE} — {TIE}  TEAM EUROPE', W / 2, 590, fit(cr, f'TEAM ASIA  {TIE} — {TIE}  TEAM EUROPE', 54, W - 80), WHITE, 1, sw=9)
    tl = at(s, 'liked') - 0.15
    if t >= tl: kk = pop_k(t, tl); cr.save(); cr.translate(W / 2, 700); cr.scale(kk, kk); ptext(cr, 'MOST-LIKED COMMENT WINS!', 0, 0, 60, WHITE, 1, sw=9); cr.restore()
    tc = at(s, 'Comment') - 0.1
    if t >= tc:
        for j, (team, nm, col) in enumerate(((NAM, 'TEAM EUROPE', N_C), (ASIA, 'TEAM ASIA', A_C))):
            k = pop_k(t, tc + j * 0.25, 0.3); x = W * (0.27 + 0.46 * j); y = 1000
            cr.save(); cr.translate(x, y); cr.scale(k, k); rrect(cr, -240, -150, 480, 300, 34); cr.set_source_rgba(*col, 0.4); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(7); cr.stroke()
            for q, c in enumerate(team): fighter(cr, t, c, -165 + q * 110, -40 - abs(math.sin(t * 5 + q + j)) * 10, 50, 'angry', 0)
            ptext(cr, nm, 0, 100, fit(cr, nm, 44, 440), WHITE, 1, sw=7); cr.restore()
    ts_ = at(s, 'subscribe') - 0.1
    if t >= ts_: S.subscribe(cr, t, ts_, W / 2 - 60, 1380, 1.0)

# ---------- frame ----------
TMP = {}
def frame_core(cr, t):
    s = cur(t)
    if s['kind'] == 'adclip': E.draw_adclip(cr, t, s); return
    draw_scene(cr, t, s); k = s['kind']
    if k.startswith('hook'): hook_frame(cr, t, s)
    elif k in ('title', 'roll'): title_frame(cr, t, s)
    elif k == 'tease': tease_frame(cr, t, s)
    elif k in ('end1', 'end2', 'cta'): end_frame(cr, t, s)
    else: duel_frame(cr, t, s)
    if not k.startswith('hook') and k not in ('cta', 'title'): hud(cr, t)
    if k != 'cta': E.captions(cr, t, s, H - 190)
    fo = prog(t, SEGS[-1]['t1'] - 0.6, SEGS[-1]['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()
def frame(cr, t):
    idx = next((n for n, x in enumerate(SEGS) if x['t0'] <= t < x['t1']), len(SEGS) - 1); s = SEGS[idx]; dt = t - s['t0']
    if idx > 0 and dt < 0.14 and SEGS[idx - 1]['scene'] != s['scene']:          # whip-pan between scenes
        if 'surf' not in TMP: TMP['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        sf = TMP['surf']; c2 = cairo.Context(sf); c2.set_operator(cairo.OPERATOR_CLEAR); c2.paint(); c2.set_operator(cairo.OPERATOR_OVER); frame_core(c2, t); sf.flush()
        k = 1 - dt / 0.14; sgn = -1 if idx % 2 else 1; cr.set_source_rgb(0, 0, 0); cr.paint()
        for q in range(6): cr.set_source_surface(sf, sgn * k * (W * 0.24 - q * W * 0.04), 0); cr.paint_with_alpha(0.22 if q < 5 else 1.0 - 0.6 * k)
        return
    frame_core(cr, t)
def render_chunk(args):
    i0, i1, path = args
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): cr.identity_matrix(); cr.reset_clip(); frame(cr, i / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait(); return path
def setup():
    global SEGS
    for c in C: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(DATA, 'flags', c + '.png'))
    SEGS, audio, dur = build(); E.SEGS = SEGS
    return audio, dur
def main():
    audio, dur = setup()
    for s in SEGS: print(f"{s['key']:6} {s['t0']:7.2f}-{s['t1']:7.2f} {s['scene']}")
    print('dur', round(dur, 2))
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); cr.reset_clip(); frame(cr, float(ts)); surf.write_to_png(f'{OUT}/pv_{ts}.png')
        return
    n = int(dur * SR); v = np.zeros(n)
    for t0, sig in audio: i = int(t0 * SR); v[i:i + len(sig)] += sig[:n - i]
    ev = [('boom', 0.0)]
    for j, s in enumerate(SEGS):
        if j and SEGS[j - 1]['scene'] != s['scene']: ev.append(('whoosh', max(0, s['t0'] - 0.25)))
    for tw_, *_ in results(dur + 1): ev += [('whoosh', tw_ - 0.8), ('boom', tw_), ('boom', tw_ + 0.14), ('ding', tw_ + 0.4)]
    S.W, S.H, S.SR = W, H, SR
    S.write_wav(f'{OUT}/mix.wav', S.sfx_track(dur, ev, v, 0.0))
    nfr = int(dur * FPS); workers = os.cpu_count() or 4; b = np.linspace(0, nfr, workers * 3 + 1).astype(int)
    parts = [(int(x), int(y), f'{OUT}/part{k:02d}.mp4') for k, (x, y) in enumerate(zip(b[:-1], b[1:]))]
    with Pool(workers) as p: done = p.map(render_chunk, parts)
    open(f'{OUT}/parts.txt', 'w').write(''.join(f"file '{os.path.abspath(d)}'\n" for d in done))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/asia-vs-europe-scene-battle.mp4'], check=True)
    for d in done: os.remove(d)
    print('done')
if __name__ == '__main__':
    main()
