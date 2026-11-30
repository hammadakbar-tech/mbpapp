# =================== Pakistan vs India: high-quality backgrounds + engagement layer ===================
import random as _rnd
_R = _rnd.Random(7)
_CROWD = [(_R.uniform(-40, 1120), _R.uniform(0, 1), _R.uniform(0.7, 1.3), _R.random()) for _ in range(260)]
_STARS = [(_R.uniform(0, 1080), _R.uniform(0, 900), _R.uniform(0.8, 2.6), _R.random() * 6.28) for _ in range(140)]
_CLOUDS = [(_R.uniform(0, 1400), _R.uniform(250, 700), _R.uniform(0.7, 1.4)) for _ in range(6)]

def vignette(cr, a=0.55):
    g = cairo.RadialGradient(540, 960, 500, 540, 960, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); cr.set_source(g); cr.paint()

def glow(cr, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); cr.set_source(g); cr.paint()

def arena(cr, t, tint=None):
    """Night cricket stadium: deep sky, twinkling stars, sweeping floodlights, a crowd waving green/orange phone lights."""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.02, 0.03, 0.1); g.add_color_stop_rgb(0.5, 0.06, 0.06, 0.2); g.add_color_stop_rgb(1, 0.03, 0.02, 0.08); cr.set_source(g); cr.paint()
    for x, y, s, ph in _STARS: cr.new_path(); cr.arc(x, y, s, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * 2.2 + ph))); cr.fill()
    glow(cr, 0, 1150, 900, tint or PH_C, 0.38); glow(cr, W, 1150, 900, tint or VN_C, 0.38)
    for j, (bx, sgn) in enumerate(((-60, 1), (1140, -1))):          # floodlight towers + sweeping beams
        a = sgn * (0.55 + 0.18 * math.sin(t * 0.9 + j * 2))
        cr.save(); cr.translate(bx, 300); cr.rotate(a)
        bg = cairo.LinearGradient(0, 0, 0, 1700); bg.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.42); bg.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
        cr.new_path(); cr.move_to(-30, 0); cr.line_to(30, 0); cr.line_to(260, 1700); cr.line_to(-260, 1700); cr.close_path(); cr.set_source(bg); cr.fill(); cr.restore()
        for q in range(6): cr.new_path(); cr.arc(bx + sgn * (40 + q % 3 * 26), 280 + q // 3 * 26, 11, 0, 6.283); cr.set_source_rgba(1, 1, 0.9, 0.95); cr.fill()
        glow(cr, bx + sgn * 66, 292, 160, (1, 0.95, 0.8), 0.5)
    # crowd stands (two tiers) with phone lights
    for tier, (y0, sc, dark) in enumerate(((1330, 0.8, 0.09), (1470, 1.0, 0.05))):
        cr.rectangle(0, y0 - 10, W, 600); cr.set_source_rgb(dark, dark, dark + 0.05); cr.fill()
        for x, u, s, ph in _CROWD[tier::2]:
            hx = x; hy = y0 + 20 + u * 60 + 8 * abs(math.sin(t * 3 + ph * 10)) * (1 if ph > 0.5 else 0)
            cr.new_path(); cr.arc(hx, hy, 15 * s * sc, 0, 6.283); cr.set_source_rgb(0.12, 0.1, 0.16); cr.fill()
            if ph > 0.45:
                col = PH_C if x < 540 else VN_C; fl = 0.5 + 0.5 * math.sin(t * 5 + ph * 30)
                glow(cr, hx + 6, hy - 26 * sc, 26, col, 0.35 * fl); cr.new_path(); cr.arc(hx + 6, hy - 26 * sc, 6 * sc, 0, 6.283); cr.set_source_rgba(*col, 0.6 + 0.4 * fl); cr.fill()
    vignette(cr, 0.5)

def _sky(cr, top, mid, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(0.5, *mid); g.add_color_stop_rgb(1, *bot); cr.set_source(g); cr.paint()

def set_pakistan(cr, t, zoom=1.0):
    _sky(cr, (0.98, 0.55, 0.35), (1.0, 0.8, 0.55), (0.25, 0.45, 0.3))
    glow(cr, 760, 700, 520, (1, 0.85, 0.5), 0.75); cr.new_path(); cr.arc(760, 700, 120, 0, 6.283); cr.set_source_rgba(1, 0.96, 0.82, 0.95); cr.fill()
    for x0, y, s in _CLOUDS:                                         # drifting clouds
        x = (x0 + t * 25 * s) % 1500 - 200
        for dx, dy, r in ((0, 0, 60), (55, -20, 70), (115, 0, 55), (60, 15, 60)): cr.new_path(); cr.arc(x + dx * s, y + dy * s, r * s, 0, 6.283); cr.set_source_rgba(1, 0.92, 0.85, 0.55); cr.fill()
    for layer, (base, col, amp, snow, drift) in enumerate(((1060, (0.55, 0.5, 0.62), 470, True, 6), (1180, (0.36, 0.38, 0.46), 360, True, 12), (1290, (0.2, 0.36, 0.24), 220, False, 20))):
        cr.new_path(); cr.move_to(-100, H)
        pts = []
        for k in range(14):
            x = -100 + k * 100 + (t * drift) % 100 - 50; y = base - amp * (0.55 + 0.45 * math.sin(k * 1.9 + layer * 2.3)) * (1 if k % 2 else 0.6)
            pts.append((x, y)); cr.line_to(x, y)
        cr.line_to(1400, H); cr.close_path(); cr.set_source_rgb(*col); cr.fill()
        if snow:
            for x, y in pts:
                if y < base - amp * 0.6: cr.new_path(); cr.move_to(x - 45, y + 55); cr.line_to(x, y); cr.line_to(x + 45, y + 55); cr.line_to(x + 15, y + 40); cr.line_to(x - 10, y + 58); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.92); cr.fill()
    # Badshahi Mosque silhouette
    bx, by = 300, 1330; cr.set_source_rgb(0.55, 0.22, 0.2)
    cr.rectangle(bx - 220, by - 120, 440, 120); cr.fill()
    for dx, r in ((-130, 55), (0, 85), (130, 55)): cr.new_path(); cr.arc(bx + dx, by - 120, r, math.pi, 2 * math.pi); cr.fill(); cr.rectangle(bx + dx - 4, by - 120 - r - 30, 8, 32); cr.fill()
    for dx in (-240, 240): cr.rectangle(bx + dx - 14, by - 330, 28, 330); cr.fill(); cr.new_path(); cr.arc(bx + dx, by - 330, 22, math.pi, 2 * math.pi); cr.fill()
    cr.rectangle(-200, by, 1500, 800); g = cairo.LinearGradient(0, by, 0, H); g.add_color_stop_rgb(0, 0.22, 0.55, 0.28); g.add_color_stop_rgb(1, 0.1, 0.3, 0.15); cr.set_source(g); cr.fill()
    for q in range(7):                                               # birds
        x = (q * 170 + t * 60) % 1300 - 100; y = 420 + q * 22 + 10 * math.sin(t * 3 + q); f = 10 * math.sin(t * 9 + q)
        cr.new_path(); cr.move_to(x - 18, y - f); cr.line_to(x, y); cr.line_to(x + 18, y - f); cr.set_source_rgba(0.2, 0.15, 0.2, 0.8); cr.set_line_width(4); cr.stroke()
    vignette(cr, 0.4)

def set_india(cr, t, zoom=1.0):
    _sky(cr, (0.98, 0.45, 0.2), (1.0, 0.75, 0.4), (0.55, 0.3, 0.2))
    glow(cr, 300, 760, 560, (1, 0.8, 0.4), 0.7); cr.new_path(); cr.arc(300, 760, 130, 0, 6.283); cr.set_source_rgba(1, 0.95, 0.75, 0.95); cr.fill()
    for j in range(14):                                              # rotating sun rays
        a = j / 14 * 6.283 + t * 0.08; cr.new_path(); cr.move_to(300, 760); cr.line_to(300 + 1600 * math.cos(a), 760 + 1600 * math.sin(a)); cr.line_to(300 + 1600 * math.cos(a + 0.08), 760 + 1600 * math.sin(a + 0.08)); cr.close_path(); cr.set_source_rgba(1, 0.95, 0.7, 0.08); cr.fill()
    for q, (kx, ky, col) in enumerate(((180, 400, (0.95, 0.2, 0.3)), (520, 330, (0.2, 0.6, 0.95)), (880, 450, (0.3, 0.8, 0.3)), (700, 250, (1, 0.8, 0.1)))):   # kites
        x = kx + 30 * math.sin(t * 1.3 + q); y = ky + 20 * math.sin(t * 1.7 + q * 2)
        cr.save(); cr.translate(x, y); cr.rotate(0.6 + 0.15 * math.sin(t * 2 + q)); cr.new_path(); cr.move_to(0, -45); cr.line_to(35, 0); cr.line_to(0, 45); cr.line_to(-35, 0); cr.close_path(); cr.set_source_rgb(*col); cr.fill(); cr.restore()
        cr.new_path(); cr.move_to(x, y + 40); cr.curve_to(x + 30, y + 200, x - 40, y + 400, x + 20 * math.sin(t + q), y + 700); cr.set_source_rgba(1, 1, 1, 0.4); cr.set_line_width(2); cr.stroke()
    x0, base = 760, 1320                                             # Taj silhouette with warm light
    cr.set_source_rgb(1, 0.95, 0.88); cr.rectangle(x0 - 210, base - 260, 420, 260); cr.fill()
    cr.new_path(); cr.move_to(x0 - 130, base - 260); cr.curve_to(x0 - 190, base - 480, x0 - 20, base - 520, x0, base - 600); cr.curve_to(x0 + 20, base - 520, x0 + 190, base - 480, x0 + 130, base - 260); cr.close_path(); cr.fill()
    for dx in (-290, 290): cr.rectangle(x0 + dx - 18, base - 480, 36, 480); cr.fill(); cr.new_path(); cr.arc(x0 + dx, base - 480, 26, math.pi, 2 * math.pi); cr.fill()
    cr.rectangle(x0 - 60, base - 160, 120, 160); cr.set_source_rgb(0.85, 0.72, 0.62); cr.fill()
    cr.rectangle(-200, base, 1500, 800); g = cairo.LinearGradient(0, base, 0, H); g.add_color_stop_rgb(0, 0.75, 0.45, 0.3); g.add_color_stop_rgb(1, 0.4, 0.2, 0.15); cr.set_source(g); cr.fill()
    cr.rectangle(x0 - 180, base + 20, 360, 300); cr.set_source_rgba(0.5, 0.75, 0.95, 0.35); cr.fill()   # reflecting pool
    for j in range(12):                                              # diyas
        x = 60 + j * 90; y = base + 140 + (j % 2) * 40; glow(cr, x, y - 10, 60, (1, 0.7, 0.2), 0.5 + 0.2 * math.sin(t * 8 + j))
        cr.new_path(); cr.arc(x, y, 16, 0, math.pi); cr.set_source_rgb(0.75, 0.35, 0.15); cr.fill()
        cr.new_path(); cr.move_to(x, y - 26 - 3 * math.sin(t * 12 + j)); cr.curve_to(x + 8, y - 12, x + 6, y - 2, x, y - 2); cr.curve_to(x - 6, y - 2, x - 8, y - 12, x, y - 26); cr.set_source_rgb(1, 0.8, 0.2); cr.fill()
    for row in range(2):                                             # marigold garlands across the top
        for j in range(30):
            x = j * 38; y = 120 + row * 40 + 60 * math.sin(math.pi * x / 1080)
            cr.new_path(); cr.arc(x, y, 13, 0, 6.283); cr.set_source_rgb(1, 0.55 + 0.25 * ((j + row) % 2), 0.05); cr.fill()
    vignette(cr, 0.4)

def bars2(cr, t, title, sub, vals, kfun, fmt):
    """Glossy bars on the stadium; numbers count up as the bar grows; a flash ring when the bar lands."""
    arena(cr, t); label(cr, title, 540, 600, 72, WHITE); ptext(cr, sub, 540, 680, 30, WHITE, 0.75, fam='Poppins ExtraBold', sw=5)
    vmax = max(v for _, v in vals)
    for j, (n, v) in enumerate(vals):
        k = kfun(n); x = 330 + j * 420
        if k <= 0: ball(cr, n, x, 1290, 62, 'happy', 0, 0); continue
        hh = max(12, 290 * v / vmax * k); col = col_of(n)
        glow(cr, x, 1200 - hh / 2, 260, col, 0.25 * k)
        g = cairo.LinearGradient(x - 120, 0, x + 120, 0); g.add_color_stop_rgb(0, *[c * 0.75 for c in col]); g.add_color_stop_rgb(0.45, *[min(1, c * 1.25) for c in col]); g.add_color_stop_rgb(1, *[c * 0.7 for c in col])
        rrect(cr, x - 120, 1200 - hh, 240, hh, 22); cr.set_source(g); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()
        rrect(cr, x - 100, 1200 - hh + 10, 40, max(0, hh - 20), 14); cr.set_source_rgba(1, 1, 1, 0.22); cr.fill()
        shown = v * min(1, k) if isinstance(v, (int, float)) and v > 0 else v
        if isinstance(v, int) and v < 1000: shown = round(shown)
        ptext(cr, fmt(shown) if k < 0.999 else fmt(v), x, 1200 - hh - 28, 64, WHITE, clamp(k * 2), sw=8)
        if 0.98 < k:                                                  # landing ring
            pass
        ball(cr, n, x, 1290, 62, 'happy', 0, 0)

_hud_base = hud
def hud(cr, t):
    _hud_base(cr, t)
    a = ease_out(prog(t, bt('title')['end'] - 0.4, bt('title')['end']))
    if a <= 0: return
    sn, ss = score_at(t); target = (ss - sn) / 8.0                  # tug-of-war rope: shifts toward the team that's ahead
    off = 220 * target; y = 360
    cr.save(); cr.rectangle(60, y - 4, 960, 8); cr.set_source_rgba(1, 1, 1, 0.25 * a); cr.fill()
    for q in range(24): x = 60 + q * 40; cr.new_path(); cr.move_to(x, y - 6); cr.line_to(x + 20, y + 6); cr.set_source_rgba(0.85, 0.7, 0.45, a); cr.set_line_width(5); cr.stroke()
    cr.new_path(); cr.arc(540 + off, y, 14, 0, 6.283); cr.set_source_rgba(*GOLD[:3], a); cr.fill(); cr.restore()

_verdict_base = verdict
def verdict(cr, t, i):
    tv = tv_of(i)
    if t >= tv:                                                       # confetti burst in the winner's colour
        col = PH_C if RD[i][1] == 'A' else VN_C; dt = t - tv
        if dt < 1.6:
            r = _rnd.Random(i * 31)
            for q in range(70):
                a = r.uniform(0, 6.283); sp = r.uniform(400, 1100); x = 540 + math.cos(a) * sp * dt; y = 1000 + math.sin(a) * sp * dt + 900 * dt * dt
                c = col if q % 3 else (1, 1, 1) if q % 2 else GOLD[:3]
                cr.save(); cr.translate(x, y); cr.rotate(dt * 10 + q); cr.rectangle(-9, -5, 18, 10); cr.set_source_rgba(*c, 1 - dt / 1.6); cr.fill(); cr.restore()
    _verdict_base(cr, t, i)
