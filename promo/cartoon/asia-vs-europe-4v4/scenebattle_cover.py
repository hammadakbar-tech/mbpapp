# 9:16 cover: Santorini sunset, the crown flying from Greece to the Philippines (the opening twist), both teams below.
import sys, os, math, cairo
data, out = sys.argv[1:3]
sys.argv = ['scenebattle.py', data, os.path.join(out, 'x')]
import scenebattle as M, scenes as SC
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
for c in M.C: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
SC.islands(cr, 2.0, 0)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0.55); g.add_color_stop_rgba(0.3, 0, 0, 0, 0); g.add_color_stop_rgba(0.75, 0, 0, 0, 0.1); g.add_color_stop_rgba(1, 0, 0, 0, 0.75); cr.set_source(g); cr.paint()
def shadow(x, y, r):
    sh = cairo.RadialGradient(x, y, 0, x, y, r); sh.add_color_stop_rgba(0, 0, 0, 0, 0.45); sh.add_color_stop_rgba(1, 0, 0, 0, 0)
    cr.save(); cr.translate(x, y); cr.scale(1, 0.22); cr.translate(-x, -y); cr.set_source(sh); cr.arc(x, y, r, 0, 2 * math.pi); cr.fill(); cr.restore()
shadow(270, 1440, 230); ball(cr, 'gr', 270, 1210, 230, 'shock', 0, 0.6); M.E.draw_mouth(cr, 270, 1210, 230, 0.9, 'shock', 0.6)
shadow(810, 1440, 230); ball(cr, 'ph', 810, 1210, 230, 'happy', 0, -0.6); M.E.draw_mouth(cr, 810, 1210, 230, 0.6, 'happy', -0.6)
for q in range(14):                                                    # the crown's flight trail
    k = q / 13; x = 300 + (780 - 300) * k; y = 930 - math.sin(math.pi * k) * 330
    cr.new_path(); cr.arc(x, y, 6 + 14 * k, 0, 2 * math.pi); cr.set_source_rgba(1, 0.85, 0.3, 0.15 + 0.5 * k); cr.fill()
M.E.glow(cr, 700, 720, 200, (1, 0.85, 0.3), 0.7); emoji(cr, '👑', 700, 720, 210, 1, rot=0.5)
emoji(cr, '😱', 470, 990, 120, 1)
def outlined(txt, x, y, size, col, maxw, rot=-0.035):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
outlined('ASIA vs EUROPE', 540, 170, 140, WHITE, 1020); outlined('THE ISLAND KING… LOSES?!', 540, 330, 80, GOLD, 1000)
cr.save(); cr.translate(860, 460); cr.rotate(0.1); rrect(cr, -150, -58, 300, 104, 26); cr.set_source_rgb(1, 0.82, 0.2); cr.fill_preserve(); cr.set_source_rgb(0, 0, 0); cr.set_line_width(7); cr.stroke()
ptext(cr, '4 vs 4', 0, 26, 72, (0.08, 0.08, 0.12), 1, sw=0, shadow=False); cr.restore()
for j, c in enumerate(['fr', 'it', 'ro']): ball(cr, c, 90 + j * 120, 1580, 55, 'angry', 0, 0.5)
for j, c in enumerate(['vn', 'id', 'my']): ball(cr, c, W - 90 - j * 120, 1580, 55, 'angry', 0, -0.5)
cr.save(); cr.translate(540, 1790); cr.rotate(-0.025); rrect(cr, -490, -86, 980, 150, 36); cr.set_source_rgb(0.08, 0.08, 0.12); cr.fill_preserve(); cr.set_source_rgb(1, 0.82, 0.2); cr.set_line_width(8); cr.stroke()
ptext(cr, 'WHO WINS?', 0, 36, fit(cr, 'WHO WINS?', 110, 910), WHITE, 1, sw=10); cr.restore()
s.write_to_png(os.path.join(out, 'cover-9x16.png')); print('ok')
