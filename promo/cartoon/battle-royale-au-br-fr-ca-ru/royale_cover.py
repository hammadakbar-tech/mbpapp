# 9:16 cover for the battle royale: world map, five angry balls, comets and blasts, no spoiler.
import sys, os, math, cairo
data, out = sys.argv[1:3]
sys.argv = ['royale.py', data, out]
import royale as M
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
for c in M.C: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
M.load_geo()
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
cr.set_source_rgb(*M.OCEAN); cr.paint()
lon0, lon1, lat0, lat1 = -150.0, 175.0, -50.0, 82.0; P = W / (lon1 - lon0); oy = 760 - (lat1 - lat0) * P / 2
def mp(lo, la): return (lo - lon0) * P, oy + (lat1 - la) * P
cr.save(); x0_, y0_ = mp(lon0, lat1); x1_, y1_ = mp(lon1, -44); cr.rectangle(x0_, y0_, x1_ - x0_, y1_ - y0_); cr.clip()
for nm, s_, lat in M.GEO['polys']:
    code = M.NM2CODE.get(nm); col = M.C[code][3] if code else (0.78, 0.74, 0.6)
    for off in (-360, 0, 360):
        if s_.max() + off < lon0 or s_.min() + off > lon1: continue
        x, y = mp(s_[0] + off, lat[0]); cr.new_path(); cr.move_to(x, y)
        for a, b in zip(s_[1:], lat[1:]): x, y = mp(a + off, b); cr.line_to(x, y)
        cr.close_path(); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgba(0.1, 0.1, 0.12, 0.6); cr.set_line_width(1); cr.stroke()
cr.restore()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.02, 0.03, 0.1, 0.92); g.add_color_stop_rgba(0.2, 0, 0, 0, 0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0.1); g.add_color_stop_rgba(1, 0.02, 0.03, 0.1, 0.95); cr.set_source(g); cr.paint()
cent = {c: mp(*M.GEO['cent'][c]) for c in M.C}
def comet(a, b, col, bend):
    (x0, y0), (x1, y1) = cent[a], cent[b]
    for q in range(36):
        k = q / 35; x = x0 + (x1 - x0) * k; y = y0 + (y1 - y0) * k - math.sin(math.pi * k) * bend; r = 4 + 14 * k
        cr.new_path(); cr.arc(x, y, r * 1.6, 0, 2 * math.pi); cr.set_source_rgba(*col, 0.1 + 0.3 * k); cr.fill()
        cr.new_path(); cr.arc(x, y, r * 0.5, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 0.85, 0.3 + 0.6 * k); cr.fill()
comet('au', 'ru', M.C['au'][3], 120); comet('ca', 'fr', M.C['ca'][3], 90); comet('br', 'ca', M.C['br'][3], 80)
for c in ('ru', 'fr', 'ca'): M.blast(cr, *cent[c], 0.3, 2.6, 5); emoji(cr, '💥', *cent[c], 110, 1)
def outlined(txt, x, y, size, col, maxw, rot=-0.035):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
outlined('5 GIANTS', 540, 190, 190, WHITE, 1000); outlined('ONLY 1 SURVIVES', 540, 350, 120, GOLD, 1000)
pos = [('au', 540, 1330, 140), ('br', 200, 1230, 140), ('ca', 880, 1230, 140), ('fr', 300, 1540, 140), ('ru', 780, 1540, 140)]
for code, x, y, r in pos:
    g = cairo.RadialGradient(x, y, 0, x, y, r * 1.6); g.add_color_stop_rgba(0, *M.C[code][3], 0.5); g.add_color_stop_rgba(1, *M.C[code][3], 0); cr.set_source(g); cr.paint()
for code, x, y, r in sorted(pos, key=lambda p: p[3]):
    ball(cr, code, x, y, r, 'angry', 0, 0.5 if x < 540 else (-0.5 if x > 540 else 0))
emoji(cr, '⚔️', 540, 1090, 130, 1)
cr.save(); cr.translate(540, 1780); cr.rotate(-0.03); rrect(cr, -470, -82, 940, 150, 36); cr.set_source_rgb(0.78, 0.08, 0.1); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8); cr.stroke()
ptext(cr, 'WHO SURVIVES?', 0, 38, fit(cr, 'WHO SURVIVES?', 110, 880), WHITE, 1, sw=12); cr.restore()
s.write_to_png(os.path.join(out, 'cover-9x16.png')); print('ok')
