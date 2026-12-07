# GeoBall Wars LIVE: Philippines vs Indonesia voting battle (16:9). Each round: question ("…Vote now!") -> 20 s poll countdown
# -> reveal. The final round (food) is decided by the live poll, so the host reads the result. Word-synced like the latest videos.
# Usage: python3 livebattle.py <data_dir> <logo.png> <out_dir> [--preview t1,t2,...]
import os, sys, math, cairo, subprocess, numpy as np
from multiprocessing import Pool
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, chip, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, hexc, SR
from cashow import tts, load, tighten
W, H, FPS = 1920, 1080, 30
NARR = ('en-US-GuyNeural', '+8%')
PH_C, ID_C = hexc('#3D7BFF')[:3], hexc('#E8333F')[:3]; NAVY = (0.03, 0.05, 0.14)
VOTE = 20.0
# (key, title, question, reveal, winner 'P'/'I'/None, winner word, bars: [(side, value, label, cue word, cue n)] or None, extra pops)
ROUNDS = [
 ('r1', 'ISLANDS', "Round one! Who has more islands: the Philippines, or Indonesia? Vote now!",
  "Indonesia! Over seventeen thousand islands. The Philippines has seven thousand six hundred and forty one.", 'I', 'Indonesia',
  [('I', 17000, '17,000+', 'seventeen', 0), ('P', 7641, '7,641', 'seven', 0)], []),
 ('r2', 'CHRISTMAS', "Round two! Who has the longest Christmas season? Vote now!",
  "The Philippines! Christmas starts in September, for four whole months!", 'P', 'Philippines', None,
  [('September', 'months'), ('four', 'FOUR MONTHS!')]),
 ('r3', 'VOLCANOES', "Round three! Who has more active volcanoes? Vote now!",
  "Indonesia! About one hundred and twenty seven. The Philippines has twenty four.", 'I', 'Indonesia',
  [('I', 127, '~127', 'one', 0), ('P', 24, '24', 'twenty', 1)], []),
 ('r4', 'ENGLISH', "Round four! Where is English an official language? Vote now!",
  "The Philippines! English is one of its official languages.", 'P', 'Philippines', None,
  [('official', 'OFFICIAL LANGUAGE: ENGLISH')]),
 ('r5', 'PEOPLE', "Round five! Who has more people? Vote now!",
  "Indonesia! About two hundred and eighty million. The Philippines has about one hundred and thirteen million.", 'I', 'Indonesia',
  [('I', 280, '~280M', 'two', 0), ('P', 113, '~113M', 'one', 0)], []),
 ('r6', 'FOOD', "Final round! This one is all yours, chat. Best food: adobo, or rendang? Vote now!",
  "Host, read the poll! If adobo wins, it's a tie! If rendang wins, Indonesia takes it!", None, None, None, [])]
INTRO = "Welcome to GeoBall Wars LIVE! Tonight: the Philippines versus Indonesia. Six rounds. You vote in the poll, then we reveal the answer!"
OUTRO = "Thanks for voting! Subscribe, and drop your next live battle in the chat!"
LOGO = None

def build(out):
    segs, audio, t = [], [], 0.0
    def say(key, kind, txt, tail, **kw):
        nonlocal t
        p = f'{out}/{key}.mp3'; words = tts(txt, *NARR, p); sig = load(p); sig, words = tighten(sig, words); sig = sig / max(1e-6, np.abs(sig).max()) * 0.9
        segs.append(dict(key=key, kind=kind, text=txt, t0=t, l0=t, l1=t + len(sig) / SR, words=[(t + a, t + b, x) for a, b, x in words], **kw))
        audio.append((t, sig)); t += len(sig) / SR + tail; segs[-1]['t1'] = t
    say('intro', 'intro', INTRO, 0.6)
    for i, rd in enumerate(ROUNDS):
        say(rd[0] + 'q', 'q', rd[2], 0.2, ri=i)
        segs.append(dict(key=rd[0] + 'v', kind='vote', t0=t, t1=t + VOTE, words=[], ri=i)); t += VOTE
        say(rd[0] + 'r', 'r', rd[3], 1.6, ri=i)
    say('outro', 'outro', OUTRO, 3.0)
    return segs, audio, t
def at(s, word, n=0):
    w = word.lower(); ex = [a for a, b, x in s['words'] if x.lower().strip('?!.,…') == w]
    pre = [a for a, b, x in s['words'] if x.lower().strip('?!.,…').startswith(w)]
    hits = ex if len(ex) > n else pre
    return hits[n] if len(hits) > n else s['l0']
SEGS = None
def score_at(t):
    p = i_ = 0
    for s in SEGS:
        if s['kind'] == 'r':
            rd = ROUNDS[s['ri']]
            if rd[4] and t >= at(s, rd[5]): p += rd[4] == 'P'; i_ += rd[4] == 'I'
    return p, i_

# ---------- drawing ----------
def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
def stage(cr, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.03, 0.04, 0.14); g.add_color_stop_rgb(1, 0.08, 0.05, 0.2); cr.set_source(g); cr.paint()
    for j in range(36):
        a = j / 36 * 2 * math.pi + t * 0.1; cr.new_path(); cr.move_to(W / 2, H / 2); cr.line_to(W / 2 + 2600 * math.cos(a), H / 2 + 2600 * math.sin(a)); cr.line_to(W / 2 + 2600 * math.cos(a + 0.07), H / 2 + 2600 * math.sin(a + 0.07)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.045); cr.fill()
    glow(cr, 0, H * 0.6, 1050, PH_C, 0.5); glow(cr, W, H * 0.6, 1050, ID_C, 0.5)
    for q in range(60): cr.new_path(); cr.arc((q * 331) % W, (q * 197) % H, 1.5 + q % 3, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.25 + 0.3 * math.sin(t * 2 + q)); cr.fill()
def vignette(cr, a=0.5):
    g = cairo.RadialGradient(W / 2, H / 2, 380, W / 2, H / 2, 1150); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()
def logo(cr, x, y, size):
    r = LOGO.get_width() / 2; s = size / LOGO.get_width()
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.arc(0, 0, r * 0.985, 0, 2 * math.pi); cr.clip(); cr.translate(-r, -r); cr.set_source_surface(LOGO, 0, 0); cr.paint(); cr.restore()
def scoreboard(cr, t):
    p, i_ = score_at(t); rrect(cr, 660, 24, 600, 110, 30); cr.set_source_rgba(*NAVY, 0.9); cr.fill()
    for x, col, nm, sc in ((790, PH_C, 'PHILIPPINES', p), (1130, ID_C, 'INDONESIA', i_)):
        ptext(cr, nm, x, 64, 30, col, 1, fam='Poppins ExtraBold', sw=0, shadow=False); ptext(cr, str(sc), x, 120, 56, WHITE, 1, sw=0, shadow=False)
    ptext(cr, '—', 960, 112, 50, WHITE, 1, sw=0, shadow=False)
def balls(cr, t, moodP='angry', moodI='angry', y=640, r=170):
    ball(cr, 'ph', 360, y - abs(math.sin(t * 5)) * 12, r, moodP, 0, 0.6); ball(cr, 'id', W - 360, y - abs(math.sin(t * 5 + 1)) * 12, r, moodI, 0, -0.6)
def captions(cr, t, s, y=1010):
    ws = s.get('words') or []
    if not ws or t < ws[0][0] - 0.05 or t > s['l1'] + 0.35: return
    groups, cur = [], []
    for wd in ws:
        cur.append(wd)
        if len(cur) == 5 or wd[2][-1:] in '.!?,…': groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = groups[0]
    for gr in groups:
        if t >= gr[0][0] - 0.05: g = gr
    ups = [x[2].upper() for x in g]; size = 60; cr.select_font_face('Poppins Black'); cr.set_font_size(size); sp = cr.text_extents(' ').x_advance * 1.6
    ci = max([j for j, x in enumerate(g) if x[0] <= t + 0.02] or [0]); wds = [cr.text_extents(u).x_advance * 1.08 for u in ups]
    total = sum(wds) + sp * (len(ups) - 1); sc = min(1.0, 1700 / total); cr.save(); cr.translate(W / 2, y); cr.scale(sc, sc); x = -total / 2
    for j, (u, wd) in enumerate(zip(ups, wds)):
        if g[j][0] > t + 0.02: break
        cr.save(); cr.translate(x + wd / 2, 0)
        if j == ci: kk = 1 + 0.14 * math.sin(math.pi * clamp((t - g[j][0]) / 0.18)); cr.scale(kk, kk)
        ptext(cr, u, 0, 0, size, GOLD if j == ci else WHITE, 1, sw=10); cr.restore(); x += wd + sp
    cr.restore()

def sc_intro(cr, t, s):
    stage(cr, t); logo(cr, W / 2, 330, 330 * pop_k(t, s['t0'] + 0.1, 0.4))
    tp = at(s, 'Philippines') - 0.1
    if t >= tp: ball(cr, 'ph', lerp(-300, 420, ease_out(prog(t, tp, tp + 0.4))), 640, 170, 'angry', 0, 0.6)
    ti = at(s, 'Indonesia') - 0.1
    if t >= ti: ball(cr, 'id', lerp(W + 300, W - 420, ease_out(prog(t, ti, ti + 0.4))), 640, 170, 'angry', 0, -0.6)
    tr = at(s, 'Six') - 0.1
    if t >= tr: chip(cr, '6 ROUNDS', W / 2, 640, 70, GOLD, INK, pop_k(t, tr), 1)
    tv = at(s, 'vote') - 0.1
    if t >= tv: chip(cr, 'YOU VOTE IN THE POLL', W / 2, 760, 54, WHITE, INK, pop_k(t, tv), 1)
    vignette(cr)
def sc_q(cr, t, s):
    rd = ROUNDS[s['ri']]; stage(cr, t); scoreboard(cr, t)
    k = ease_out(prog(t, s['t0'], s['t0'] + 0.3)); head = 'FINAL ROUND' if s['ri'] == 5 else f'ROUND {s["ri"] + 1}'
    cr.save(); cr.translate(W / 2, 250); sc_ = lerp(2, 1, k); cr.scale(sc_, sc_); ptext(cr, head, 0, 0, 100, GOLD, clamp(k * 3), sw=14); cr.restore()
    ptext(cr, rd[1], W / 2, 380, 120, WHITE, clamp(k * 2), sw=14)
    if rd[0] == 'r6':
        for word, em, lab, x in (('adobo', '🍗', 'ADOBO', 520), ('rendang', '🍛', 'RENDANG', W - 520)):
            tw_ = at(s, word) - 0.1
            if t >= tw_: kk = pop_k(t, tw_, 0.3); emoji(cr, em, x, 640, 220 * kk, 1); chip(cr, lab, x, 820, 60, WHITE, INK, kk, 1)
        tc = at(s, 'chat') - 0.1
        if t >= tc: slam(cr, 'CHAT DECIDES!', W / 2, 560, 90, GOLD, t, tc)
    else: balls(cr, t)
    tv = at(s, 'Vote') - 0.1
    if t >= tv: slam(cr, 'VOTE NOW!', W / 2, 640 if rd[0] != 'r6' else 960 - 60, 110, GOLD, t, tv)
    vignette(cr, 0.45)
def sc_vote(cr, t, s):
    rd = ROUNDS[s['ri']]; stage(cr, t); scoreboard(cr, t); left = max(0.0, s['t1'] - t); n = int(math.ceil(left))
    ptext(cr, 'VOTE NOW IN THE POLL!', W / 2, 220, 90, GOLD, 1, sw=12); ptext(cr, rd[1], W / 2, 320, 60, WHITE, 1, sw=8)
    opts = (('🍗', 'ADOBO', PH_C), ('🍛', 'RENDANG', ID_C)) if rd[0] == 'r6' else (('ph', 'PHILIPPINES', PH_C), ('id', 'INDONESIA', ID_C))
    for j, (ic, lab, col) in enumerate(opts):
        x = 420 if j == 0 else W - 420; pulse = 1 + 0.04 * math.sin(t * 6 + j * 3)
        cr.save(); cr.translate(x, 640); cr.scale(pulse, pulse); rrect(cr, -260, -230, 520, 460, 40); cr.set_source_rgba(*col, 0.3); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(8); cr.stroke()
        if len(ic) == 2 and ic.isascii(): ball(cr, ic, 0, -40, 140, 'angry', 0, 0.6 if j == 0 else -0.6)
        else: emoji(cr, ic, 0, -40, 220, 1)
        ptext(cr, lab, 0, 180, fit(cr, lab, 64, 480), WHITE, 1, sw=9); cr.restore()
    # countdown ring
    frac = left / VOTE; urgent = left <= 3.0
    cr.new_path(); cr.arc(W / 2, 640, 150, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.95); cr.fill()
    cr.new_path(); cr.arc(W / 2, 640, 135, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); cr.set_source_rgb(*((1, 0.25, 0.3) if urgent else GOLD[:3])); cr.set_line_width(24); cr.stroke()
    bump = 1 + 0.25 * math.exp(-((t - s['t0']) % 1.0) * 6) if urgent else 1
    cr.save(); cr.translate(W / 2, 640); cr.scale(bump, bump); ptext(cr, str(n), 0, 44, 130, WHITE, 1, sw=0, shadow=False); cr.restore()
    emoji(cr, '⏳', W / 2, 860, 90, 1, rot=0.3 * math.sin(t * 3))
    vignette(cr, 0.45)
def bars(cr, t, s, spec):
    vmax = max(v for _, v, *_ in spec)
    for side, v, lab, cue, n in spec:
        k = ease_out(prog(t, at(s, cue, n) - 0.15, at(s, cue, n) + 0.75)) if t >= at(s, cue, n) - 0.15 else 0
        x = 640 if side == 'P' else W - 640; col = PH_C if side == 'P' else ID_C
        if k <= 0: continue
        hh = max(12, 340 * v / vmax * k)
        g = cairo.LinearGradient(x - 130, 0, x + 130, 0); g.add_color_stop_rgb(0, *[c * 0.75 for c in col]); g.add_color_stop_rgb(0.45, *[min(1, c * 1.25) for c in col]); g.add_color_stop_rgb(1, *[c * 0.7 for c in col])
        rrect(cr, x - 130, 880 - hh, 260, hh, 22); cr.set_source(g); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()
        ptext(cr, lab, x, 880 - hh - 30, 70, WHITE, clamp(k * 2), sw=9)
def sc_r(cr, t, s):
    rd = ROUNDS[s['ri']]; stage(cr, t); scoreboard(cr, t); ptext(cr, rd[1], W / 2, 220, 80, WHITE, 1, sw=10)
    win = rd[4]; tw_ = at(s, rd[5]) - 0.05 if win else None
    mp = 'happy' if win == 'P' and tw_ and t >= tw_ else 'shock' if win == 'I' and tw_ and t >= tw_ else 'angry'
    mi = 'happy' if win == 'I' and tw_ and t >= tw_ else 'shock' if win == 'P' and tw_ and t >= tw_ else 'angry'
    if rd[6]: bars(cr, t, s, rd[6]); ball(cr, 'ph', 250, 760, 120, mp, 0, 0.5); ball(cr, 'id', W - 250, 760, 120, mi, 0, -0.5)
    elif rd[0] == 'r6':
        th = at(s, 'Host') - 0.1
        if t >= th: slam(cr, 'HOST, READ THE POLL!', W / 2, 360, 96, GOLD, t, th, maxw=1700)
        for word, txt, y in (('tie', 'ADOBO WINS: 3 — 3 TIE!', 560), ('takes', 'RENDANG WINS: INDONESIA 4 — 2!', 700)):
            tj = at(s, word) - 0.25
            if t >= tj: chip(cr, txt, W / 2, y, 60, WHITE, INK, pop_k(t, tj), 1)
        balls(cr, t, 'shock', 'shock', y=860, r=120)
    else:
        balls(cr, t, mp, mi)
        for item in rd[7]:
            word, lab = item; tj = at(s, word) - 0.1
            if t < tj: continue
            if lab == 'months':
                for j, m in enumerate(('SEP', 'OCT', 'NOV', 'DEC')):
                    tk = tj + j * 0.15; kk = pop_k(t, tk, 0.3) if t >= tk else 0
                    if kk <= 0: continue
                    cr.save(); cr.translate(690 + j * 180, 520); cr.scale(kk, kk); rrect(cr, -75, -85, 150, 170, 20); cr.set_source_rgb(1, 1, 1); cr.fill(); rrect(cr, -75, -85, 150, 50, 20); cr.set_source_rgb(0.85, 0.15, 0.2); cr.fill()
                    ptext(cr, m, 0, -48, 34, WHITE, 1, sw=0, shadow=False); emoji(cr, '🎄', 0, 25, 70, 1); cr.restore()
            else: chip(cr, lab, W / 2, 760, 60, GOLD, INK, pop_k(t, tj), 1)
    if win and t >= tw_:
        col = PH_C if win == 'P' else ID_C; k = ease_out(prog(t, tw_, tw_ + 0.25)); f = 1 - prog(t, tw_, tw_ + 0.3)
        if f > 0: cr.set_source_rgba(*col, 0.3 * f); cr.paint()
        txt = ('PHILIPPINES' if win == 'P' else 'INDONESIA') + ' WINS!'
        cr.save(); cr.translate(W / 2, 340); cr.rotate(-0.03); cr.scale(lerp(2.2, 1, k), lerp(2.2, 1, k)); rrect(cr, -380, -70, 760, 120, 26); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
        ptext(cr, txt, 0, 18, fit(cr, txt, 70, 700), WHITE, 1, sw=0, shadow=False); cr.restore()
        if t - tw_ < 1.6:                                       # confetti
            dt = t - tw_
            for q in range(70):
                a = (q * 2.39996) % 6.283; sp = 500 + (q * 53) % 700; x = W / 2 + math.cos(a) * sp * dt; y = 340 + math.sin(a) * sp * dt + 700 * dt * dt
                cr.save(); cr.translate(x, y); cr.rotate(dt * 10 + q); cr.rectangle(-10, -6, 20, 12); cr.set_source_rgba(*(col if q % 3 else GOLD[:3]), 1 - dt / 1.6); cr.fill(); cr.restore()
    vignette(cr, 0.45)
def sc_outro(cr, t, s):
    stage(cr, t); logo(cr, W / 2, 300, 300); scoreboard(cr, t)
    ts = at(s, 'Subscribe') - 0.1
    if t >= ts: S.subscribe(cr, t, ts, W / 2 - 60, 640, 1.0)
    tc = at(s, 'drop') - 0.1
    if t >= tc: chip(cr, 'DROP YOUR NEXT LIVE BATTLE IN THE CHAT', W / 2, 800, 52, GOLD, INK, pop_k(t, tc), 1)
    vignette(cr)
SCENE = {'intro': sc_intro, 'q': sc_q, 'vote': sc_vote, 'r': sc_r, 'outro': sc_outro}
def frame(cr, t):
    s = next((x for x in SEGS if x['t0'] <= t < x['t1']), SEGS[-1])
    SCENE[s['kind']](cr, t, s); captions(cr, t, s)
    f = 1 - prog(t, s['t0'], s['t0'] + 0.1)
    if f > 0 and s is not SEGS[0]: cr.set_source_rgba(1, 1, 1, 0.4 * f); cr.paint()
    fo = prog(t, SEGS[-1]['t1'] - 0.6, SEGS[-1]['t1'])
    if fo > 0: cr.set_source_rgba(0, 0, 0, fo); cr.paint()

def render_chunk(args):
    i0, i1, path = args
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(i0, i1): cr.identity_matrix(); cr.reset_clip(); frame(cr, i / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait(); return path

def main():
    global LOGO, SEGS
    data, logo_p, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
    for c in ('ph', 'id'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
    LOGO = cairo.ImageSurface.create_from_png(logo_p)
    SEGS, audio, dur = build(out)
    for s in SEGS: print(f"{s['key']:7} {s['t0']:7.2f}-{s['t1']:7.2f}")
    print('dur', round(dur, 2))
    if '--preview' in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for ts in sys.argv[sys.argv.index('--preview') + 1].split(','): cr.identity_matrix(); cr.reset_clip(); frame(cr, float(ts)); surf.write_to_png(f'{out}/pv_{ts}.png')
        return
    n = int(dur * SR); v = np.zeros(n)
    for t0, sig in audio: i = int(t0 * SR); v[i:i + len(sig)] += sig[:n - i]
    ev = [('boom', 0.0)]
    for s in SEGS:
        ev.append(('whoosh', max(0, s['t0'] - 0.25)))
        if s['kind'] == 'vote': ev += [('pop', s['t0'] + k) for k in range(int(VOTE))] + [('ding', s['t1'] - 0.05)]
        if s['kind'] == 'r' and ROUNDS[s['ri']][4]: ev += [('boom', at(s, ROUNDS[s['ri']][5])), ('ding', at(s, ROUNDS[s['ri']][5]) + 0.05)]
    S.W, S.H, S.SR = W, H, SR   # one sample rate for voices and mix (was 44.1k vs 48k)
    S.write_wav(f'{out}/live.wav', S.sfx_track(dur, ev, v, 0.0))
    nfr = int(dur * FPS); workers = os.cpu_count() or 4; b = np.linspace(0, nfr, workers * 2 + 1).astype(int)
    parts = [(int(x), int(y), f'{out}/part{k:02d}.mp4') for k, (x, y) in enumerate(zip(b[:-1], b[1:]))]
    with Pool(workers) as p: done = p.map(render_chunk, parts)
    open(f'{out}/parts.txt', 'w').write(''.join(f"file '{os.path.abspath(d)}'\n" for d in done))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/parts.txt', '-i', f'{out}/live.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{out}/live-battle-philippines-vs-indonesia.mp4'], check=True)
    for d in done: os.remove(d)
    print('done')
if __name__ == '__main__':
    main()
