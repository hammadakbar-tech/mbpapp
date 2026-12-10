# Engaging 9:16 cover for Philippines vs Vietnam Part 2: face-off on a lightning split, yelling balls, no map, no spoiler.
import sys, os, math, random, cairo
data, out = sys.argv[1:3]
sys.argv = ['phvn2.py', 'short', data, out]
import phvn2 as M
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
for c in ('ph', 'vn'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
ph = B.FL['ph']; wf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ph.get_width(), ph.get_height()); c2 = cairo.Context(wf)
c2.translate(0, ph.get_height()); c2.scale(1, -1); c2.set_source_surface(ph, 0, 0); c2.paint(); B.FL['ph'] = wf      # WAR MODE flag: red on top
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s); random.seed(7)
# diagonal split: Vietnam red (top), Philippines blue (bottom), jagged lightning seam
seam = [(-50, 1130), (200, 1010), (330, 1060), (560, 900), (700, 950), (900, 800), (1130, 760)]
for col, top in ((M.N_C, True), (M.A_C, False)):
    cr.new_path(); cr.move_to(*seam[0])
    for p in seam[1:]: cr.line_to(*p)
    if top: cr.line_to(1130, -50); cr.line_to(-50, -50)
    else: cr.line_to(1130, 1970); cr.line_to(-50, 1970)
    cr.close_path(); g = cairo.LinearGradient(0, 0 if top else H, 0, 960); g.add_color_stop_rgb(0, *[c * 0.35 for c in col]); g.add_color_stop_rgb(1, *col); cr.set_source(g); cr.fill()
for j in range(28):                                                      # speed-burst rays from the clash point
    a = j / 28 * 2 * math.pi; cx, cy = 560, 930; cr.new_path(); cr.move_to(cx, cy)
    cr.line_to(cx + 2400 * math.cos(a), cy + 2400 * math.sin(a)); cr.line_to(cx + 2400 * math.cos(a + 0.07), cy + 2400 * math.sin(a + 0.07)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.07); cr.fill()
for wdt, a in ((46, 0.25), (20, 0.6), (8, 1.0)):                        # the lightning seam glows
    cr.new_path(); cr.move_to(*seam[0])
    for p in seam[1:]: cr.line_to(*p)
    cr.set_source_rgba(1, 0.92, 0.5, a); cr.set_line_width(wdt); cr.set_line_join(cairo.LINE_JOIN_MITER); cr.stroke()
M.glow(cr, 560, 930, 360, (1, 0.8, 0.3), 0.75)
for q in range(40):                                                      # sparks
    a = random.uniform(0, 2 * math.pi); d = random.uniform(120, 420); r = random.uniform(4, 11)
    cr.new_path(); cr.arc(560 + math.cos(a) * d, 930 + math.sin(a) * d, r, 0, 2 * math.pi); cr.set_source_rgba(1, 0.9, 0.5, random.uniform(0.5, 1)); cr.fill()
def fighter(code, x, y, r, look, bubble, bx, by, bcol):
    g = cairo.RadialGradient(x, y, 0, x, y, r * 1.5); g.add_color_stop_rgba(0, 0, 0, 0, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0); cr.set_source(g); cr.paint()
    ball(cr, code, x, y, r, 'angry', 0, look); M.bandages(cr, x, y, r, 1); M.draw_mouth(cr, x, y, r, 0.95, 'angry', look)
    cr.save(); cr.translate(bx, by); cr.rotate(-0.06 if bx > 540 else 0.06); cr.select_font_face('Poppins Black'); cr.set_font_size(78); wd = cr.text_extents(bubble).x_advance + 80
    rrect(cr, -wd / 2, -70, wd, 120, 40); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(0, 0, 0); cr.set_line_width(7); cr.stroke()
    ptext(cr, bubble, 0, 18, 78, bcol, 1, sw=0, shadow=False); cr.restore()
fighter('vn', 760, 560, 300, -0.7, 'REVENGE!', 300, 440, M.N_C)
fighter('ph', 320, 1330, 320, 0.7, 'WAR MODE!', 760, 1600, M.A_C)
emoji(cr, '💥', 560, 930, 230, 1); ptext(cr, 'VS', 560, 965, 150, WHITE, 1, sw=18)
emoji(cr, '😤', 990, 270, 110, 1); emoji(cr, '🔥', 90, 1040, 110, 1); emoji(cr, '⚡', 980, 1120, 110, 1)
def outlined(txt, x, y, size, col, maxw, rot=-0.035):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
outlined('PHILIPPINES vs VIETNAM', 540, 110, 84, WHITE, 1000, 0)
cr.save(); cr.translate(250, 210); cr.rotate(-0.12); rrect(cr, -170, -60, 340, 110, 26); cr.set_source_rgb(1, 0.82, 0.2); cr.fill_preserve(); cr.set_source_rgb(0, 0, 0); cr.set_line_width(7); cr.stroke()
ptext(cr, 'PART 2', 0, 28, 78, (0.08, 0.08, 0.12), 1, sw=0, shadow=False); cr.restore()
cr.save(); cr.translate(540, 1810); cr.rotate(-0.025); rrect(cr, -490, -86, 980, 150, 36); cr.set_source_rgb(0.08, 0.08, 0.12); cr.fill_preserve(); cr.set_source_rgb(1, 0.82, 0.2); cr.set_line_width(8); cr.stroke()
ptext(cr, 'WHO WINS THE REMATCH?', 0, 36, fit(cr, 'WHO WINS THE REMATCH?', 96, 910), WHITE, 1, sw=10); cr.restore()
s.write_to_png(os.path.join(out, 'cover-9x16.png')); print('ok')
