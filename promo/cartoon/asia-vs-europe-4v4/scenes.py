# High-quality procedural backgrounds for 9:16 battles (1080x1920 canvas, drawn by callers at any scale).
# Every scene: layered parallax (px = horizontal camera pan in pixels), soft light, moving details. No maps.
import math, random, cairo

W, H = 1080, 1920

def lg(cr, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops: g.add_color_stop_rgba(o, *(c if len(c) == 4 else (*c, 1)))
    return g
def rg(cr, x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, c in stops: g.add_color_stop_rgba(o, *(c if len(c) == 4 else (*c, 1)))
    return g
def fill(cr, src): cr.set_source(src) if isinstance(src, cairo.Pattern) else cr.set_source_rgba(*(src if len(src) == 4 else (*src, 1)))
def rect(cr, x, y, w, h, src): cr.new_path(); cr.rectangle(x, y, w, h); fill(cr, src); cr.fill()
def circ(cr, x, y, r, src): cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); fill(cr, src); cr.fill()
def poly(cr, pts, src):
    cr.new_path(); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    cr.close_path(); fill(cr, src); cr.fill()
def glow(cr, x, y, r, col, a):
    cr.set_source(rg(cr, x, y, 0, r, ((0, (*col, a)), (1, (*col, 0))))); cr.paint()
def rays(cr, x, y, t, col, n=14, a=0.08, spin=0.03):
    for j in range(n):
        ang = j / n * 2 * math.pi + t * spin; w = 0.05 + 0.03 * math.sin(j * 1.7)
        cr.new_path(); cr.move_to(x, y); cr.line_to(x + 3000 * math.cos(ang), y + 3000 * math.sin(ang)); cr.line_to(x + 3000 * math.cos(ang + w), y + 3000 * math.sin(ang + w)); cr.close_path()
        cr.set_source_rgba(*col, a * (0.6 + 0.4 * math.sin(t * 0.7 + j))); cr.fill()
def ridge(cr, y, amp, seed, px, depth, col, step=40, freq=0.004):
    """A rolling silhouette (hills, waves of land) from y with given amplitude."""
    cr.new_path(); cr.move_to(-200, H + 50); off = px * depth
    for x in range(-200, W + 240, step):
        xx = x + off; h = amp * (0.55 * math.sin(xx * freq + seed) + 0.3 * math.sin(xx * freq * 2.7 + seed * 2) + 0.15 * math.sin(xx * freq * 6.1 + seed * 3))
        cr.line_to(x, y - h)
    cr.line_to(W + 240, H + 50); cr.close_path(); fill(cr, col); cr.fill()
def palm(cr, x, y, s, lean, t, col=(0.05, 0.08, 0.08)):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.move_to(-6, 0); cr.curve_to(-6 + lean * 0.3, -90, lean * 0.7, -180, lean, -250); cr.line_to(lean + 8, -250); cr.curve_to(lean * 0.7 + 10, -180, 10 + lean * 0.3, -90, 8, 0); cr.close_path(); fill(cr, col); cr.fill()
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.48 + 0.06 * math.sin(t * 1.5 + k); L = 120 + 20 * (k % 2)
        cr.new_path(); cr.move_to(lean + 4, -250)
        cr.curve_to(lean + 4 + math.cos(a) * L * 0.5, -250 + math.sin(a) * L * 0.5 - 30, lean + 4 + math.cos(a) * L, -250 + math.sin(a) * L + 10, lean + 4 + math.cos(a) * L * 1.05, -250 + math.sin(a) * L + 40)
        cr.set_source_rgba(*col, 1); cr.set_line_width(14); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
    cr.restore()
def stars(cr, t, n, seed, ymax, a=0.8):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(1, 2.6); tw = 0.5 + 0.5 * math.sin(t * rnd.uniform(1, 3) + rnd.uniform(0, 6))
        circ(cr, x, y, r, (1, 1, 1, a * tw))
def bokeh(cr, t, n, seed, cols, y0, y1, rmin=10, rmax=40, a=0.25, drift=8):
    rnd = random.Random(seed)
    for _ in range(n):
        x = (rnd.uniform(0, W) + t * drift * rnd.uniform(0.3, 1)) % (W + 100) - 50; y = rnd.uniform(y0, y1); r = rnd.uniform(rmin, rmax); c = rnd.choice(cols)
        circ(cr, x, y, r, rg(cr, x, y, 0, r, ((0, (*c, a)), (0.7, (*c, a * 0.6)), (1, (*c, 0)))))

# ---------------- 1. ISLANDS: Santorini cliffs at sunset vs tropical palm islands ----------------
def islands(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, 1150, ((0, (0.16, 0.1, 0.32)), (0.45, (0.85, 0.35, 0.35)), (0.8, (1, 0.62, 0.3)), (1, (1, 0.82, 0.5)))))
    sx, sy = 560 + px * 0.05, 900; rays(cr, sx, sy, t, (1, 0.85, 0.6), 16, 0.06)
    glow(cr, sx, sy, 700, (1, 0.7, 0.35), 0.55); circ(cr, sx, sy, 120, rg(cr, sx, sy, 0, 120, ((0, (1, 0.98, 0.85)), (1, (1, 0.8, 0.45)))))
    for k in range(5):                                                          # thin sunset clouds
        y = 520 + k * 70; x0 = ((k * 230 + t * (6 + k * 2) + px * 0.1) % 1600) - 400
        for j in range(4): circ(cr, x0 + j * 90, y + 8 * math.sin(j + k), 50 + 10 * j, (1, 0.75, 0.65, 0.18))
    rect(cr, 0, 1000, W, H - 1000, lg(cr, 0, 1000, 0, H, ((0, (0.95, 0.55, 0.35)), (0.18, (0.35, 0.3, 0.55)), (1, (0.05, 0.12, 0.3)))))
    for j in range(40):                                                         # sun glitter on the water
        y = 1010 + j * 14; w = 220 * (1 - j / 45) + 40 * math.sin(t * 3 + j)
        cr.new_path(); cr.move_to(sx - w / 2 + 20 * math.sin(t * 2 + j * 0.7), y); cr.line_to(sx + w / 2, y); cr.set_source_rgba(1, 0.85, 0.6, 0.45 * (1 - j / 40)); cr.set_line_width(3); cr.stroke()
    ridge(cr, 1000, 40, 1.0, px, 0.2, (0.42, 0.24, 0.35), 30, 0.01)            # far islands on the horizon
    # Santorini cliff (left): dark volcanic cliff with white cube houses and blue domes
    ox = px * 0.45
    poly(cr, [(-100 + ox, 1700), (-100 + ox, 860), (60 + ox, 820), (230 + ox, 880), (360 + ox, 1000), (430 + ox, 1180), (470 + ox, 1700)], lg(cr, 0, 820, 0, 1700, ((0, (0.38, 0.22, 0.24)), (1, (0.14, 0.08, 0.12)))))
    rnd = random.Random(3)
    for j in range(26):
        x = ox - 60 + rnd.uniform(0, 380); y = 830 + (x - ox + 60) * 0.32 + rnd.uniform(-10, 60); w = rnd.uniform(34, 60); h = rnd.uniform(26, 44)
        rect(cr, x, y, w, h, (1, 0.95, 0.9)); rect(cr, x, y + h * 0.6, w, h * 0.4, (0.85, 0.78, 0.82))
        if j % 4 == 0: cr.new_path(); cr.arc(x + w / 2, y, w * 0.42, math.pi, 2 * math.pi); fill(cr, (0.1, 0.35, 0.85)); cr.fill()
        if j % 3 == 0: rect(cr, x + w * 0.3, y + h * 0.35, 8, 10, (0.2, 0.3, 0.6))
    # tropical islands (right) with palms
    ox = px * 0.55
    for x0, y0, wd in ((720, 1070, 260), (930, 1110, 300)):
        cr.new_path(); cr.move_to(x0 + ox - wd / 2, y0 + 10); cr.curve_to(x0 + ox - wd / 4, y0 - 70, x0 + ox + wd / 4, y0 - 80, x0 + ox + wd / 2, y0 + 10); cr.close_path(); fill(cr, (0.1, 0.18, 0.14)); cr.fill()
    for x, y, s_, l in ((690, 1050, 0.7, 40), (760, 1040, 0.85, -30), (900, 1080, 0.9, 50), (980, 1085, 0.75, -40)): palm(cr, x + ox, y, s_, l, t)
    # foreground beach the balls stand on
    rect(cr, 0, 1560, W, H - 1560, lg(cr, 0, 1560, 0, H, ((0, (0.95, 0.75, 0.55)), (1, (0.7, 0.45, 0.32)))))
    for j in range(6):                                                          # foam lines
        y = 1555 + 6 * math.sin(t * 1.5 + j); cr.new_path(); cr.move_to(0, y + j * 3)
        for x in range(0, W + 40, 40): cr.line_to(x, y + j * 3 + 6 * math.sin(x * 0.02 + t * 2 + j))
        cr.set_source_rgba(1, 1, 1, 0.25 - j * 0.03); cr.set_line_width(3); cr.stroke()

# ---------------- 2. STADIUM at night: floodlights, crowd, striped pitch ----------------
def stadium(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, H, ((0, (0.02, 0.03, 0.1)), (0.5, (0.06, 0.08, 0.2)), (1, (0.02, 0.05, 0.05)))))
    stars(cr, t, 50, 2, 500, 0.5)
    ox = px * 0.3
    poly(cr, [(-200, 1150), (-200, 620), (W + 200, 560), (W + 200, 1150)], (0.08, 0.08, 0.14))           # the stand
    rnd = random.Random(5); cols = [(0.95, 0.25, 0.25), (0.25, 0.45, 0.95), (1, 1, 1), (0.95, 0.8, 0.2), (0.3, 0.8, 0.45)]
    for row in range(16):                                                       # crowd: bobbing dots
        y = 640 + row * 32; n = 40
        for j in range(n):
            x = (j * (W + 200) / n - 100 + ox * (0.6 + row * 0.02) + (row % 2) * 12) % (W + 200) - 100
            c = cols[rnd.randrange(5)]; bob = 4 * max(0, math.sin(t * 5 + j * 0.9 + row))
            circ(cr, x, y - bob, 9 + row * 0.35, (*[v * (0.45 + row * 0.03) for v in c], 1))
    for j in range(12):                                                         # camera flashes in the crowd
        rr = random.Random(int(t * 4) * 31 + j)
        if rr.random() < 0.3: x, y = rr.uniform(0, W), rr.uniform(650, 1100); glow(cr, x, y, 40, (1, 1, 1), 0.7); circ(cr, x, y, 4, (1, 1, 1, 1))
    for fx in (120, W - 120):                                                   # floodlight towers + beams
        x = fx + ox * 0.5; rect(cr, x - 8, 160, 16, 500, (0.15, 0.15, 0.2))
        for r_ in range(3):
            for c_ in range(4): circ(cr, x - 54 + c_ * 36, 150 + r_ * 30, 13, (1, 1, 0.92))
        glow(cr, x, 180, 420, (0.9, 0.95, 1), 0.45)
        cr.new_path(); cr.move_to(x - 60, 160); cr.line_to(W / 2 - 500, 1700); cr.line_to(W / 2 + 500, 1700); cr.line_to(x + 60, 160); cr.close_path()
        cr.set_source(lg(cr, 0, 160, 0, 1700, ((0, (0.9, 0.95, 1, 0.18)), (1, (0.9, 0.95, 1, 0))))); cr.fill()
    for j in range(10):                                                         # striped pitch in perspective
        y0 = 1150 + (j ** 1.45) * 22; y1 = 1150 + ((j + 1) ** 1.45) * 22
        rect(cr, 0, y0, W, y1 - y0 + 1, (0.12, 0.5, 0.2) if j % 2 else (0.15, 0.58, 0.24))
    rect(cr, 0, 1150 + (10 ** 1.45) * 22, W, H, (0.12, 0.5, 0.2))
    cr.new_path(); cr.move_to(0, 1210); cr.line_to(W, 1210); cr.set_source_rgba(1, 1, 1, 0.7); cr.set_line_width(5); cr.stroke()
    gx = W / 2 + ox * 0.8; rect(cr, gx - 200, 1060, 8, 150, (1, 1, 1)); rect(cr, gx + 192, 1060, 8, 150, (1, 1, 1)); rect(cr, gx - 200, 1060, 400, 8, (1, 1, 1))
    for k in range(9): cr.new_path(); cr.move_to(gx - 200 + k * 50, 1068); cr.line_to(gx - 180 + k * 46, 1205); cr.set_source_rgba(1, 1, 1, 0.25); cr.set_line_width(2); cr.stroke()
    glow(cr, W / 2, 1300, 700, (0.3, 0.9, 0.4), 0.12)

# ---------------- 3. COFFEE: misty terraced hills at sunrise, café table up front ----------------
def coffee(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, 1100, ((0, (0.45, 0.65, 0.85)), (0.6, (0.95, 0.85, 0.7)), (1, (1, 0.9, 0.75)))))
    sx, sy = 820 + px * 0.05, 640; rays(cr, sx, sy, t, (1, 0.95, 0.8), 14, 0.07, 0.02); glow(cr, sx, sy, 500, (1, 0.92, 0.7), 0.7); circ(cr, sx, sy, 70, (1, 0.98, 0.88))
    for k, (y, amp, col, d) in enumerate(((900, 120, (0.55, 0.68, 0.6), 0.1), (1000, 110, (0.4, 0.58, 0.42), 0.2), (1110, 120, (0.26, 0.46, 0.28), 0.35), (1240, 100, (0.16, 0.36, 0.18), 0.55))):
        ridge(cr, y, amp, k * 2.1 + 1, px, d, col, 30, 0.006)
        for j in range(6):                                                      # terraced bush rows
            yy = y + 30 + j * 26
            cr.new_path(); off = px * d
            for x in range(-100, W + 140, 30):
                xx = x + off; h = amp * (0.55 * math.sin(xx * 0.006 + k * 2.1 + 1) + 0.3 * math.sin(xx * 0.0162 + k * 4.2 + 2)) * 0.6
                (cr.move_to if x == -100 else cr.line_to)(x, yy - h)
            cr.set_source_rgba(0.08, 0.22, 0.08, 0.35); cr.set_line_width(7); cr.set_dash([16, 10]); cr.stroke(); cr.set_dash([])
        rect(cr, 0, y - amp, W, 160, lg(cr, 0, y - amp, 0, y + 60, ((0, (1, 1, 1, 0)), (0.6, (1, 1, 1, 0.16 + 0.06 * math.sin(t * 0.5 + k))), (1, (1, 1, 1, 0)))))   # drifting mist
    rect(cr, 0, 1500, W, H - 1500, lg(cr, 0, 1500, 0, H, ((0, (0.45, 0.28, 0.16)), (1, (0.25, 0.14, 0.08)))))   # wooden café table
    for j in range(5): cr.new_path(); cr.move_to(0, 1530 + j * 80); cr.line_to(W, 1520 + j * 82); cr.set_source_rgba(0, 0, 0, 0.15); cr.set_line_width(3); cr.stroke()
    for cx, kind in ((540 + px * 0.9, 'phin'),):                                # Vietnamese phin filter with steam
        rect(cr, cx - 60, 1420, 120, 90, lg(cr, cx - 60, 0, cx + 60, 0, ((0, (0.7, 0.7, 0.72)), (0.5, (0.95, 0.95, 0.97)), (1, (0.6, 0.6, 0.62)))))
        rect(cr, cx - 80, 1500, 160, 14, (0.75, 0.75, 0.78)); rect(cr, cx - 70, 1514, 140, 110, (0.95, 0.9, 0.85, 0.55)); rect(cr, cx - 66, 1560, 132, 60, (0.3, 0.16, 0.08))
        for q in range(5):
            ph = (t * 0.4 + q / 5) % 1; x = cx + 30 * math.sin(ph * 6 + q); y = 1410 - ph * 260
            circ(cr, x, y, 20 + 30 * ph, (1, 1, 1, 0.22 * (1 - ph)))

# ---------------- 4. PARIS at night: Eiffel Tower sparkle, city lights, planes ----------------
def paris(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, H, ((0, (0.04, 0.05, 0.18)), (0.55, (0.22, 0.14, 0.38)), (0.75, (0.6, 0.3, 0.35)), (1, (0.1, 0.06, 0.12)))))
    stars(cr, t, 80, 4, 800, 0.8); circ(cr, 220 + px * 0.05, 330, 60, rg(cr, 220, 330, 0, 60, ((0, (1, 1, 0.95)), (1, (0.9, 0.9, 0.85)))))
    glow(cr, 220 + px * 0.05, 330, 220, (0.9, 0.9, 1), 0.25)
    for j in range(2):                                                          # planes crossing with blinking lights
        x = ((t * 60 + j * 600) % 1500) - 200; y = 420 + j * 160 - x * 0.05
        rect(cr, x - 26, y - 3, 52, 6, (0.85, 0.85, 0.9)); poly(cr, [(x - 6, y), (x + 8, y), (x - 10, y - 22)], (0.85, 0.85, 0.9))
        if int(t * 2 + j) % 2: glow(cr, x + 26, y, 30, (1, 0.2, 0.2), 0.9)
    ox = px * 0.25; tx = W / 2 + 60 + ox                                        # the Eiffel Tower
    base, top = 1330, 330
    def leg(sgn):
        cr.new_path(); cr.move_to(tx + sgn * 230, base); cr.curve_to(tx + sgn * 150, 1100, tx + sgn * 70, 750, tx + sgn * 22, top + 60)
        cr.line_to(tx + sgn * 8, top + 60); cr.curve_to(tx + sgn * 40, 750, tx + sgn * 100, 1100, tx + sgn * 150, base); cr.close_path(); fill(cr, (0.12, 0.08, 0.06)); cr.fill()
    leg(-1); leg(1)
    rect(cr, tx - 160, 1030, 320, 24, (0.12, 0.08, 0.06)); rect(cr, tx - 90, 760, 180, 18, (0.12, 0.08, 0.06)); rect(cr, tx - 6, top - 60, 12, 120, (0.12, 0.08, 0.06))
    cr.new_path(); cr.arc(tx, base, 180, math.pi, 2 * math.pi); cr.set_source_rgb(0.12, 0.08, 0.06); cr.set_line_width(20); cr.stroke()
    glow(cr, tx, 900, 420, (1, 0.75, 0.35), 0.35)
    rnd = random.Random(int(t * 8))                                             # the hourly sparkle
    for _ in range(60):
        f = rnd.random(); x = tx + rnd.uniform(-1, 1) * (230 * (1 - f) + 10); y = base - f * (base - top)
        if rnd.random() < 0.5: circ(cr, x, y, 3, (1, 1, 0.9, 1)); glow(cr, x, y, 14, (1, 1, 0.8), 0.6)
    glow(cr, tx, top - 60, 60, (1, 0.95, 0.7), 0.9)
    ox = px * 0.5; rnd = random.Random(9)                                       # Haussmann rooftops with lit windows
    x = -100
    while x < W + 100:
        w = rnd.uniform(90, 160); h = rnd.uniform(200, 320); y = 1520 - h
        rect(cr, x + ox, y, w, h + 400, (0.09, 0.07, 0.12)); poly(cr, [(x + ox - 6, y), (x + ox + w + 6, y), (x + ox + w - 14, y - 40), (x + ox + 14, y - 40)], (0.13, 0.14, 0.2))
        for r_ in range(4):
            for c_ in range(int(w // 34)):
                if rnd.random() < 0.6: rect(cr, x + ox + 12 + c_ * 34, y + 20 + r_ * 60, 16, 28, (1, 0.8, 0.45, 0.85))
        x += w + rnd.uniform(4, 14)
    rect(cr, 0, 1580, W, H - 1580, lg(cr, 0, 1580, 0, H, ((0, (0.2, 0.18, 0.22)), (1, (0.06, 0.05, 0.08)))))   # wet cobbled street
    for j in range(8): glow(cr, (j * 170 + ox) % (W + 100), 1640, 60, (1, 0.75, 0.4), 0.25)

# ---------------- 5. CITY CROWD: bustling street, skyline, walking people ----------------
def crowd(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, 1300, ((0, (0.35, 0.6, 0.9)), (0.7, (0.75, 0.85, 0.95)), (1, (0.95, 0.9, 0.85)))))
    glow(cr, 850, 300, 500, (1, 0.98, 0.9), 0.6)
    for layer, (base, d, col, hmin, hmax) in enumerate(((1150, 0.15, (0.62, 0.7, 0.82), 250, 600), (1230, 0.3, (0.45, 0.52, 0.66), 200, 500), (1320, 0.5, (0.28, 0.32, 0.44), 150, 380))):
        rnd = random.Random(20 + layer); x = -150
        while x < W + 150:
            w = rnd.uniform(70, 150); h = rnd.uniform(hmin, hmax); xx = x + px * d
            rect(cr, xx, base - h, w, h + 300, col)
            if layer == 2:
                for r_ in range(int(h // 40)):
                    for c_ in range(int(w // 26)):
                        if rnd.random() < 0.5: rect(cr, xx + 8 + c_ * 26, base - h + 14 + r_ * 40, 12, 18, (0.9, 0.95, 1, 0.5))
            x += w + rnd.uniform(0, 20)
    rect(cr, 0, 1320, W, H - 1320, lg(cr, 0, 1320, 0, H, ((0, (0.55, 0.52, 0.5)), (1, (0.3, 0.28, 0.27)))))
    rnd = random.Random(7); cols = [(0.9, 0.3, 0.3), (0.3, 0.5, 0.9), (0.95, 0.8, 0.3), (0.3, 0.75, 0.5), (0.85, 0.5, 0.85), (0.95, 0.95, 0.95)]
    for row in range(6):                                                        # walking crowd, far to near
        y = 1360 + row * 55; s_ = 0.5 + row * 0.12; n = 22 - row * 2
        for j in range(n):
            spd = (20 + 10 * (j % 3)) * (1 if (j + row) % 2 else -1)
            x = (j * (W + 200) / n + t * spd + px * (0.6 + row * 0.08)) % (W + 200) - 100; bob = 3 * abs(math.sin(t * 6 + j))
            c = cols[rnd.randrange(6)]
            cr.new_path(); cr.arc(x, y - 70 * s_ - bob, 13 * s_, 0, 2 * math.pi); fill(cr, (0.9, 0.75, 0.6)); cr.fill()
            rect(cr, x - 14 * s_, y - 56 * s_ - bob, 28 * s_, 50 * s_, c); rect(cr, x - 12 * s_, y - 8 * s_ - bob, 10 * s_, 16 * s_, (0.15, 0.15, 0.2)); rect(cr, x + 2 * s_, y - 8 * s_ - bob, 10 * s_, 16 * s_, (0.15, 0.15, 0.2))
    rect(cr, 0, 1640, W, H - 1640, lg(cr, 0, 1640, 0, H, ((0, (0.4, 0.38, 0.38)), (1, (0.2, 0.19, 0.19)))))

# ---------------- 6. ANCIENT TEMPLE: golden hour, marble columns, Olympic flame ----------------
def temple(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, 1300, ((0, (0.3, 0.45, 0.75)), (0.55, (0.95, 0.7, 0.45)), (1, (1, 0.85, 0.6)))))
    rays(cr, 200, 700, t, (1, 0.9, 0.6), 14, 0.07, 0.02); glow(cr, 200, 700, 600, (1, 0.85, 0.5), 0.6)
    ridge(cr, 1150, 90, 3.0, px, 0.15, (0.6, 0.5, 0.5), 30, 0.005); ridge(cr, 1230, 70, 5.0, px, 0.3, (0.45, 0.42, 0.32), 30, 0.007)
    ox = px * 0.45; x0 = 120 + ox; x1 = 960 + ox                                # the temple
    poly(cr, [(x0 - 40, 640), (x1 + 40, 640), (W / 2 + ox, 470)], lg(cr, 0, 470, 0, 640, ((0, (0.98, 0.92, 0.82)), (1, (0.85, 0.76, 0.64)))))
    rect(cr, x0 - 40, 640, x1 - x0 + 80, 50, (0.92, 0.84, 0.72)); rect(cr, x0 - 60, 1180, x1 - x0 + 120, 40, (0.88, 0.8, 0.68)); rect(cr, x0 - 90, 1220, x1 - x0 + 180, 40, (0.8, 0.72, 0.6))
    n = 8
    for j in range(n):
        cx = x0 + j * (x1 - x0) / (n - 1)
        rect(cr, cx - 34, 690, 68, 490, lg(cr, cx - 34, 0, cx + 34, 0, ((0, (0.75, 0.66, 0.56)), (0.35, (1, 0.96, 0.9)), (1, (0.7, 0.6, 0.5)))))
        for f in range(4): rect(cr, cx - 24 + f * 14, 700, 3, 470, (0.6, 0.52, 0.44, 0.35))
        rect(cr, cx - 44, 690, 88, 18, (0.9, 0.82, 0.7)); rect(cr, cx - 44, 1162, 88, 18, (0.9, 0.82, 0.7))
    rect(cr, 0, 1260, W, H - 1260, lg(cr, 0, 1260, 0, H, ((0, (0.85, 0.72, 0.52)), (1, (0.55, 0.42, 0.28)))))
    fx, fy = W / 2 + px * 0.8, 1470                                             # bronze cauldron with the Olympic flame
    poly(cr, [(fx - 90, fy), (fx + 90, fy), (fx + 50, fy + 70), (fx - 50, fy + 70)], lg(cr, fx - 90, 0, fx + 90, 0, ((0, (0.45, 0.28, 0.12)), (0.5, (0.85, 0.6, 0.3)), (1, (0.4, 0.25, 0.1)))))
    rect(cr, fx - 14, fy + 70, 28, 140, (0.45, 0.3, 0.15))
    glow(cr, fx, fy - 80, 320, (1, 0.6, 0.2), 0.55)
    for q in range(9):
        k = q / 9; h = 160 + 60 * math.sin(t * 9 + q * 1.3); w = 70 * (1 - k * 0.6)
        cr.new_path(); cr.move_to(fx - w, fy); cr.curve_to(fx - w * 0.8, fy - h * 0.5, fx + 20 * math.sin(t * 7 + q), fy - h * 0.8, fx + 10 * math.sin(t * 5 + q), fy - h)
        cr.curve_to(fx + w * 0.5, fy - h * 0.6, fx + w, fy - h * 0.3, fx + w, fy); cr.close_path()
        cr.set_source_rgba(1, 0.35 + 0.6 * k, 0.1 + 0.5 * k, 0.35 + 0.3 * k); cr.fill()
    for q in range(12):                                                         # embers
        ph = (t * 0.6 + q / 12) % 1; circ(cr, fx + 60 * math.sin(q * 2.3 + t), fy - 120 - ph * 400, 4 * (1 - ph), (1, 0.7, 0.3, 1 - ph))

# ---------------- 7. KUALA LUMPUR skyline at night: Petronas Twin Towers, searchlights ----------------
def skyline(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, H, ((0, (0.02, 0.03, 0.12)), (0.6, (0.1, 0.08, 0.3)), (0.85, (0.35, 0.15, 0.35)), (1, (0.05, 0.03, 0.08)))))
    stars(cr, t, 70, 8, 700, 0.7)
    for j, x in enumerate((180, 900)):                                          # searchlights
        a = -math.pi / 2 + 0.35 * math.sin(t * 0.6 + j * 2)
        cr.new_path(); cr.move_to(x, 1500); cr.line_to(x + 2400 * math.cos(a - 0.05), 1500 + 2400 * math.sin(a - 0.05)); cr.line_to(x + 2400 * math.cos(a + 0.05), 1500 + 2400 * math.sin(a + 0.05)); cr.close_path()
        cr.set_source(lg(cr, 0, 1500, 0, 0, ((0, (0.8, 0.85, 1, 0.25)), (1, (0.8, 0.85, 1, 0))))); cr.fill()
    rnd = random.Random(12); x = -150                                           # background towers
    while x < W + 150:
        w = rnd.uniform(60, 120); h = rnd.uniform(300, 650); xx = x + px * 0.2
        rect(cr, xx, 1500 - h, w, h + 300, (0.1, 0.1, 0.22))
        for r_ in range(int(h // 34)):
            for c_ in range(int(w // 22)):
                if rnd.random() < 0.35: rect(cr, xx + 6 + c_ * 22, 1500 - h + 10 + r_ * 34, 9, 14, (0.6, 0.8, 1, 0.55))
        x += w + rnd.uniform(10, 40)
    ox = px * 0.4                                                               # Petronas Twin Towers
    for cx in (W / 2 - 150 + ox, W / 2 + 150 + ox):
        segs = [(1500, 1000, 110), (1000, 640, 96), (640, 430, 80), (430, 320, 60), (320, 250, 40)]
        for y0, y1, hw in segs:
            rect(cr, cx - hw, y1, hw * 2, y0 - y1, lg(cr, cx - hw, 0, cx + hw, 0, ((0, (0.35, 0.4, 0.55)), (0.45, (0.92, 0.95, 1)), (0.55, (0.8, 0.85, 0.95)), (1, (0.3, 0.34, 0.48)))))
            for f in range(-3, 4): rect(cr, cx + f * hw / 4 - 2, y1, 4, y0 - y1, (1, 1, 1, 0.18))
        rect(cr, cx - 4, 80, 8, 170, (0.85, 0.88, 0.95)); glow(cr, cx, 90, 40, (1, 0.3, 0.3), 0.8 * (0.5 + 0.5 * math.sin(t * 4)))
        glow(cr, cx, 800, 300, (0.7, 0.8, 1), 0.25)
    rect(cr, W / 2 - 150 + ox, 690, 300, 26, (0.85, 0.9, 1)); rect(cr, W / 2 - 150 + ox, 716, 300, 8, (0.5, 0.55, 0.7))    # the skybridge
    rect(cr, 0, 1500, W, H - 1500, lg(cr, 0, 1500, 0, H, ((0, (0.12, 0.1, 0.2)), (1, (0.03, 0.03, 0.06)))))
    for j in range(14):                                                         # traffic light streaks
        y = 1560 + (j % 4) * 20; x = ((t * (300 + j * 40) * (1 if j % 2 else -1)) + j * 150) % (W + 300) - 150
        cr.new_path(); cr.move_to(x, y); cr.line_to(x + (120 if j % 2 else -120), y); cr.set_source_rgba(*((1, 0.3, 0.2) if j % 2 else (1, 0.95, 0.7)), 0.7); cr.set_line_width(5); cr.stroke()

# ---------------- 8. GYMNASTICS ARENA: spotlights, balance beam, scoreboard ----------------
def arena(cr, t, px=0):
    rect(cr, 0, 0, W, H, lg(cr, 0, 0, 0, H, ((0, (0.03, 0.02, 0.08)), (0.5, (0.08, 0.05, 0.18)), (1, (0.05, 0.03, 0.1)))))
    bokeh(cr, t, 40, 3, [(0.9, 0.3, 0.5), (0.3, 0.5, 1), (1, 0.85, 0.4)], 400, 1100, 8, 30, 0.3, 4)
    for j in range(16):                                                         # crowd flashes
        rr = random.Random(int(t * 5) * 17 + j)
        if rr.random() < 0.25: x, y = rr.uniform(0, W), rr.uniform(500, 1100); glow(cr, x, y, 36, (1, 1, 1), 0.7)
    for j, x in enumerate((240, 840)):                                          # crossing spotlights
        a = math.pi / 2 + 0.25 * math.sin(t * 0.8 + j * 3)
        cr.new_path(); cr.move_to(x, -50); cr.line_to(x + 2400 * math.cos(a - 0.12), -50 + 2400 * math.sin(a - 0.12)); cr.line_to(x + 2400 * math.cos(a + 0.12), -50 + 2400 * math.sin(a + 0.12)); cr.close_path()
        cr.set_source(lg(cr, 0, 0, 0, 1800, ((0, (1, 0.95, 0.85, 0.3)), (1, (1, 0.95, 0.85, 0))))); cr.fill()
    sx = W / 2 + px * 0.3                                                       # scoreboard: 10.00
    rect(cr, sx - 260, 220, 520, 200, (0.05, 0.05, 0.08)); cr.new_path(); cr.rectangle(sx - 260, 220, 520, 200); cr.set_source_rgb(0.4, 0.4, 0.5); cr.set_line_width(6); cr.stroke()
    from china import ptext
    ptext(cr, '10.00', sx, 365, 140, (1, 0.25, 0.2) if int(t * 2) % 2 else (1, 0.6, 0.2), 1, sw=0, shadow=False); glow(cr, sx, 320, 300, (1, 0.4, 0.2), 0.25)
    rect(cr, 0, 1250, W, H - 1250, lg(cr, 0, 1250, 0, H, ((0, (0.15, 0.3, 0.6)), (1, (0.05, 0.12, 0.3)))))     # the blue floor
    glow(cr, W / 2, 1450, 600, (1, 0.95, 0.85), 0.35)
    bx = W / 2 + px * 0.7                                                       # balance beam
    rect(cr, bx - 420, 1330, 840, 26, lg(cr, 0, 1330, 0, 1356, ((0, (0.95, 0.88, 0.75)), (1, (0.7, 0.6, 0.45)))))
    for lx in (bx - 330, bx + 330): rect(cr, lx - 8, 1356, 16, 160, (0.6, 0.6, 0.65)); rect(cr, lx - 50, 1510, 100, 14, (0.5, 0.5, 0.55))

# ---------------- face-off / title scene: lightning split in team colours ----------------
def faceoff(cr, t, px=0, ca=(1, 0.35, 0.21), cb=(0.23, 0.53, 1)):
    seam = [(-50, 1080), (220, 960), (350, 1010), (580, 880), (720, 930), (920, 790), (1130, 750)]
    for col, top in ((cb, True), (ca, False)):
        cr.new_path(); cr.move_to(seam[0][0] + px * 0.2, seam[0][1])
        for p in seam[1:]: cr.line_to(p[0] + px * 0.2, p[1])
        if top: cr.line_to(1130, -50); cr.line_to(-50, -50)
        else: cr.line_to(1130, 1970); cr.line_to(-50, 1970)
        cr.close_path(); cr.set_source(lg(cr, 0, 0 if top else H, 0, 920, ((0, tuple(c * 0.3 for c in col)), (1, col)))); cr.fill()
    rays(cr, 560, 900, t, (1, 1, 1), 28, 0.07, 0.05)
    for wdt, a in ((46, 0.25), (20, 0.6), (8, 1.0)):
        cr.new_path(); cr.move_to(seam[0][0] + px * 0.2, seam[0][1])
        for p in seam[1:]: cr.line_to(p[0] + px * 0.2, p[1])
        cr.set_source_rgba(1, 0.92, 0.5, a * (0.8 + 0.2 * math.sin(t * 9))); cr.set_line_width(wdt); cr.stroke()
    glow(cr, 560, 900, 380, (1, 0.8, 0.3), 0.6)

SCENES = {'islands': islands, 'stadium': stadium, 'coffee': coffee, 'paris': paris, 'crowd': crowd, 'temple': temple, 'skyline': skyline, 'arena': arena, 'faceoff': faceoff}
