# Thumbnails (1280x720) for "Philippines vs Europe, Episode 2: War Mode".
import sys, math, os, cairo
import warballs as B
from warballs import ball
from china import ptext, rrect, INK, WHITE
from quiz import hexc
data, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
EU = ['se', 'ch', 'no', 'be', 'at', 'dk', 'fi', 'cz', 'hu', 'hr']
for c in EU + ['ph']: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
s0 = B.FL['ph']; u = cairo.ImageSurface(cairo.FORMAT_ARGB32, s0.get_width(), s0.get_height()); c = cairo.Context(u); c.translate(0, s0.get_height()); c.scale(1, -1); c.set_source_surface(s0, 0, 0); c.paint(); B.FL['phw'] = u
W, H = 1920, 1080; GOLD = hexc('#FFC233')[:3]; RED = hexc('#E8333F')[:3]
def outlined(cr, txt, x, y, size, fill, sw=None, rot=0.0, maxw=None):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.select_font_face('Poppins ExtraBold'); cr.set_font_size(size); e = cr.text_extents(txt)
    if maxw and e.width > maxw: size *= maxw / e.width; cr.set_font_size(size); e = cr.text_extents(txt)
    sw = sw or size * 0.16; x0 = -e.width / 2 - e.x_bearing
    cr.new_path(); cr.move_to(x0 + size * 0.05, size * 0.07); cr.text_path(txt); cr.set_source_rgba(0, 0, 0, 0.5); cr.set_line_width(sw); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve(); cr.fill()
    cr.new_path(); cr.move_to(x0, 0); cr.text_path(txt); cr.set_source_rgb(0.02, 0.02, 0.05); cr.set_line_width(sw); cr.stroke_preserve(); cr.set_source_rgb(*fill[:3]); cr.fill(); cr.restore()
def rays(cr, cx, cy, col, a, n=28):
    for j in range(n):
        th = j / n * 2 * math.pi; dw = math.pi / n * 0.5
        cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + 2600 * math.cos(th - dw), cy + 2600 * math.sin(th - dw)); cr.line_to(cx + 2600 * math.cos(th + dw), cy + 2600 * math.sin(th + dw)); cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()
from PIL import Image
def save(s, n): s.write_to_png(f'{out}/{n}.f.png'); Image.open(f'{out}/{n}.f.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(f'{out}/{n}.png'); os.remove(f'{out}/{n}.f.png')

# C: curiosity gap: war-mode Philippines, three mystery shadow balls
sh = cairo.ImageSurface(cairo.FORMAT_ARGB32, 64, 64); c2 = cairo.Context(sh); c2.set_source_rgb(0.06, 0.06, 0.09); c2.paint(); B.FL['shadow'] = sh
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
g = cairo.RadialGradient(1300, 560, 100, 1300, 560, 1400); g.add_color_stop_rgb(0, 0.55, 0.05, 0.08); g.add_color_stop_rgb(1, 0.08, 0.01, 0.03); cr.set_source(g); cr.paint()
rays(cr, 1350, 520, (1, 0.3, 0.2), 0.12)
for j, (x, y, r) in enumerate(((1200, 470, 190), (1520, 420, 210), (1780, 520, 170))):
    g2 = cairo.RadialGradient(x, y, r * 0.6, x, y, r * 1.6); g2.add_color_stop_rgba(0, 1, 0.15, 0.1, 0.35); g2.add_color_stop_rgba(1, 1, 0.15, 0.1, 0); cr.set_source(g2); cr.paint()
    ball(cr, 'shadow', x, y, r, 'angry', 0, -0.6)
    outlined(cr, '?', x + r * 0.55, y - r * 0.8, 150, (1, 0.82, 0.2), sw=22, rot=0.15 * (j - 1))
ball(cr, 'phw', 520, 640, 330, 'shock', 0, 0.7)
for q, (x, y, r_) in enumerate(((790, 380, 34), (840, 470, 26), (300, 400, 30))):            # sweat drops
    cr.new_path(); cr.move_to(x, y - r_ * 1.6); cr.curve_to(x + r_, y, x + r_ * 0.8, y + r_, x, y + r_); cr.curve_to(x - r_ * 0.8, y + r_, x - r_, y, x, y - r_ * 1.6); cr.set_source_rgb(0.55, 0.85, 1); cr.fill()
outlined(cr, 'WAR MODE… LOST?!', 960, 170, 150, (1, 1, 1), sw=26, rot=-0.03, maxw=1780)
cr.save(); cr.translate(1450, 950); cr.rotate(-0.03); rrect(cr, -400, -85, 800, 140, 30); cr.set_source_rgb(1, 0.82, 0.2); cr.fill_preserve(); cr.set_source_rgb(0.02, 0.02, 0.05); cr.set_line_width(8); cr.stroke()
outlined(cr, 'WHO BEAT ME?', 0, 38, 100, (1, 1, 1), sw=18); cr.restore()
save(s, 'thumb-C-who-beat-me')
print('ok')
