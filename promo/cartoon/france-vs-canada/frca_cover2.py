# Engaging 9:16 cover for France vs Canada: comets crossing the Atlantic, a blast, bandaged angry balls, a cliffhanger line.
import sys, os, math, cairo
data, out = sys.argv[1:3]
sys.argv = ['frca.py', 'short', data, out]
import frca as M
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
for c in ('fr', 'ca'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
os.makedirs(os.path.join(out, 'tmp'), exist_ok=True); sys.argv = ['frca_art.py', data, os.path.join(out, 'tmp')]
import frca_art as ART                                       # reuse its Atlantic map painter
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
ART.draw_map(cr, W, H, -26, 58, 20, 84)
cr.set_source_rgba(0, 0, 0, 0.25); cr.paint()
def comet(x0, y0, x1, y1, col, bend):
    for q in range(40):
        k = q / 39; x = x0 + (x1 - x0) * k; y = y0 + (y1 - y0) * k - math.sin(math.pi * k) * bend
        r = 10 + 34 * k; cr.new_path(); cr.arc(x, y, r * 1.6, 0, 2 * math.pi); cr.set_source_rgba(*col, 0.08 + 0.25 * k); cr.fill()
        cr.new_path(); cr.arc(x, y, r * 0.55, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 0.85, 0.2 + 0.7 * k); cr.fill()
comet(250, 1170, 545, 820, M.N_C, 180)          # Canada fires east
comet(830, 1170, 545, 820, M.A_C, 180)          # France fires west
M.blast(cr, 545, 820, 0.32, 1.0, 3)             # mid-Atlantic explosion where they meet
emoji(cr, '💥', 545, 815, 260, 1)
# angry, bandaged fighters
for code, x, look in (('ca', 250, 0.6), ('fr', 830, -0.6)):
    g = cairo.RadialGradient(x, 1390, 0, x, 1390, 330); col = M.N_C if code == 'ca' else M.A_C
    g.add_color_stop_rgba(0, *col, 0.55); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
    ball(cr, code, x, 1390, 235, 'angry', 0, look); M.bandages(cr, x, 1390, 235, 2)
emoji(cr, '⭐', 120, 1150, 70, 1); emoji(cr, '⭐', 960, 1160, 70, 1)
emoji(cr, '💣', 110, 760, 120, 1); emoji(cr, '🪖', 970, 760, 120, 1)
def outlined(txt, x, y, size, col, maxw, rot=-0.035):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
outlined('FRANCE', 540, 210, 210, M.A_C, 1000); outlined('vs', 540, 340, 110, GOLD, 500, 0); outlined('CANADA', 540, 500, 210, M.N_C, 1000)
# score + cliffhanger badges
cr.save(); cr.translate(540, 640); cr.rotate(0.03); rrect(cr, -150, -62, 300, 112, 30); cr.set_source_rgba(0.03, 0.05, 0.14, 0.92); cr.fill_preserve(); cr.set_source_rgb(*GOLD[:3]); cr.set_line_width(6); cr.stroke(); ptext(cr, '3 — 3', 0, 30, 84, WHITE, 1, sw=0, shadow=False); cr.restore()
cr.save(); cr.translate(540, 1730); cr.rotate(-0.03); rrect(cr, -480, -90, 960, 160, 36); cr.set_source_rgb(0.78, 0.08, 0.1); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8); cr.stroke()
ptext(cr, 'WHO WINS THE WAR?', 0, 42, fit(cr, 'WHO WINS THE WAR?', 104, 900), WHITE, 1, sw=12); cr.restore()
cr.save(); cr.translate(540, 1855); rrect(cr, -330, -40, 660, 70, 35); cr.set_source_rgb(1, 0.82, 0.2); cr.fill(); ptext(cr, 'FINAL ROUND: MILITARY BUDGET', 0, 16, fit(cr, 'FINAL ROUND: MILITARY BUDGET', 40, 620), (0.08, 0.08, 0.12), 1, sw=0, shadow=False); cr.restore()
s.write_to_png(os.path.join(out, 'cover-9x16.png')); print('ok')
