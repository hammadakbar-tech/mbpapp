# Cover (9:16) and YouTube thumbnail (16:9) for Asia vs North America: the map battlefield.
import sys, os, math, json, cairo, numpy as np
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE, INK
from quiz import hexc
from canada import rings
data, out = sys.argv[1:3]
A_C, N_C = hexc('#FF5A36')[:3], hexc('#3A86FF')[:3]
ASIA, NAM = ['ph', 'jp', 'in', 'kr', 'id', 'vn'], ['us', 'ca', 'mx', 'cu', 'jm', 'pa']
for c in ASIA + NAM: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
NAMES = {'Philippines': 'A', 'Japan': 'A', 'India': 'A', 'South Korea': 'A', 'Indonesia': 'A', 'Vietnam': 'A', 'United States of America': 'N', 'Canada': 'N', 'Mexico': 'N', 'Cuba': 'N', 'Jamaica': 'N', 'Panama': 'N'}
feats = json.load(open(os.path.join(data, 'countries_50m.geojson')))['features']
def draw_map(cr, W, H, lon0, lon1, lat0, lat1):
    sx = lambda lon: ((lon - 150 + 180) % 360) - 180
    P = W / (lon1 - lon0); oy = (H - (lat1 - lat0) * P) / 2
    cr.set_source_rgb(0.04, 0.15, 0.34); cr.paint()
    for f in feats:
        tm = NAMES.get(f['properties']['NAME']); col = A_C if tm == 'A' else N_C if tm == 'N' else (0.78, 0.74, 0.6)
        for r in rings(f['geometry']):
            if len(r) < 3: continue
            s_ = np.degrees(np.unwrap(np.radians(sx(np.array([p[0] for p in r], float))))); la = np.array([p[1] for p in r], float)
            for off in (-360, 0, 360):
                if s_.max() + off < lon0 or s_.min() + off > lon1: continue
                cr.new_path(); cr.move_to((s_[0] + off - lon0) * P, oy + (lat1 - la[0]) * P)
                for a, b in zip(s_[1:], la[1:]): cr.line_to((a + off - lon0) * P, oy + (lat1 - b) * P)
                cr.close_path(); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgba(0.1, 0.1, 0.12, 0.6); cr.set_line_width(1.2); cr.stroke()
    x = (22 - lon0) * P
    for w_, a in ((40, 0.2), (14, 0.5), (5, 1.0)): cr.move_to(x, 0); cr.line_to(x, H); cr.set_source_rgba(1, 0.9, 0.5, a); cr.set_line_width(w_); cr.stroke()
    g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgba(0, *A_C, 0.25); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, *N_C, 0.25); cr.set_source(g); cr.paint()
def outlined(cr, txt, x, y, size, col, maxw, rot=-0.03):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), col, 1, sw=size * 0.17); cr.restore()
# 9:16 cover
W, H = 1080, 1920; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
draw_map(cr, W, H, -95, 75, -40, 90)
outlined(cr, 'ASIA', 540, 230, 190, A_C, 1000); outlined(cr, 'vs', 540, 360, 110, GOLD, 600); outlined(cr, 'NORTH AMERICA', 540, 500, 130, N_C, 1020)
for j, c in enumerate(ASIA[:4]): ball(cr, c, 150 + (j % 2) * 190, 1300 + (j // 2) * 200, 95, 'angry', 0, 0.6)
for j, c in enumerate(NAM[:4]): ball(cr, c, 740 + (j % 2) * 190, 1300 + (j // 2) * 200, 95, 'angry', 0, -0.6)
emoji(cr, '⚔️', 540, 1400, 150, 1)
cr.save(); cr.translate(540, 1780); cr.rotate(-0.03); rrect(cr, -440, -70, 880, 124, 30); cr.set_source_rgb(1, 0.82, 0.2); cr.fill(); outlined(cr, 'THE WORLD IS THE BATTLEFIELD', 0, 30, 60, WHITE, 820, 0); cr.restore()
s.write_to_png(f'{out}/cover-9x16.png')
# 16:9 thumbnail
W, H = 1920, 1080; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
draw_map(cr, W, H, -110, 170, -30, 85)
for j, c in enumerate(ASIA): ball(cr, c, 170 + (j % 3) * 200, 640 + (j // 3) * 210, 100, 'angry', 0, 0.6)
for j, c in enumerate(NAM): ball(cr, c, 1350 + (j % 3) * 200, 640 + (j // 3) * 210, 100, 'angry', 0, -0.6)
outlined(cr, 'ASIA', 420, 230, 200, A_C, 700); outlined(cr, 'N. AMERICA', 1500, 230, 160, N_C, 760); outlined(cr, 'VS', 960, 260, 150, GOLD, 300)
emoji(cr, '⚔️', 960, 720, 220, 1)
cr.save(); cr.translate(960, 1000); cr.rotate(-0.02); rrect(cr, -470, -64, 940, 112, 28); cr.set_source_rgb(1, 0.82, 0.2); cr.fill(); outlined(cr, '6 vs 6 · WHO WINS?', 0, 26, 76, WHITE, 880, 0); cr.restore()
s.write_to_png(f'{out}/thumb-16x9.png'); print('ok')
