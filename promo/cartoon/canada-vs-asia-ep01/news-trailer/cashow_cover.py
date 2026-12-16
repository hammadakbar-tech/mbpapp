# 9:16 cover for the "G'DAY GEOBALL" interview trailer: Australia grills a sweating Canada.
# Usage: python3 cashow_cover.py <data_dir> <out.png>
import sys, os, math, cairo
import cashow as M
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE, INK
data, out = sys.argv[1:3]
for c in ('au', 'ca'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
W, H = 1080, 1920
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
cr.set_source_rgb(*M.NAVY); cr.paint()
cr.save(); cr.translate(0, 260); M.skyline(cr, 0.3); cr.restore()           # skyline band in the middle
cr.rectangle(0, 1320, W, 600); g = cairo.LinearGradient(0, 1320, 0, 1920); g.add_color_stop_rgb(0, 0.55, 0.12, 0.2); g.add_color_stop_rgb(1, 0.2, 0.03, 0.08); cr.set_source(g); cr.fill()
# headline
rrect(cr, 60, 120, 960, 120, 30); cr.set_source_rgb(*GOLD[:3]); cr.fill()
ptext(cr, "G'DAY GEOBALL · THE INTERVIEW", 540, 198, fit(cr, "G'DAY GEOBALL · THE INTERVIEW", 56, 900), INK, 1, sw=0, shadow=False)
cr.save(); cr.translate(540, 360); cr.rotate(-0.03); ptext(cr, 'AUSTRALIA', 0, 0, 130, WHITE, 1, sw=22); cr.restore()
cr.save(); cr.translate(540, 480); cr.rotate(-0.03); ptext(cr, 'INTERVIEWS CANADA', 0, 0, fit(cr, 'INTERVIEWS CANADA', 100, 1000), GOLD, 1, sw=18); cr.restore()
# the two balls, big
ball(cr, 'au', 300, 1080, 250, 'angry', 0, 0.5)
ball(cr, 'ca', 800, 1100, 240, 'shock', 0, -0.5)
cr.new_path(); cr.move_to(470, 1230); cr.line_to(560, 1050); cr.set_line_width(14); cr.set_source_rgb(0.15, 0.15, 0.2); cr.stroke()   # microphone
cr.new_path(); cr.arc(575, 1025, 42, 0, 6.3); cr.set_source_rgb(0.3, 0.3, 0.36); cr.fill()
for q, (x, y, r) in enumerate(((640, 860, 30), (980, 900, 26), (700, 960, 20))):                         # sweat
    cr.new_path(); cr.move_to(x, y - r * 1.6); cr.curve_to(x + r, y, x + r * 0.8, y + r, x, y + r); cr.curve_to(x - r * 0.8, y + r, x - r, y, x, y - r * 1.6)
    cr.set_source_rgb(0.55, 0.85, 1); cr.fill()
cr.save(); cr.translate(800, 760); cr.rotate(0.12); rrect(cr, -170, -62, 340, 110, 55); cr.set_source_rgb(1, 1, 1); cr.fill(); ptext(cr, 'SORRY!', 0, 22, 70, (0.89, 0.07, 0.17), 1, sw=0, shadow=False); cr.restore()
# hook
cr.save(); cr.translate(540, 1500); cr.rotate(-0.03); ptext(cr, "IT DIDN'T GO WELL", 0, 0, fit(cr, "IT DIDN'T GO WELL", 100, 980), WHITE, 1, sw=18); cr.restore()
emoji(cr, '😂', 540, 1650, 130, 1)
s.write_to_png(out); print('ok')
