# 9:16 cover for Philippines vs Vietnam Part 2 (War Mode): map, clashing comets, bandaged angry balls, no spoiler.
import sys, os, math, cairo
data, out = sys.argv[1:3]
sys.argv = ['phvn2.py', 'short', data, out]
import phvn2 as M
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
for c in ('ph', 'vn'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
ph = B.FL['ph']; wf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ph.get_width(), ph.get_height()); c2 = cairo.Context(wf)   # WAR MODE: red on top
c2.translate(0, ph.get_height()); c2.scale(1, -1); c2.set_source_surface(ph, 0, 0); c2.paint(); B.FL['ph'] = wf
M.load_geo(); M.build_map()
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
cr.set_source_rgb(*M.OCEAN); cr.paint()
sc = W / (M.MW * 0.86); cr.save(); cr.translate(W / 2, 900); cr.scale(sc, sc); cr.translate(-M.MW / 2, -M.MH / 2); cr.set_source_surface(M.GEO['map'], 0, 0); cr.paint(); cr.restore()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.02, 0.03, 0.1, 0.95); g.add_color_stop_rgba(0.24, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0.15); g.add_color_stop_rgba(1, 0.02, 0.03, 0.1, 0.95); cr.set_source(g); cr.paint()
def comet(x0, y0, x1, y1, col, bend):
    for q in range(40):
        k = q / 39; x = x0 + (x1 - x0) * k; y = y0 + (y1 - y0) * k - math.sin(math.pi * k) * bend; r = 10 + 34 * k
        cr.new_path(); cr.arc(x, y, r * 1.6, 0, 2 * math.pi); cr.set_source_rgba(*col, 0.08 + 0.25 * k); cr.fill()
        cr.new_path(); cr.arc(x, y, r * 0.55, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 0.85, 0.2 + 0.7 * k); cr.fill()
comet(260, 1200, 540, 860, M.N_C, 170); comet(820, 1200, 540, 860, M.A_C, 170)
M.blast(cr, 540, 860, 0.32, 1.0, 3); emoji(cr, '💥', 540, 855, 250, 1)
for code, x, look in (('vn', 250, 0.6), ('ph', 830, -0.6)):
    col = M.N_C if code == 'vn' else M.A_C; g = cairo.RadialGradient(x, 1410, 0, x, 1410, 330); g.add_color_stop_rgba(0, *col, 0.55); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()
    ball(cr, code, x, 1410, 225, 'angry', 0, look); M.bandages(cr, x, 1410, 225, 2)
emoji(cr, '⭐', 110, 1180, 70, 1); emoji(cr, '⭐', 970, 1185, 70, 1)
def outlined(txt, x, y, size, col, maxw, rot=-0.035):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
outlined('PHILIPPINES', 540, 200, 170, M.A_C, 1020); outlined('vs', 540, 320, 100, GOLD, 500, 0); outlined('VIETNAM', 540, 470, 190, M.N_C, 1000)
cr.save(); cr.translate(540, 620); cr.rotate(0.03); rrect(cr, -330, -62, 660, 112, 30); cr.set_source_rgb(0.08, 0.08, 0.12); cr.fill_preserve(); cr.set_source_rgb(*GOLD[:3]); cr.set_line_width(6); cr.stroke()
ptext(cr, 'PART 2 · WAR MODE', 0, 30, fit(cr, 'PART 2 · WAR MODE', 72, 610), GOLD, 1, sw=0, shadow=False); cr.restore()
cr.save(); cr.translate(540, 1745); cr.rotate(-0.03); rrect(cr, -480, -90, 960, 160, 36); cr.set_source_rgb(0.78, 0.08, 0.1); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8); cr.stroke()
ptext(cr, 'WHO WINS THE REMATCH?', 0, 42, fit(cr, 'WHO WINS THE REMATCH?', 100, 900), WHITE, 1, sw=12); cr.restore()
s.write_to_png(os.path.join(out, 'cover-9x16.png')); print('ok')
