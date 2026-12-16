# 9:16, ~30 s "GeoBall News" breaking-news trailer for Canada vs Asia Ep 1.
# Australia anchors the news desk; episode moments play as "viewer footage"; Canada is interviewed live and keeps
# apologising; a sorry-meter ticker runs along the bottom; the final score is withheld and the viewer is sent to the
# full episode (set it as the Short's Related video).
# Usage: python3 canews.py <data_dir> <episode_9x16.mp4> <out_dir> [--preview t1,t2,...]
import os, sys, math, subprocess, cairo, numpy as np
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, hexc, SR
W, H, FPS = 1080, 1920, 30
RED = hexc('#E3122B')[:3]; NAVY = (0.03, 0.06, 0.16); CA_RED = hexc('#FF3B4E')[:3]
SY0, SY1 = 270, 1270                                   # the studio "screen" area
AU_V = ('en-AU-WilliamNeural', '+10%'); CA_V = ('en-CA-LiamNeural', '+8%')
# (kind, key, payload, headline)
SEG = [('anchor', 'a1', "Breaking news! Canada has invaded Asia… and it can't stop saying sorry.", 'CANADA INVADES ASIA… SAYS SORRY'),
       ('clip', 'c1', (44.25, 49.45), 'CANADA vs INDIA: CRICKET?!'),
       ('clip', 'c2', (224.98, 229.75), 'BIEBER vs BTS: WHO WINS?'),
       ('clip', 'c3', (123.06, 127.70), 'CANADIAN INVENTED BASKETBALL?!'),
       ('anchor', 'a2', "Let's go live to Canada. Any comment, mate?", 'LIVE: CANADA RESPONDS'),
       ('canada', 'k1', "Sorry! Sorry… sorry for saying sorry!", 'LIVE: CANADA RESPONDS'),
       ('anchor', 'a3', "The final score? Too shocking for TV. Full episode, link below!", 'FINAL SCORE: ???')]
TICK = 'SORRY METER: {n}  •  CANADA vs INDIA · PHILIPPINES · JAPAN · SOUTH KOREA · VIETNAM · PAKISTAN · INDONESIA · THAILAND · MONGOLIA · SINGAPORE  •  FULL EPISODE ON GEOBALL WARS  •  '

def build(data, src, out):
    os.makedirs(out, exist_ok=True); segs = []; t = 0.0; voice = []
    for kind, key, pay, head in SEG:
        if kind == 'clip':
            a, b = pay; d = f'{out}/{key}'; os.makedirs(d, exist_ok=True)
            if not os.path.exists(f'{d}/0001.png'):
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src, '-filter_complex',
                                f'[0:v]split[x][y];[x]crop=1080:{SY1 - SY0}:0:{(1920 - (SY1 - SY0)) // 2},boxblur=24:2,eq=brightness=-0.12[bg];[y]crop=1080:1560:0:270,scale=-2:{SY1 - SY0}[fg];[bg][fg]overlay=(W-w)/2:0',
                                '-r', str(FPS), f'{d}/%04d.png'], check=True)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src, '-ac', '1', '-ar', str(SR), f'{d}/a.wav'], check=True)
            import wave
            with wave.open(f'{d}/a.wav') as wv: sig = np.frombuffer(wv.readframes(wv.getnframes()), '<i2').astype(float) / 32768
            fade = np.ones(len(sig)); n = int(0.06 * SR); fade[:n] = np.linspace(0, 1, n); fade[-n:] = np.linspace(1, 0, n); sig = sig * fade
            dur = len(sig) / SR
        else:
            p = f'{out}/{key}.mp3'; v, r = AU_V if kind == 'anchor' else CA_V
            if not os.path.exists(p): S.tts(pay, p, voice=v, rate=r)
            sig = S.load_wav(p); dur = len(sig) / SR + (0.15 if key != 'a3' else 1.2)
        sig = sig / max(1e-6, np.abs(sig).max()) * (0.8 if kind == 'clip' else 0.9)
        segs.append(dict(kind=kind, key=key, pay=pay, head=head, t0=t, t1=t + dur, n=len([f for f in os.listdir(f'{out}/{key}') if f.endswith('.png')]) if kind == 'clip' else 0))
        voice.append((t, sig)); t += dur
    return segs, voice, t

def sorry_count(t, segs):
    # climbs during the footage, races up during the live interview, then hides the final number
    a, b = segs[1]['t0'], segs[3]['t1']; c, d = segs[5]['t0'], segs[5]['t1']
    if t < a: return '0'
    if t < b: return str(int(lerp(3, 31, prog(t, a, b))))
    if t < c: return '31'
    if t < d: return str(int(lerp(31, 69, prog(t, c, d))))
    return '???'

def studio_bg(cr, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.02, 0.05, 0.16); g.add_color_stop_rgb(0.55, 0.05, 0.12, 0.32); g.add_color_stop_rgb(1, 0.01, 0.02, 0.08); cr.set_source(g); cr.paint()
    for j in range(9):                                   # studio light columns
        x = 60 + j * 120 + 20 * math.sin(t * 0.7 + j); g = cairo.LinearGradient(x - 40, 0, x + 40, 0)
        g.add_color_stop_rgba(0, 0.3, 0.6, 1, 0); g.add_color_stop_rgba(0.5, 0.3, 0.6, 1, 0.08); g.add_color_stop_rgba(1, 0.3, 0.6, 1, 0)
        cr.rectangle(x - 40, SY0, 80, SY1 - SY0); cr.set_source(g); cr.fill()

def desk(cr, y):
    g = cairo.LinearGradient(0, y, 0, y + 260); g.add_color_stop_rgb(0, 0.85, 0.88, 0.95); g.add_color_stop_rgb(1, 0.45, 0.5, 0.62)
    cr.new_path(); cr.move_to(60, y); cr.line_to(1020, y); cr.line_to(980, y + 260); cr.line_to(100, y + 260); cr.close_path(); cr.set_source(g); cr.fill()
    rrect(cr, 360, y + 18, 360, 90, 18); cr.set_source_rgb(*RED); cr.fill(); ptext(cr, 'GBW NEWS', 540, y + 82, 54, WHITE, 1, sw=0, shadow=False)

def wall_monitor(cr, t, x, y, w_, h_, kind):
    rrect(cr, x, y, w_, h_, 18); cr.set_source_rgb(0.02, 0.02, 0.05); cr.fill()
    cr.save(); rrect(cr, x + 10, y + 10, w_ - 20, h_ - 20, 12); cr.clip()
    g = cairo.LinearGradient(x, y, x, y + h_); g.add_color_stop_rgb(0, 0.6, 0.05, 0.1); g.add_color_stop_rgb(1, 0.25, 0.02, 0.06); cr.set_source(g); cr.paint()
    if kind == 'map':
        ball(cr, 'ca', x + w_ * 0.3, y + h_ * 0.55, h_ * 0.3, 'happy', 0, 0.5); emoji(cr, '➡️', x + w_ * 0.52, y + h_ * 0.55, h_ * 0.25, 1)
        for j, c in enumerate(('in', 'jp', 'ph')): ball(cr, c, x + w_ * (0.68 + 0.12 * j), y + h_ * (0.4 + 0.2 * (j % 2)), h_ * 0.13, 'angry', 0, -0.5)
    else:
        ptext(cr, '?  —  ?', x + w_ / 2, y + h_ * 0.62, h_ * 0.38, GOLD, 1, sw=8)
    cr.restore()

def anchor_shot(cr, t, s, close=False):
    studio_bg(cr, t); z = 1.0 + 0.06 * prog(t, s['t0'], s['t1'])
    cr.save(); cr.translate(540, 1000); cr.scale(z, z); cr.translate(-540, -1000)
    wall_monitor(cr, t, 120, 330, 840, 420, 'score' if s['key'] == 'a3' else 'map')
    talk = abs(math.sin(t * 9)) * 6 if t < s['t1'] - 0.3 else 0
    ball(cr, 'au', 540, 980 - talk, 200, 'happy', 0.03 * talk / 6, 0.2); desk(cr, 1040)
    cr.restore()

def live_split(cr, t, s):
    studio_bg(cr, t)
    for j, (code, lab, mood) in enumerate((('au', 'STUDIO', 'happy'), ('ca', 'LIVE · OTTAWA', 'shock'))):
        x = 30 + j * 520; rrect(cr, x, SY0 + 40, 500, 760, 26); cr.set_source_rgb(0.02, 0.03, 0.08); cr.fill()
        cr.save(); rrect(cr, x + 8, SY0 + 48, 484, 744, 20); cr.clip()
        g = cairo.LinearGradient(0, SY0, 0, SY0 + 800)
        if j == 0: g.add_color_stop_rgb(0, 0.1, 0.2, 0.5); g.add_color_stop_rgb(1, 0.02, 0.05, 0.18)
        else: g.add_color_stop_rgb(0, 0.55, 0.8, 1); g.add_color_stop_rgb(0.7, 0.9, 0.95, 1); g.add_color_stop_rgb(1, 0.95, 0.97, 1)
        cr.set_source(g); cr.paint()
        if j == 1:                                       # Parliament-ish skyline + snow
            cr.set_source_rgba(0.55, 0.6, 0.7, 0.8); cr.rectangle(x + 60, SY0 + 520, 380, 220); cr.fill(); cr.rectangle(x + 225, SY0 + 380, 50, 160); cr.fill()
            for q in range(40):
                sx = x + (q * 97 + t * 40 * (1 + q % 3)) % 500; sy = SY0 + 48 + (q * 53 + t * 120) % 744
                cr.new_path(); cr.arc(sx, sy, 4 + q % 3, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.9); cr.fill()
        speaking = (j == 0) == (s['kind'] == 'anchor')
        hop = abs(math.sin(t * (12 if j == 1 else 9))) * (14 if j == 1 else 6) if speaking else 0
        sh = (math.sin(t * 40) * 6) if (j == 1 and speaking) else 0
        ball(cr, code, x + 250 + sh, SY0 + 520 - hop, 170, mood if speaking or j == 0 else 'happy', 0, -0.3 if j == 1 else 0.3)
        cr.restore()
        rrect(cr, x + 20, SY0 + 60, 260 if j else 170, 54, 14); cr.set_source_rgb(*(RED if j else (0.15, 0.2, 0.35))); cr.fill()
        ptext(cr, lab, x + (150 if j else 105), SY0 + 98, 30, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    if s['kind'] == 'canada':
        for q in range(6):                               # flying SORRY bubbles
            tq = s['t0'] + 0.25 + q * 0.45
            if t >= tq: k = pop_k(t, tq, 0.25); ptext(cr, 'SORRY!', 560 + 420 * ((q * 37) % 10) / 10, SY0 + 190 + q * 80, 54 * k, GOLD, 1, sw=8)

def footage(cr, t, s, out):
    i = min(s['n'], int((t - s['t0']) * FPS) + 1)
    img = cairo.ImageSurface.create_from_png(f"{out}/{s['key']}/{i:04d}.png")
    cr.save(); cr.rectangle(0, SY0, W, SY1 - SY0); cr.clip(); cr.set_source_surface(img, 0, SY0); cr.paint(); cr.restore()
    rrect(cr, 30, SY0 + 30, 330, 58, 14); cr.set_source_rgba(0, 0, 0, 0.7); cr.fill(); ptext(cr, 'VIEWER FOOTAGE', 195, SY0 + 70, 28, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    # REC dot
    if int(t * 2) % 2 == 0: cr.new_path(); cr.arc(1010, SY0 + 60, 16, 0, 6.3); cr.set_source_rgb(*RED); cr.fill()

def end_card(cr, t, s):
    t2 = s['t0'] + 2.0
    if t < t2: return
    k = pop_k(t, t2, 0.3); a = clamp((t - t2) * 5)
    cr.set_source_rgba(0, 0, 0, 0.55 * a); cr.rectangle(0, SY0, W, SY1 - SY0); cr.fill()
    slam(cr, 'DID CANADA', 540, 520, 96, WHITE, t, t2); slam(cr, 'BEAT ASIA?', 540, 650, 130, GOLD, t, t2 + 0.25)
    cr.save(); cr.translate(540, 900); cr.scale(k, k); rrect(cr, -420, -75, 840, 140, 70); cr.set_source_rgb(*RED); cr.fill()
    ptext(cr, 'WATCH FULL EPISODE', 0, 24, 62, WHITE, 1, sw=0, shadow=False); cr.restore()
    for j in range(3): emoji(cr, '👇', 300 + j * 240, 1050 + 20 * abs(math.sin(t * 6 + j)), 110, a)

def chrome(cr, t, s, segs):
    # top header
    rrect(cr, 30, 140, 1020, 110, 22); cr.set_source_rgb(*NAVY); cr.fill()
    rrect(cr, 30, 140, 300, 110, 22); cr.set_source_rgb(*RED); cr.fill()
    ptext(cr, 'GEOBALL', 180, 188, 44, WHITE, 1, sw=0, shadow=False); ptext(cr, 'NEWS', 180, 236, 40, GOLD, 1, sw=0, shadow=False)
    ptext(cr, 'BREAKING', 560, 214, 64, WHITE, 1, sw=0, shadow=False)
    if int(t * 2.5) % 2 == 0: cr.new_path(); cr.arc(860, 195, 14, 0, 6.3); cr.set_source_rgb(*RED); cr.fill()
    ptext(cr, 'LIVE', 940, 210, 42, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    # lower third
    k = ease_out(prog(t, s['t0'], s['t0'] + 0.3)) if s['head'] != (segs[segs.index(s) - 1]['head'] if segs.index(s) else None) else 1
    y = 1290
    rrect(cr, 30, y, 300, 70, 12); cr.set_source_rgb(*RED); cr.fill(); ptext(cr, 'BREAKING NEWS', 180, y + 48, 34, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    cr.save(); cr.rectangle(30, y + 76, 1020 * k, 100); cr.clip(); rrect(cr, 30, y + 76, 1020, 100, 12); cr.set_source_rgb(0.97, 0.97, 1); cr.fill()
    ptext(cr, s['head'], 540, y + 146, fit(cr, s['head'], 60, 960), INK, 1, sw=0, shadow=False); cr.restore()
    # ticker
    ty = 1490; cr.rectangle(0, ty, W, 70); cr.set_source_rgb(*NAVY); cr.fill()
    rrect(cr, 0, ty, 170, 70, 0); cr.set_source_rgb(*GOLD[:3]); cr.fill(); ptext(cr, 'SORRY', 85, ty + 48, 38, INK, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    txt = TICK.format(n=sorry_count(t, segs)) * 2
    cr.save(); cr.rectangle(170, ty, W - 170, 70); cr.clip(); cr.select_font_face('Poppins ExtraBold'); cr.set_font_size(36)
    span = cr.text_extents(TICK.format(n='00')).x_advance; x = 190 - (t * 190) % span
    ptext(cr, txt, x, ty + 48, 36, WHITE, 1, fam='Poppins ExtraBold', anchor='l', sw=0, shadow=False); cr.restore()
    # big sorry counter during the interview
    if s['kind'] in ('canada',):
        n = sorry_count(t, segs); cr.save(); cr.translate(790, SY0 + 700); cr.scale(pop_k(t, s['t0'], 0.3), pop_k(t, s['t0'], 0.3))
        rrect(cr, -190, -70, 380, 120, 30); cr.set_source_rgb(*GOLD[:3]); cr.fill(); emoji(cr, '🍁', -110, -8, 70, 1); ptext(cr, n, 50, 18, 72, INK, 1, sw=0, shadow=False); cr.restore()

def captions(cr, t, s):
    if s['kind'] == 'clip': return
    words = s['pay'].split(); spk = s['t1'] - s['t0'] - (1.2 if s['key'] == 'a3' else 0.15)
    n = int(len(words) * clamp((t - s['t0']) / max(0.1, spk * 0.95)) + 0.999)
    if n == 0: return
    lines, cur = [], ''; cr.select_font_face('Poppins Black'); cr.set_font_size(54)
    for wd in words[:n]:
        tst = (cur + ' ' + wd).strip()
        if cr.text_extents(tst).x_advance > 940 and cur: lines.append(cur); cur = wd
        else: cur = tst
    lines.append(cur); lines = lines[-2:]
    for j, ln in enumerate(lines): ptext(cr, ln, 540, 1250 - (len(lines) - 1 - j) * 64, 54, GOLD if j == len(lines) - 1 else WHITE, 1, sw=9)

def frame(cr, t, segs, out):
    s = next((x for x in segs if x['t0'] <= t < x['t1']), segs[-1])
    if s['kind'] == 'clip': studio_bg(cr, t); footage(cr, t, s, out)
    elif s['key'] in ('a2', 'k1'): live_split(cr, t, s)
    else: anchor_shot(cr, t, s)
    if s['key'] == 'a3': end_card(cr, t, s)
    chrome(cr, t, s, segs); captions(cr, t, s)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.12)              # flash on every cut
    if f > 0 and s is not segs[0]: cr.set_source_rgba(1, 1, 1, 0.5 * f); cr.paint()

def main():
    data, src, out = sys.argv[1:4]
    S.SR = SR                     # load voices at the same rate the mix uses
    for c in ('au', 'ca', 'in', 'jp', 'ph'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
    segs, voice, dur = build(data, src, out)
    for s in segs: print(f"{s['key']} {s['t0']:6.2f}-{s['t1']:6.2f}")
    print('dur', round(dur, 2))
    S.W, S.H, S.SR = W, H, SR   # one sample rate for voices and mix (was 44.1k vs 48k)
    draw = lambda cr, t: frame(cr, t, segs, out)
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); draw(cr, float(ts)); surf.write_to_png(f'{out}/pv_{ts}.png')
        return
    n = int(dur * SR); vtrack = np.zeros(n)
    for t0, sig in voice: i = int(t0 * SR); vtrack[i:i + len(sig)] += sig[:n - i]
    ev = [('boom', 0.0), ('ding', 0.05)] + [('whoosh', max(0, s['t0'] - 0.2)) for s in segs[1:]] + [('boom', segs[-1]['t0'] + 2.0), ('pop', segs[-1]['t0'] + 2.3)]
    S.write_wav(f'{out}/news.wav', S.sfx_track(dur, ev, vtrack, 0.0))
    S.render(f'{out}/canada-vs-asia-news-trailer.mp4', dur, draw, f'{out}/news.wav'); print('done')
if __name__ == '__main__':
    main()
