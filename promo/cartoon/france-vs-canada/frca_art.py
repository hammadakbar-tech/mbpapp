# Cover (9:16) and YouTube thumbnail (16:9) for France vs Canada: the Atlantic battlefield.
import sys, os, json, cairo, numpy as np
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE
from quiz import hexc
from canada import rings
data, out = sys.argv[1:3]
F_C, C_C = hexc('#2F6BFF')[:3], hexc('#E8283C')[:3]
for c in ('fr', 'ca'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
TEAM = {'France': F_C, 'Canada': C_C}
feats = json.load(open(os.path.join(data, 'countries_50m.geojson')))['features']
def draw_map(cr, W, H, lon0, lon1, lat0, lat1):
    sx = lambda lon: ((lon + 50 + 180) % 360) - 180
    P = W / (lon1 - lon0); oy = (H - (lat1 - lat0) * P) / 2
    cr.set_source_rgb(0.04, 0.15, 0.34); cr.paint()
    for f in feats:
        col = TEAM.get(f['properties']['NAME'], (0.78, 0.74, 0.6))
        for r in rings(f['geometry']):
            if len(r) < 3: continue
            s_ = np.degrees(np.unwrap(np.radians(sx(np.array([p[0] for p in r], float))))); la = np.array([p[1] for p in r], float)
            if s_.max() < lon0 or s_.min() > lon1: continue
            cr.new_path(); cr.move_to((s_[0] - lon0) * P, oy + (lat1 - la[0]) * P)
            for a, b in zip(s_[1:], la[1:]): cr.line_to((a - lon0) * P, oy + (lat1 - b) * P)
            cr.close_path(); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgba(0.1, 0.1, 0.12, 0.6); cr.set_line_width(1.2); cr.stroke()
    x = (22 - lon0) * P
    for w_, a in ((40, 0.2), (14, 0.5), (5, 1.0)): cr.move_to(x, 0); cr.line_to(x, H); cr.set_source_rgba(1, 0.9, 0.5, a); cr.set_line_width(w_); cr.stroke()
    g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgba(0, *C_C, 0.25); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, *F_C, 0.25); cr.set_source(g); cr.paint()
def outlined(cr, txt, x, y, size, col, maxw, rot=-0.03):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
# 9:16 cover
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
draw_map(cr, W, H, -22, 60, 22, 84)
outlined(cr, 'FRANCE', 540, 240, 200, F_C, 1000); outlined(cr, 'vs', 540, 380, 110, GOLD, 600); outlined(cr, 'CANADA', 540, 540, 200, C_C, 1000)
ball(cr, 'ca', 285, 1420, 220, 'angry', 0, 0.6); ball(cr, 'fr', 795, 1420, 220, 'angry', 0, -0.6)
emoji(cr, '⚔️', 540, 1090, 160, 1)
cr.save(); cr.translate(540, 1780); cr.rotate(-0.03); rrect(cr, -460, -70, 920, 124, 30); cr.set_source_rgb(1, 0.82, 0.2); cr.fill(); outlined(cr, 'THE ATLANTIC IS THE BATTLEFIELD', 0, 30, 60, WHITE, 860, 0); cr.restore()
s.write_to_png(f'{out}/cover-9x16.png')
# 16:9 thumbnail
W, H = 1920, 1080; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
draw_map(cr, W, H, -95, 70, 15, 84)
ball(cr, 'ca', 400, 650, 260, 'angry', 0, 0.6); ball(cr, 'fr', 1520, 650, 260, 'angry', 0, -0.6)
outlined(cr, 'CANADA', 420, 190, 190, C_C, 760); outlined(cr, 'FRANCE', 1500, 190, 190, F_C, 760); outlined(cr, 'VS', 960, 220, 150, GOLD, 300)
emoji(cr, '⚔️', 960, 640, 240, 1)
cr.save(); cr.translate(960, 1000); cr.rotate(-0.02); rrect(cr, -440, -64, 880, 112, 28); cr.set_source_rgb(1, 0.82, 0.2); cr.fill(); outlined(cr, "IT'S A TIE?! YOU DECIDE", 0, 26, 76, WHITE, 820, 0); cr.restore()
s.write_to_png(f'{out}/thumb-16x9.png'); print('ok')
