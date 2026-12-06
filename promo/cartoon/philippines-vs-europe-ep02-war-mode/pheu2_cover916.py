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
W, H = 1080, 1920; GOLD = hexc('#FFC233')[:3]; RED = hexc('#E8333F')[:3]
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

# 9:16 cover for the vertical full episode (TikTok / Facebook)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
cr.rectangle(0, 0, W, 960); cr.set_source_rgb(0.72, 0.06, 0.1); cr.fill(); cr.rectangle(0, 960, W, 960); cr.set_source_rgb(0.1, 0.08, 0.28); cr.fill()
cr.save(); cr.rectangle(0, 0, W, 960); cr.clip(); rays(cr, 540, 600, (1, 0.6, 0.2), 0.18); cr.restore()
cr.save(); cr.rectangle(0, 960, W, 960); cr.clip(); rays(cr, 540, 1400, (0.6, 0.7, 1), 0.12); cr.restore()
cr.new_path(); cr.move_to(0, 920); cr.line_to(W, 860); cr.line_to(W, 1000); cr.line_to(0, 1060); cr.close_path(); cr.set_source_rgb(1, 0.82, 0.2); cr.fill()
outlined(cr, 'WAR MODE', 540, 200, 150, (1, 1, 1), sw=26, rot=-0.04)
ball(cr, 'phw', 540, 600, 270, 'angry', 0, 0)
cr.new_path(); cr.arc(540, 960, 105, 0, 2 * math.pi); cr.set_source_rgb(0.05, 0.05, 0.12); cr.fill(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(8); cr.stroke(); outlined(cr, 'VS', 540, 1000, 105, GOLD, sw=18)
pos = [(140, 1190), (340, 1165), (540, 1190), (740, 1165), (940, 1190), (240, 1375), (440, 1355), (640, 1375), (840, 1355), (540, 1525)]
for c_, (x, y) in zip(EU, pos): ball(cr, c_, x, y, 90, 'shock', 0, 0)
outlined(cr, 'vs EUROPE', 540, 1720, 140, GOLD, sw=26, rot=-0.03)
cr.save(); cr.translate(540, 1850); cr.rotate(-0.03); rrect(cr, -250, -62, 500, 110, 28); cr.set_source_rgb(*RED); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(7); cr.stroke(); outlined(cr, 'EPISODE 2', 0, 30, 76, (1, 1, 1), sw=14); cr.restore()
s.write_to_png(f'{out}/cover-9x16.png'); print('ok')
