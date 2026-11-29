# 9:16 covers: (1) the GeoBall News trailer Short, (2) the 9:16 full Canada vs Asia episode for TikTok/Facebook.
# Usage: python3 canews_cover.py <data_dir> <out_dir>
import os, sys, math, cairo
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE, INK
from quiz import hexc
W, H = 1080, 1920
RED = hexc('#E3122B')[:3]; NAVY = (0.03, 0.06, 0.16)
data, out = sys.argv[1:3]
ASIA = ('in', 'ph', 'jp', 'kr', 'vn', 'pk', 'id', 'th', 'mn', 'sg')
for c in ('au', 'ca') + ASIA: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))

def rays(cr, cx, cy, col, a):
    for j in range(28):
        t = j / 28 * 2 * math.pi; cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + 2400 * math.cos(t), cy + 2400 * math.sin(t))
        cr.line_to(cx + 2400 * math.cos(t + 0.1), cy + 2400 * math.sin(t + 0.1)); cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()

def sorry(cr, x, y, size, rot):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, 'SORRY!', 0, 0, size, GOLD, 1, sw=size * 0.16); cr.restore()

# ---- 1. news trailer cover ----
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.02, 0.05, 0.18); g.add_color_stop_rgb(1, 0.25, 0.02, 0.08); cr.set_source(g); cr.paint()
rays(cr, 540, 1000, (1, 0.3, 0.3), 0.07)
rrect(cr, 40, 150, 1000, 150, 26); cr.set_source_rgb(*RED); cr.fill()
emoji(cr, '🚨', 95, 225, 80, 1); emoji(cr, '🚨', 985, 225, 80, 1)
ptext(cr, 'BREAKING NEWS', 540, 256, 80, WHITE, 1, sw=0, shadow=False)
cr.save(); cr.translate(540, 420); cr.rotate(-0.03); ptext(cr, 'CANADA INVADES', 0, 0, fit(cr, 'CANADA INVADES', 120, 1000), WHITE, 1, sw=18); cr.restore()
cr.save(); cr.translate(540, 560); cr.rotate(-0.03); ptext(cr, 'ASIA!', 0, 0, 170, GOLD, 1, sw=22); cr.restore()
for j, c in enumerate(ASIA):                              # Asia surrounding Canada
    a = -math.pi / 2 + (j + 0.5) / 10 * 2 * math.pi; ball(cr, c, 540 + 430 * math.cos(a), 1050 + 320 * math.sin(a), 80, 'angry', 0, -math.cos(a))
ball(cr, 'ca', 540, 1050, 230, 'shock', 0, 0)
sorry(cr, 330, 800, 64, -0.25); sorry(cr, 760, 1330, 64, -0.18)
rrect(cr, 40, 1470, 1000, 170, 24); cr.set_source_rgb(0.97, 0.97, 1); cr.fill()
rrect(cr, 40, 1470, 250, 170, 24); cr.set_source_rgb(*GOLD[:3]); cr.fill(); emoji(cr, '🍁', 165, 1555, 110, 1)
ptext(cr, 'SORRY METER: ???', 665, 1585, fit(cr, 'SORRY METER: ???', 84, 720), INK, 1, sw=0, shadow=False)
s.write_to_png(f'{out}/cover-news-trailer-9x16.png')

# ---- 2. full-episode 9:16 cover (TikTok / Facebook) ----
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
cr.rectangle(0, 0, W, 960); cr.set_source_rgb(0.85, 0.08, 0.14); cr.fill(); cr.rectangle(0, 960, W, 960); cr.set_source_rgb(0.98, 0.72, 0.2); cr.fill()
cr.save(); cr.rectangle(0, 0, W, 960); cr.clip(); rays(cr, 540, 620, (1, 1, 1), 0.12); cr.restore()
cr.save(); cr.rectangle(0, 960, W, 960); cr.clip(); rays(cr, 540, 1350, (1, 1, 1), 0.15); cr.restore()
cr.new_path(); cr.move_to(0, 920); cr.line_to(W, 860); cr.line_to(W, 1000); cr.line_to(0, 1060); cr.close_path(); cr.set_source_rgb(1, 1, 1); cr.fill()
cr.save(); cr.translate(540, 210); cr.rotate(-0.03); ptext(cr, 'CANADA', 0, 0, 150, WHITE, 1, sw=24); cr.restore()
ball(cr, 'ca', 540, 600, 250, 'angry', 0, 0); emoji(cr, '🍁', 190, 420, 110, 1, rot=-0.3); emoji(cr, '🍁', 890, 430, 110, 1, rot=0.3)
cr.new_path(); cr.arc(540, 960, 110, 0, 2 * math.pi); cr.set_source_rgb(0.05, 0.05, 0.12); cr.fill(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8); cr.stroke()
ptext(cr, 'VS', 540, 1000, 110, GOLD, 1, sw=18)
for j, c in enumerate(ASIA):
    x = 140 + (j % 5) * 200; y = 1170 + (j // 5) * 190; ball(cr, c, x, y, 85, 'angry', 0, 0)
cr.save(); cr.translate(540, 1610); cr.rotate(-0.03); ptext(cr, 'ALL OF ASIA', 0, 0, 130, WHITE, 1, sw=22); cr.restore()
cr.save(); cr.translate(540, 1770); cr.rotate(-0.03); rrect(cr, -330, -66, 660, 116, 30); cr.set_source_rgb(*NAVY); cr.fill()
ptext(cr, 'EPISODE 1', 0, 24, 76, GOLD, 1, sw=0, shadow=False); cr.restore()
s.write_to_png(f'{out}/cover-full-episode-9x16.png'); print('ok')
