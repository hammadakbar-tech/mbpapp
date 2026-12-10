# Community-post images asking "Should we do Pakistan vs India?": 1080x1080 (feed) and 1080x1920 (9:16).
# Usage: python3 pkin_community.py <data_dir> <out_dir>
import sys, os, math, cairo
import warballs as B
from warballs import ball
from china import ptext, rrect, fit, emoji, GOLD, WHITE, INK
from quiz import hexc
data, out = sys.argv[1:3]
for c in ('pk', 'in'): B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(data, 'flags', c + '.png'))
GRN, ORG = hexc('#1E9E4F')[:3], hexc('#F2852A')[:3]

def outlined(cr, txt, x, y, size, fill, rot=0.0, maxw=1000):
    cr.save(); cr.translate(x, y); cr.rotate(rot); ptext(cr, txt, 0, 0, fit(cr, txt, size, maxw), fill, 1, sw=size * 0.16); cr.restore()

def draw(W, H, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
    # split diagonal background, green vs orange, with rays from the centre
    cr.new_path(); cr.move_to(0, 0); cr.line_to(W * 0.62, 0); cr.line_to(W * 0.38, H); cr.line_to(0, H); cr.close_path(); cr.set_source_rgb(*GRN); cr.fill()
    cr.new_path(); cr.move_to(W * 0.62, 0); cr.line_to(W, 0); cr.line_to(W, H); cr.line_to(W * 0.38, H); cr.close_path(); cr.set_source_rgb(*ORG); cr.fill()
    cx, cy = W / 2, H * 0.55
    for j in range(32):
        a = j / 32 * 2 * math.pi; cr.new_path(); cr.move_to(cx, cy); cr.line_to(cx + 2400 * math.cos(a), cy + 2400 * math.sin(a)); cr.line_to(cx + 2400 * math.cos(a + 0.09), cy + 2400 * math.sin(a + 0.09)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.1); cr.fill()
    cr.new_path(); cr.move_to(W * 0.62 - 14, 0); cr.line_to(W * 0.62 + 14, 0); cr.line_to(W * 0.38 + 14, H); cr.line_to(W * 0.38 - 14, H); cr.close_path(); cr.set_source_rgb(1, 1, 1); cr.fill()
    g = cairo.RadialGradient(cx, cy, H * 0.25, cx, cy, H * 0.8); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45); cr.set_source(g); cr.paint()
    tall = H > W
    # headline
    rrect(cr, 60, 50 if not tall else 150, W - 120, 120, 30); cr.set_source_rgb(0.05, 0.05, 0.12); cr.fill()
    ptext(cr, 'COMMUNITY VOTE 🗳️'.replace(' 🗳️', ''), W / 2, (130 if not tall else 230), 64, GOLD, 1, sw=0, shadow=False)
    y0 = 260 if not tall else 420
    outlined(cr, 'SHOULD WE DO', W / 2, y0, 96, WHITE, -0.03)
    # balls
    by = (H * 0.6) if not tall else (H * 0.5); r = 185 if not tall else 195
    ball(cr, 'pk', W * 0.27, by, r, 'angry', 0, 0.6); ball(cr, 'in', W * 0.73, by, r, 'angry', 0, -0.6)
    emoji(cr, '⚡', W / 2, by - 10, 150, 1, rot=0.2)
    cr.new_path(); cr.arc(W / 2, by + r * 0.55, 80, 0, 2 * math.pi); cr.set_source_rgb(0.05, 0.05, 0.12); cr.fill(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(7); cr.stroke(); ptext(cr, 'VS', W / 2, by + r * 0.55 + 28, 80, GOLD, 1, sw=0, shadow=False)
    ny = by - r - 50
    outlined(cr, 'PAKISTAN', W * 0.27, ny, 74, WHITE, -0.03, 470); outlined(cr, 'INDIA', W * 0.73, ny, 84, WHITE, -0.03, 470)
    # the question + vote buttons
    qy = by + r + (110 if not tall else 130)
    outlined(cr, '???', W / 2, qy, 120 if not tall else 160, GOLD, -0.03)
    if tall:
        for j, (lab, col, em) in enumerate((('YES!', (0.15, 0.7, 0.35), '🔥'), ('NO', (0.85, 0.2, 0.25), '🙅'))):
            x = W * (0.29 + 0.42 * j); y = qy + 230
            rrect(cr, x - 190, y - 80, 380, 150, 40); cr.set_source_rgb(*col); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(6); cr.stroke()
            ptext(cr, lab, x + 30, y + 26, 84, WHITE, 1, sw=0, shadow=False); emoji(cr, em, x - 110, y - 4, 80, 1)
        ptext(cr, 'VOTE IN THE POLL 👇'.replace(' 👇', ''), W / 2, qy + 410, 64, WHITE, 1, sw=10)
        emoji(cr, '👇', W / 2, qy + 520, 100, 1)
    s.write_to_png(path)

draw(1080, 1080, os.path.join(out, 'community-pakistan-vs-india-1x1.png'))
draw(1080, 1920, os.path.join(out, 'community-pakistan-vs-india-9x16.png'))
print('ok')
