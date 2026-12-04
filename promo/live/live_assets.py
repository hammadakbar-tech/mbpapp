# GeoBall Wars live-stream kit: OBS overlay PNGs, "Starting soon" countdown video, "Be right back" loop, stream/Premiere thumbnails.
# Usage: python3 live_assets.py <data_dir> <logo.png> <out_dir> [--stills-only]
import os, sys, math, cairo, numpy as np
import season as S
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, pop_k, slam, chip, GOLD, WHITE, INK
from quiz import clamp, lerp, prog, ease_out, hexc, SR
W, H = 1920, 1080
data, logo_p, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
CODES = ['au', 'ph', 'us', 'ca', 'in', 'pk', 'jp', 'gb', 'fr', 'ru', 'id', 'gr', 'es', 'kr', 'vn', 'br']
for c in CODES: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
LOGO = cairo.ImageSurface.create_from_png(logo_p)
RED = hexc('#E3122B')[:3]; NAVY = (0.03, 0.05, 0.14); PH_C, ID_C = hexc('#3D7BFF')[:3], hexc('#E8333F')[:3]

def logo(cr, x, y, size):
    r = LOGO.get_width() / 2; s = size / LOGO.get_width()
    cr.save(); cr.translate(x, y); cr.scale(s, s); cr.new_path(); cr.arc(0, 0, r * 0.985, 0, 2 * math.pi); cr.clip(); cr.translate(-r, -r); cr.set_source_surface(LOGO, 0, 0); cr.paint(); cr.restore()
def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
def stage(cr, t, c1=(1, 0.75, 0.2), c2=(0.3, 0.5, 1)):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.03, 0.04, 0.14); g.add_color_stop_rgb(1, 0.08, 0.05, 0.2); cr.set_source(g); cr.paint()
    for j in range(36):
        a = j / 36 * 2 * math.pi + t * 0.1; cr.new_path(); cr.move_to(W / 2, H / 2); cr.line_to(W / 2 + 2600 * math.cos(a), H / 2 + 2600 * math.sin(a)); cr.line_to(W / 2 + 2600 * math.cos(a + 0.07), H / 2 + 2600 * math.sin(a + 0.07)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.05); cr.fill()
    glow(cr, 0, H * 0.6, 1000, c1, 0.4); glow(cr, W, H * 0.6, 1000, c2, 0.4)
    for q in range(60): cr.new_path(); cr.arc((q * 331) % W, (q * 197) % H, 1.5 + q % 3, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.25 + 0.3 * math.sin(t * 2 + q)); cr.fill()
def parade(cr, t, y=1000, r=58):
    for j, c in enumerate(CODES):
        sp = (W + 400) / len(CODES); x = (j * sp + t * 120) % (W + 400) - 200; ball(cr, c, x, y - abs(math.sin(t * 6 + j)) * 16, r, 'happy', 0, 0)
def vignette(cr, a=0.5):
    g = cairo.RadialGradient(W / 2, H / 2, 380, W / 2, H / 2, 1150); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()
def panel(cr, x, y, w, h, r=24, a=0.82, border=GOLD[:3]):
    rrect(cr, x, y, w, h, r); cr.set_source_rgba(*NAVY, a); cr.fill_preserve(); cr.set_source_rgb(*border); cr.set_line_width(5); cr.stroke()

# ---------- OBS overlay (transparent) ----------
def overlay():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    logo(cr, 105, 105, 170)                                                   # logo badge
    rrect(cr, 200, 60, 150, 56, 14); cr.set_source_rgb(*RED); cr.fill(); cr.new_path(); cr.arc(232, 88, 10, 0, 6.3); cr.set_source_rgb(1, 1, 1); cr.fill()
    ptext(cr, 'LIVE', 290, 104, 36, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    # scoreboard frame: its own PNG so it can be hidden while the battle video (which has its own scoreboard) plays
    sb = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cs = cairo.Context(sb); panel(cs, 610, 24, 700, 120, 30)
    for x, col, nm in ((700, PH_C, 'PH'), (1220, ID_C, 'ID')):
        rrect(cs, x - 70, 44, 140, 80, 18); cs.set_source_rgba(*col, 0.9); cs.fill()
    ptext(cs, 'VS', 960, 106, 52, GOLD, 1, sw=0, shadow=False); sb.write_to_png(f'{out}/obs-scoreboard-1920x1080.png')
    # chat box frame (right) — place the OBS chat source here
    panel(cr, 1430, 180, 460, 700, 26, 0.55)
    rrect(cr, 1430, 180, 460, 70, 26); cr.set_source_rgba(*GOLD[:3], 0.95); cr.fill(); ptext(cr, 'LIVE CHAT 💬'.replace(' 💬', ''), 1660, 230, 40, INK, 1, sw=0, shadow=False)
    # subscriber goal bar (bottom) — put an OBS text source for "123 / 500" over the bar
    panel(cr, 360, 960, 1200, 90, 45)
    ptext(cr, 'SUB GOAL', 480, 1020, 38, GOLD, 1, sw=0, shadow=False)
    rrect(cr, 600, 985, 930, 40, 20); cr.set_source_rgba(1, 1, 1, 0.15); cr.fill()
    # bottom-left call to action
    s.write_to_png(f'{out}/obs-overlay-1920x1080.png')
    # separate goal-bar fill strips, to crop in OBS as the goal grows
    s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 930, 40); c2 = cairo.Context(s2); rrect(c2, 0, 0, 930, 40, 20)
    g = cairo.LinearGradient(0, 0, 930, 0); g.add_color_stop_rgb(0, 0.2, 0.8, 0.4); g.add_color_stop_rgb(1, 1, 0.8, 0.2); c2.set_source(g); c2.fill(); s2.write_to_png(f'{out}/obs-subgoal-fill-930x40.png')

# ---------- thumbnails ----------
def thumb(path, top, mid, live=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    cr.new_path(); cr.move_to(0, 0); cr.line_to(W * 0.56, 0); cr.line_to(W * 0.44, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*PH_C); cr.fill()
    cr.new_path(); cr.move_to(W * 0.56, 0); cr.line_to(W, 0); cr.line_to(W, H); cr.line_to(W * 0.44, H); cr.close_path(); cr.set_source_rgb(*ID_C); cr.fill()
    for j in range(36):
        a = j / 36 * 2 * math.pi; cr.new_path(); cr.move_to(W / 2, H / 2); cr.line_to(W / 2 + 2600 * math.cos(a), H / 2 + 2600 * math.sin(a)); cr.line_to(W / 2 + 2600 * math.cos(a + 0.08), H / 2 + 2600 * math.sin(a + 0.08)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.1); cr.fill()
    vignette(cr, 0.45)
    ball(cr, 'ph', 470, 640, 300, 'angry', 0, 0.6); ball(cr, 'id', W - 470, 640, 300, 'angry', 0, -0.6)
    cr.new_path(); cr.arc(W / 2, 640, 120, 0, 2 * math.pi); cr.set_source_rgb(*NAVY); cr.fill(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(9); cr.stroke(); ptext(cr, 'VS', W / 2, 682, 120, GOLD, 1, sw=0, shadow=False)
    if live:
        rrect(cr, 60, 50, 330, 120, 30); cr.set_source_rgb(*RED); cr.fill(); cr.new_path(); cr.arc(125, 110, 22, 0, 6.3); cr.set_source_rgb(1, 1, 1); cr.fill()
        ptext(cr, 'LIVE', 255, 140, 84, WHITE, 1, sw=0, shadow=False)
    logo(cr, W - 130, 130, 210)
    cr.save(); cr.translate(W / 2, 250); cr.rotate(-0.03); ptext(cr, top, 0, 0, fit(cr, top, 150, 1300), WHITE, 1, sw=24); cr.restore()
    cr.save(); cr.translate(W / 2, 1000); cr.rotate(-0.03); rrect(cr, -560, -95, 1120, 150, 40); cr.set_source_rgb(*GOLD[:3]); cr.fill(); ptext(cr, mid, 0, 30, fit(cr, mid, 96, 1060), INK, 1, sw=0, shadow=False); cr.restore()
    s.write_to_png(path)

# ---------- videos ----------
def starting_soon(cr, t, dur=180.0):
    stage(cr, t); left = max(0, dur - t); mm, ss = int(left // 60), int(left % 60)
    logo(cr, W / 2, 300, 360 + 10 * math.sin(t * 2))
    ptext(cr, 'STARTING SOON', W / 2, 580, 120, WHITE, 1, sw=16)
    panel(cr, W / 2 - 230, 620, 460, 150, 40); ptext(cr, f'{mm}:{ss:02d}', W / 2, 735, 120, GOLD, 1, sw=0, shadow=False)
    ptext(cr, "TONIGHT: PHILIPPINES vs INDONESIA · YOU VOTE LIVE!", W / 2, 850, 50, WHITE, 1, sw=8)
    parade(cr, t); vignette(cr, 0.4)
def brb(cr, t):
    stage(cr, t, (0.3, 0.9, 0.6), (1, 0.4, 0.6))
    logo(cr, W / 2, 330, 380 + 12 * math.sin(t * 2))
    ptext(cr, 'BE RIGHT BACK!', W / 2, 640, 140, GOLD, 1, sw=18)
    ptext(cr, 'Drop your next battle in the chat 👇'.replace(' 👇', ''), W / 2, 760, 56, WHITE, 1, sw=8)
    for j in range(3):                                                      # sleepy balls
        x = W / 2 + (j - 1) * 260; ball(cr, ('ph', 'au', 'ca')[j], x, 900 + 6 * math.sin(t * 2 + j), 80, 'happy', 0, 0)
        ptext(cr, 'z', x + 70, 820 - ((t * 40 + j * 30) % 80), 40, WHITE, 1 - ((t * 0.5 + j * 0.3) % 1), sw=4)
    vignette(cr, 0.4)
def render(name, dur, fps, draw, music=True):
    S.W, S.H, S.FPS = W, H, fps
    S.write_wav(f'{out}/{name}.wav', S.sfx_track(dur, [], None, 0.0, music)); S.render(f'{out}/{name}.mp4', dur, draw, f'{out}/{name}.wav')

overlay()
thumb(f'{out}/thumb-live-philippines-vs-indonesia.png', 'YOU DECIDE THE WINNER!', 'LIVE BATTLE · VOTE IN CHAT')
thumb(f'{out}/thumb-premiere-philippines-vs-indonesia.png', 'PHILIPPINES vs INDONESIA', 'WHO WINS? VOTE LIVE!', live=False)
if '--stills-only' not in sys.argv:
    render('starting-soon-3min', 180.0, 20, starting_soon)
    render('be-right-back-loop', 20.0, 20, brb)
print('ok')
