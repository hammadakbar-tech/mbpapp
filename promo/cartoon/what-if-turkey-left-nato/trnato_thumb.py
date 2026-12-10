# 16:9 thumbnail: Turkey ball walking out (suitcase), shocked allies, the big question. Neutral, no side taken.
import sys, os, math, cairo
data, out = sys.argv[1:3]
sys.argv = ['trnato.py', data, out]
import trnato as M
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
from quiz import hexc
for c in ('tr', 'us', 'gr', 'fr', 'de', 'gb'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
M.load_geo()
W, H = 1920, 1080; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
cr.set_source_rgb(*M.OCEAN); cr.paint()
lon, lat, span = 20, 46, 62; sc = W / (span * M.KX)
cr.save(); cr.translate(W / 2, H / 2 + 60); cr.scale(sc, sc); cr.translate(-lon * M.KX, lat)
for nm, xs, ys, bb in M.GEO['polys']:
    cr.new_path(); cr.move_to(xs[0], ys[0])
    for a, b in zip(xs[1:], ys[1:]): cr.line_to(a, b)
    cr.close_path(); col = M.TR_C if nm == 'Turkey' else (M.NATO_C if nm in M.NATO else M.LAND)
    cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgba(0.08, 0.08, 0.1, 0.6); cr.set_line_width(1.2 / sc); cr.stroke()
cr.restore()
g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgba(0, 0.02, 0.05, 0.2, 0.75); g.add_color_stop_rgba(0.45, 0, 0, 0, 0.1); g.add_color_stop_rgba(1, 0.3, 0.02, 0.02, 0.55); cr.set_source(g); cr.paint()
# allies, shocked, on the left
for j, (code, x, y, r) in enumerate((('us', 230, 640, 150), ('fr', 470, 820, 120), ('de', 200, 930, 110), ('gb', 470, 540, 105), ('gr', 700, 690, 115))):
    ball(cr, code, x, y, r, 'shock', 0, 0.6)
emoji(cr, '😱', 700, 520, 110, 1)
# Turkey walking away, with a suitcase
cr.save(); cr.translate(1420, 720); cr.rotate(0.08)
g2 = cairo.RadialGradient(0, 0, 0, 0, 0, 420); g2.add_color_stop_rgba(0, *M.TR_C, 0.55); g2.add_color_stop_rgba(1, *M.TR_C, 0); cr.set_source(g2); cr.paint()
ball(cr, 'tr', 0, 0, 260, 'neutral', 0, 0.7); cr.restore()
emoji(cr, '🧳', 1740, 900, 200, 1); emoji(cr, '👋', 1150, 560, 150, 1)
for q in range(3): ptext(cr, '›', 1080 + q * 70, 760, 160, WHITE, 0.25 + 0.25 * q, sw=0, shadow=False)
def outlined(txt, x, y, size, col, maxw, rot=-0.025):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
outlined('WHAT IF TURKEY', W / 2, 150, 150, WHITE, 1700); outlined('LEFT NATO?', W / 2, 310, 170, GOLD, 1500)
cr.save(); cr.translate(1420, 1020); rrect(cr, -250, -50, 500, 84, 42); cr.set_source_rgb(*M.TR_C); cr.fill(); ptext(cr, 'TURKEY', 0, 14, 52, WHITE, 1, sw=0, shadow=False); cr.restore()
s.write_to_png(os.path.join(out, 'thumb-16x9.png')); print('ok')
