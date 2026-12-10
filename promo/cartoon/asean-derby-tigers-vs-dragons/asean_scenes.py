# =================== ASEAN Derby 4v4: country sets, camera realism, duel scenes, hook/title/tie ending ===================
CT = [0.0]                                   # current frame time, for the handheld camera
CUR = {'TA': 'ph', 'TB': 'id'}               # which country each team slot shows right now

# ---------- eight country backgrounds ----------
def set_th(cr, t, zoom=1.0):
    """Thailand: golden temple spires (Wat Arun style) over the river at sunset."""
    _sky(cr, (0.98, 0.5, 0.3), (1.0, 0.78, 0.45), (0.35, 0.25, 0.3))
    glow(cr, 300, 760, 520, (1, 0.8, 0.4), 0.7); cr.new_path(); cr.arc(300, 760, 120, 0, 6.283); cr.set_source_rgba(1, 0.95, 0.75, 0.95); cr.fill()
    for x, h_, w_ in ((620, 620, 150), (420, 380, 90), (820, 380, 90), (300, 240, 60), (940, 240, 60)):
        g = cairo.LinearGradient(x - w_, 0, x + w_, 0); g.add_color_stop_rgb(0, 0.75, 0.5, 0.15); g.add_color_stop_rgb(0.5, 1, 0.85, 0.4); g.add_color_stop_rgb(1, 0.7, 0.45, 0.12)
        cr.new_path(); cr.move_to(x - w_, 1220); cr.curve_to(x - w_ * 0.8, 1220 - h_ * 0.6, x - w_ * 0.25, 1220 - h_ * 0.85, x, 1220 - h_); cr.curve_to(x + w_ * 0.25, 1220 - h_ * 0.85, x + w_ * 0.8, 1220 - h_ * 0.6, x + w_, 1220); cr.close_path(); cr.set_source(g); cr.fill()
        for k in range(4): cr.rectangle(x - w_ * (0.9 - k * 0.2), 1220 - h_ * (0.18 + k * 0.17), w_ * (1.8 - k * 0.4), 6); cr.set_source_rgba(0.55, 0.3, 0.1, 0.7); cr.fill()
    cr.rectangle(-200, 1220, 1500, 900); g = cairo.LinearGradient(0, 1220, 0, H); g.add_color_stop_rgb(0, 0.55, 0.4, 0.35); g.add_color_stop_rgb(1, 0.2, 0.15, 0.2); cr.set_source(g); cr.fill()
    for j in range(12): cr.rectangle((j * 131 + t * 35) % 1200 - 60, 1250 + (j % 4) * 45, 120, 4); cr.set_source_rgba(1, 0.85, 0.5, 0.45); cr.fill()
    vignette(cr, 0.4)
def set_my(cr, t, zoom=1.0):
    """Malaysia: Petronas Twin Towers at night with city lights."""
    _sky(cr, (0.03, 0.04, 0.16), (0.12, 0.12, 0.35), (0.3, 0.2, 0.4))
    for q in range(50): cr.new_path(); cr.arc((q * 137) % 1080, (q * 89) % 700, 1.5 + q % 2, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.3 + 0.4 * math.sin(t * 2 + q)); cr.fill()
    for (x, h_) in ((60, 340), (170, 420), (900, 380), (1010, 300), (260, 260), (820, 250)):
        cr.rectangle(x - 45, 1250 - h_, 90, h_); cr.set_source_rgb(0.08, 0.08, 0.2); cr.fill()
        for r_ in range(int(h_ / 34)):
            if (r_ + x) % 3: cr.rectangle(x - 30, 1265 - h_ + r_ * 34, 14, 14); cr.rectangle(x + 12, 1265 - h_ + r_ * 34, 14, 14); cr.set_source_rgba(1, 0.85, 0.45, 0.7); cr.fill()
    for x in (450, 650):                                             # twin towers
        g = cairo.LinearGradient(x - 60, 0, x + 60, 0); g.add_color_stop_rgb(0, 0.5, 0.55, 0.65); g.add_color_stop_rgb(0.5, 0.92, 0.95, 1); g.add_color_stop_rgb(1, 0.45, 0.5, 0.6)
        for k in range(6):
            w_ = 60 - k * 7; y0 = 1250 - k * 120
            cr.rectangle(x - w_, y0 - 120, w_ * 2, 120); cr.set_source(g); cr.fill()
        cr.new_path(); cr.move_to(x - 6, 530); cr.line_to(x, 380); cr.line_to(x + 6, 530); cr.close_path(); cr.set_source_rgb(0.85, 0.9, 1); cr.fill()
        glow(cr, x, 700, 220, (0.6, 0.8, 1), 0.25)
    cr.rectangle(500, 860, 100, 22); cr.set_source_rgb(0.8, 0.85, 0.95); cr.fill()  # skybridge
    cr.rectangle(-200, 1250, 1500, 900); cr.set_source_rgb(0.06, 0.06, 0.14); cr.fill()
    vignette(cr, 0.45)
def set_id(cr, t, zoom=1.0):
    """Indonesia: smoking volcano over green rice terraces."""
    _sky(cr, (0.45, 0.7, 0.98), (0.85, 0.92, 1.0), (0.2, 0.5, 0.25))
    cr.new_path(); cr.move_to(80, 1100); cr.line_to(470, 520); cr.line_to(610, 520); cr.line_to(1000, 1100); cr.close_path(); cr.set_source_rgb(0.4, 0.38, 0.42); cr.fill()
    for q in range(7):                                               # smoke puffs
        ph = (t * 0.25 + q / 7) % 1; cr.new_path(); cr.arc(540 + 60 * math.sin(q * 2 + t * 0.5), 500 - ph * 380, 40 + ph * 70, 0, 6.283); cr.set_source_rgba(0.85, 0.85, 0.88, 0.6 * (1 - ph)); cr.fill()
    for j in range(7):
        y = 1050 + j * 110; cr.new_path(); cr.move_to(-100, y + 60); cr.curve_to(250, y - 40, 750, y + 50, 1200, y - 20); cr.line_to(1200, 2100); cr.line_to(-100, 2100); cr.close_path(); cr.set_source_rgb(0.25 + 0.04 * (j % 2), 0.6 - 0.03 * j, 0.25); cr.fill()
        cr.new_path(); cr.move_to(-100, y + 60); cr.curve_to(250, y - 40, 750, y + 50, 1200, y - 20); cr.set_source_rgba(0.7, 0.9, 1, 0.5); cr.set_line_width(5); cr.stroke()
    vignette(cr, 0.4)
def set_sg(cr, t, zoom=1.0):
    """Singapore: Marina Bay skyline at night, three towers and the sky-park boat, light beams."""
    _sky(cr, (0.04, 0.03, 0.15), (0.2, 0.1, 0.35), (0.05, 0.1, 0.25))
    for j in range(3):
        a = -math.pi / 2 + 0.4 * math.sin(t * 0.8 + j * 2); cr.new_path(); cr.move_to(540, 1150); cr.line_to(540 + 1600 * math.cos(a - 0.04), 1150 + 1600 * math.sin(a - 0.04)); cr.line_to(540 + 1600 * math.cos(a + 0.04), 1150 + 1600 * math.sin(a + 0.04)); cr.close_path(); cr.set_source_rgba(0.6, 0.8, 1, 0.12); cr.fill()
    for (x, h_) in ((80, 380), (190, 480), (940, 420), (1040, 330)):
        cr.rectangle(x - 45, 1180 - h_, 90, h_); cr.set_source_rgb(0.1, 0.08, 0.22); cr.fill()
        for r_ in range(int(h_ / 34)):
            if (r_ * 3 + x) % 4: cr.rectangle(x - 30, 1195 - h_ + r_ * 34, 60, 10); cr.set_source_rgba(0.6, 0.85, 1, 0.55); cr.fill()
    for x in (380, 540, 700):                                        # three hotel towers
        cr.new_path(); cr.move_to(x - 55, 1180); cr.line_to(x - 40, 640); cr.line_to(x + 40, 640); cr.line_to(x + 55, 1180); cr.close_path(); cr.set_source_rgb(0.55, 0.6, 0.72); cr.fill()
        for r_ in range(14): cr.rectangle(x - 38, 660 + r_ * 36, 76, 6); cr.set_source_rgba(1, 0.9, 0.6, 0.6); cr.fill()
    rrect(cr, 290, 600, 520, 40, 20); cr.set_source_rgb(0.75, 0.8, 0.9); cr.fill()                          # sky-park boat
    cr.rectangle(-200, 1180, 1500, 900); g = cairo.LinearGradient(0, 1180, 0, H); g.add_color_stop_rgb(0, 0.1, 0.15, 0.35); g.add_color_stop_rgb(1, 0.02, 0.04, 0.12); cr.set_source(g); cr.fill()
    for j in range(14): cr.rectangle((j * 131 + t * 30) % 1200 - 60, 1210 + (j % 4) * 45, 110, 4); cr.set_source_rgba(1, 0.8, 0.5, 0.4); cr.fill()
    vignette(cr, 0.45)
def set_kh(cr, t, zoom=1.0):
    """Cambodia: Angkor Wat at dawn, reflected in the lotus pond."""
    _sky(cr, (0.98, 0.62, 0.45), (1.0, 0.84, 0.62), (0.3, 0.35, 0.3))
    glow(cr, 540, 760, 600, (1, 0.8, 0.5), 0.6)
    def temple(cr, sy, a):
        cr.save(); cr.translate(0, 1150); cr.scale(1, sy); cr.translate(0, -1150)
        for x, h_, w_ in ((540, 520, 95), (360, 360, 70), (720, 360, 70), (230, 260, 55), (850, 260, 55)):
            cr.new_path(); cr.move_to(x - w_, 1150); cr.curve_to(x - w_ * 0.9, 1150 - h_ * 0.6, x - w_ * 0.3, 1150 - h_ * 0.9, x, 1150 - h_); cr.curve_to(x + w_ * 0.3, 1150 - h_ * 0.9, x + w_ * 0.9, 1150 - h_ * 0.6, x + w_, 1150); cr.close_path(); cr.set_source_rgba(0.28, 0.2, 0.22, a); cr.fill()
        cr.rectangle(150, 1080, 780, 70); cr.set_source_rgba(0.28, 0.2, 0.22, a); cr.fill(); cr.restore()
    temple(cr, 1, 1)
    cr.rectangle(-200, 1150, 1500, 900); g = cairo.LinearGradient(0, 1150, 0, H); g.add_color_stop_rgb(0, 0.85, 0.65, 0.5); g.add_color_stop_rgb(1, 0.25, 0.3, 0.3); cr.set_source(g); cr.fill()
    temple(cr, -0.45, 0.35)
    for j in range(8):                                               # lotus pads
        x = 80 + j * 135; y = 1420 + (j % 3) * 60; cr.save(); cr.translate(x, y); cr.scale(1, 0.4); cr.new_path(); cr.arc(0, 0, 50, 0, 6.283); cr.set_source_rgb(0.2, 0.5, 0.25); cr.fill(); cr.restore()
        if j % 2: cr.new_path(); cr.arc(x, y - 18, 16, 0, 6.283); cr.set_source_rgb(1, 0.6, 0.75); cr.fill()
    vignette(cr, 0.4)
def set_la(cr, t, zoom=1.0):
    """Laos: misty green mountains, the Mekong river, a golden stupa and a long-tail boat."""
    _sky(cr, (0.7, 0.85, 0.95), (0.92, 0.95, 0.92), (0.3, 0.45, 0.35))
    for layer, (base, col) in enumerate(((1000, (0.55, 0.68, 0.62)), (1100, (0.35, 0.52, 0.42)), (1200, (0.2, 0.4, 0.28)))):
        cr.new_path(); cr.move_to(-100, H)
        for k in range(13): cr.line_to(-100 + k * 110 + (t * (4 + 4 * layer)) % 110, base - 160 * (0.5 + 0.5 * math.sin(k * 1.3 + layer * 2)))
        cr.line_to(1400, H); cr.close_path(); cr.set_source_rgb(*col); cr.fill()
    g = cairo.LinearGradient(800, 0, 1000, 0); g.add_color_stop_rgb(0, 0.8, 0.6, 0.15); g.add_color_stop_rgb(0.5, 1, 0.88, 0.4); g.add_color_stop_rgb(1, 0.75, 0.55, 0.12)
    cr.new_path(); cr.move_to(760, 1180); cr.curve_to(780, 1000, 860, 920, 900, 760); cr.curve_to(940, 920, 1020, 1000, 1040, 1180); cr.close_path(); cr.set_source(g); cr.fill()
    cr.rectangle(-200, 1250, 1500, 900); g = cairo.LinearGradient(0, 1250, 0, H); g.add_color_stop_rgb(0, 0.62, 0.52, 0.38); g.add_color_stop_rgb(1, 0.38, 0.3, 0.22); cr.set_source(g); cr.fill()
    bx = (t * 60) % 1400 - 200                                       # long-tail boat
    cr.new_path(); cr.move_to(bx - 110, 1340); cr.line_to(bx + 110, 1340); cr.line_to(bx + 80, 1370); cr.line_to(bx - 90, 1370); cr.close_path(); cr.set_source_rgb(0.35, 0.2, 0.12); cr.fill()
    for j in range(10): cr.rectangle((j * 131 + t * 25) % 1200 - 60, 1290 + (j % 4) * 55, 120, 4); cr.set_source_rgba(1, 0.95, 0.8, 0.35); cr.fill()
    vignette(cr, 0.35)
SETS = {'ph': set_philippines, 'vn': set_vietnam, 'th': set_th, 'my': set_my, 'id': set_id, 'sg': set_sg, 'kh': set_kh, 'la': set_la}

# ---------- realistic camera ----------
_cam_base = cam
def cam(cr, z=1.0, tilt=0.0, fx=540, fy=960):
    """Handheld camera: gentle layered sway, micro-roll and breathing zoom on every shot."""
    t = CT[0]
    sx = 7 * math.sin(t * 1.1) + 4 * math.sin(t * 2.3 + 1.0); sy = 5 * math.sin(t * 1.7 + 2.0) + 3 * math.sin(t * 3.1)
    _cam_base(cr, z * (1 + 0.012 * math.sin(t * 0.6)), tilt + 0.006 * math.sin(t * 0.9), fx + sx, fy + sy)
_DOF = {}
def set_of(name, cr, t):
    """Depth of field: draw the country background at 1/3 resolution and scale it up, so it reads as a soft out-of-focus plate."""
    code = CUR.get(name, name)
    m = 120; f = 3
    if 'surf' not in _DOF: _DOF['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, (W + 2 * m) // f, (H + 2 * m) // f)
    sm = _DOF['surf']; c2 = cairo.Context(sm); c2.scale(1 / f, 1 / f); c2.translate(m, m); SETS[code](c2, t)
    cr.save(); cr.translate(-m, -m); cr.scale(f, f); pat = cairo.SurfacePattern(sm); pat.set_filter(cairo.FILTER_BILINEAR); cr.set_source(pat); cr.paint(); cr.restore()
def set_philippines_sharp(cr, t): SETS['ph'](cr, t)

# ---------- duel stat scenes ----------
def duel(i): a, b = ROUND_PAIR[i]; return f'{CN[a][0]} vs {CN[b][0]}'
AB = lambda a, b: [('TA', a), ('TB', b)]
def tag(cr, t, key, word, txt, y=760, size=46):
    tt = at(key, word) - 0.1
    if t >= tt: chip(cr, txt, 540, y, size, GOLD, INK, pop_k(t, tt), 1)
fi = lambda v: f'{v:,.0f}' if v < 17000 else '17,000+'
def sc_isl_a(cr, t, b, t0, t1): bars2(cr, t, 'ISLANDS', duel(1), AB(7641, 17000), lambda n: kspan(t, 'r1a', 'Seven') if n == 'TA' else 0, fi)
def sc_isl_b(cr, t, b, t0, t1): bars2(cr, t, 'ISLANDS', duel(1), AB(7641, 17000), lambda n: 1 if n == 'TA' else kspan(t, 'r1b', 'seventeen'), fi); tag(cr, t, 'r1b', 'biggest', 'THE BIGGEST ARCHIPELAGO ON EARTH')
fk = lambda v: f'{v:,.0f} KM'
def sc_co2_b(cr, t, b, t0, t1): bars2(cr, t, 'COASTLINE', duel(2), AB(3444, 193), lambda n: kspan(t, 'r2a', 'one') if n == 'TB' else 0, fk)
def sc_co2_a(cr, t, b, t0, t1): bars2(cr, t, 'COASTLINE', duel(2), AB(3444, 193), lambda n: 1 if n == 'TB' else kspan(t, 'r2b', 'Three'), fk); tag(cr, t, 'r2b', 'Way', 'WAY MORE!')
ft = lambda v: f'~{v:g}M'
def sc_tour_b(cr, t, b, t0, t1): bars2(cr, t, 'TOURISTS A YEAR', duel(3), AB(35, 6.7), lambda n: kspan(t, 'r3a', 'six') if n == 'TB' else 0, ft); tag(cr, t, 'r3a', 'Angkor', 'AND ANGKOR WAT!')
def sc_tour_a(cr, t, b, t0, t1): bars2(cr, t, 'TOURISTS A YEAR', duel(3), AB(35, 6.7), lambda n: 1 if n == 'TB' else kspan(t, 'r3b', 'thirty'), ft)
fz = lambda v: '0 KM' if v == 0 else f'{v:,.0f} KM'
def sc_co4_b(cr, t, b, t0, t1): bars2(cr, t, 'COASTLINE', duel(4), AB(4675, 0), lambda n: kspan(t, 'r4a', 'Zero') if n == 'TB' else 0, fz); tag(cr, t, 'r4a', 'landlocked', 'LANDLOCKED!')
def sc_co4_a(cr, t, b, t0, t1): bars2(cr, t, 'COASTLINE', duel(4), AB(4675, 0), lambda n: 1 if n == 'TB' else kspan(t, 'r4b', 'Four'), fz)
fd = lambda v: f'~${v:,.0f}'
def sc_rich_a(cr, t, b, t0, t1): bars2(cr, t, 'MONEY PER PERSON', duel(5) + ' · US$ A YEAR', AB(4000, 90000), lambda n: kspan(t, 'r5a', 'four') if n == 'TA' else 0, fd)
def sc_rich_b(cr, t, b, t0, t1): bars2(cr, t, 'MONEY PER PERSON', duel(5) + ' · US$ A YEAR', AB(4000, 90000), lambda n: 1 if n == 'TA' else kspan(t, 'r5b', 'ninety'), fd); tag(cr, t, 'r5b', 'Sorry', 'SORRY, KAPATID!')
fv = lambda v: '0' if v == 0 else f'~{v:.0f}'
def sc_vol_a(cr, t, b, t0, t1): bars2(cr, t, 'ACTIVE VOLCANOES', duel(6), AB(0, 127), lambda n: kspan(t, 'r6a', 'Zero') if n == 'TA' else 0, fv)
def sc_vol_b(cr, t, b, t0, t1): bars2(cr, t, 'ACTIVE VOLCANOES', duel(6), AB(0, 127), lambda n: 1 if n == 'TA' else kspan(t, 'r6b', 'one'), fv); tag(cr, t, 'r6b', 'Boom', 'BOOM! 🌋'.replace(' 🌋', ''))
SCENE = {'isl_a': sc_isl_a, 'isl_b': sc_isl_b, 'co2_b': sc_co2_b, 'co2_a': sc_co2_a, 'tour_b': sc_tour_b, 'tour_a': sc_tour_a,
         'co4_b': sc_co4_b, 'co4_a': sc_co4_a, 'rich_a': sc_rich_a, 'rich_b': sc_rich_b, 'vol_a': sc_vol_a, 'vol_b': sc_vol_b}

# ---------- round card: the two duelists step in ----------
_card_base = card
def card(cr, t, i):
    _card_base(cr, t, i); b = bt(f'c{i}'); a_, b_ = ROUND_PAIR[i]
    k = ease_out(prog(t, b['start'] + 0.3, b['start'] + 0.7))
    ball(cr, a_, lerp(-200, 260, k), 1480, 120, 'angry', 0, 0.7); ball(cr, b_, lerp(1280, 820, k), 1480, 120, 'angry', 0, -0.7)
    if k > 0.5: ptext(cr, 'VS', 540, 1505, 80, GOLD, clamp((k - 0.5) * 2), sw=10)
    ptext(cr, CN[a_][0], 260, 1650, 40, PH_C, k, fam='Poppins ExtraBold', sw=6); ptext(cr, CN[b_][0], 820, 1650, 40, VN_C, k, fam='Poppins ExtraBold', sw=6)

# ---------- hook, title, ending ----------
def team_row(cr, t, codes, x0, y, r, step, mood='angry', look=0.6, t0=None):
    for j, c in enumerate(codes):
        k = 1 if t0 is None else pop_k(t, t0 + j * 0.08, 0.3)
        if k <= 0.001: continue
        ball(cr, c, x0 + j * step, y - abs(math.sin(t * 5 + j)) * 10, r * k, mood, 0, look)
def draw_hook(cr, t):
    if t >= bt('title')['start']: return False
    b1, b2, b3 = bt('h1'), bt('h2'), bt('h3')
    if t < b2['start']:
        sh_close(cr, t, b1, 'TA', 0, b1['end'], 'happy')
        for word, c, x in (('Vietnam', 'vn', 180), ('Thailand', 'th', 540), ('Malaysia', 'my', 900)):
            tw_ = w('h1', word) - 0.1
            if t >= tw_: ball(cr, c, x, 740 + 8 * math.sin(t * 6), 78 * pop_k(t, tw_, 0.3), 'happy', 0, 0)
        tu = w('h1', 'Team') - 0.1
        if t >= tu: emoji(cr, '🤝', 880, 900, 130 * pop_k(t, tu, 0.3), 1)
        return True
    if t < b3['start']:
        sx, sy = shake(t, w('h2', 'Thailand') - 0.05, 20, 0.4); cr.save(); cr.translate(sx, sy); sh_low(cr, t, b2, 'TB', b2['start'], b2['end'], 'angry'); cr.restore()
        streaks(cr, 1 - ease_out(prog(t, b2['start'], b2['start'] + 0.2))); return True
    sh_close(cr, t, b3, 'TB', b3['start'], b3['end'], 'angry')
    for word, c, x in (('Indonesia', 'id', 180), ('Cambodia', 'kh', 540), ('Laos', 'la', 900)):
        tw_ = w('h3', word) - 0.1
        if t >= tw_: ball(cr, c, x, 740 + 8 * math.sin(t * 6), 78 * pop_k(t, tw_, 0.3), 'angry', 0, 0)
    streaks(cr, 1 - ease_out(prog(t, b3['start'], b3['start'] + 0.2)))
    return True
def draw_title(cr, t):
    b = bt('title')
    cr.save(); cam(cr, push(t, b['start'], b['end'], 1.0, 1.1), 0.03, 540, 1000); arena(cr, t); e = ease_out(prog(t, b['start'], b['start'] + 0.5))
    for j, c in enumerate(TIGERS): ball(cr, c, lerp(-200, 110 + (j % 2) * 210, e), 1330 + (j // 2) * 190 - abs(math.sin(t * 6 + j)) * 10, 95, 'angry', 0, 0.8)
    for j, c in enumerate(DRAGONS): ball(cr, c, lerp(1280, 760 + (j % 2) * 210, e), 1330 + (j // 2) * 190 - abs(math.sin(t * 6 + j + 2)) * 10, 95, 'angry', 0, -0.8)
    emoji(cr, '⚡', 540, 1420, 130, 1, rot=0.2 * math.sin(t * 10)); cr.restore()
    slam(cr, 'TEAM TIGERS', 540, 520, 120, PH_C, t, w('title', 'Tigers'))
    tv = w('title', 'versus')
    if t >= tv: k = pop_k(t, tv, 0.3); cr.save(); cr.translate(540, 670); cr.scale(k, k); cr.new_path(); cr.arc(0, 0, 80, 0, 2 * math.pi); cr.set_source_rgb(*GOLD[:3]); cr.fill(); ptext(cr, 'VS', 0, 30, 90, INK, 1, sw=0, shadow=False); cr.restore()
    slam(cr, 'TEAM DRAGONS', 540, 840, 116, VN_C, t, w('title', 'Dragons'))
    tf = w('title', 'Four')
    if t >= tf: sx, sy = shake(t, tf, 14); cr.save(); cr.translate(sx, sy); slam(cr, '4 vs 4 · 6 ROUNDS', 540, 1040, 84, WHITE, t, tf); cr.restore()
    streaks(cr, 1 - ease_out(prog(t, b['start'], b['start'] + 0.22)))
def draw_end(cr, t):
    e1, e2, c = bt('e1'), bt('e2'), bt('cta')
    if t < e2['start']:
        sx, sy = shake(t, e1['l0'], 20, 0.4); cr.save(); cam(cr, push(t, e1['start'], e1['end'], 1.0, 1.15), -0.05, 540 + sx, 1100 + sy); set_of('TA', cr, t); ball(cr, 'TA', 540, 1290, 290, 'shock', 0, 0); cr.restore()
        bubble(cr, t, e1, 540, 540); nametag(cr, 'TA', 540, 1640, PH_C)
        tt = w('e1', 'Three')
        if t >= tt: ptext(cr, '3 — 3', 540, 820, 130, WHITE, pop_k(t, tt), sw=14)
        return
    if t < c['start']:
        h = hop_of(t, e2); cr.save(); cam(cr, push(t, e2['start'], e2['end'], 1.0, 1.12), 0.05, 540, 1100); set_of('TB', cr, t)
        ball(cr, 'TB', 540, 1260 - h * 50, 300, 'happy', 0.05 * h, 0); cr.restore()
        tc_ = w('e2', 'comments') - 0.1
        if t >= tc_: emoji(cr, '💬', 220, 900, 150 * pop_k(t, tc_), 1)
        bubble(cr, t, e2, 540, 540); nametag(cr, 'TB', 540, 1640, VN_C); return
    cr.save(); cam(cr, push(t, c['start'], c['end'], 1.0, 1.05), 0.02, 540, 1000); arena(cr, t); cr.restore()
    sx, sy = shake(t, c['start'], 16, 0.4); cr.save(); cr.translate(sx, sy); slam(cr, "IT'S A TIE!", 540, 470, 140, GOLD, t, c['start']); cr.restore()
    ptext(cr, 'TIGERS', 220, 590, 56, PH_C, 1, sw=8); ptext(cr, '3 — 3', 540, 600, 84, WHITE, 1, sw=10); ptext(cr, 'DRAGONS', 860, 590, 52, VN_C, 1, sw=8)
    tl = w('cta', 'liked') - 0.15
    if t >= tl:
        kk = pop_k(t, tl); cr.save(); cr.translate(540, 720); cr.scale(kk, kk); ptext(cr, 'MOST-LIKED COMMENT WINS!', 0, 0, 62, WHITE, 1, sw=9); cr.restore()
        emoji(cr, '👍', 540, 840, 110 * pop_k(t, tl + 0.2), 1, rot=0.15 * math.sin(t * 6))
    tc = w('cta', 'Comment') - 0.1
    if t >= tc:
        for j, (codes, nm, col) in enumerate(((TIGERS, 'TEAM TIGERS', PH_C), (DRAGONS, 'TEAM DRAGONS', VN_C))):
            k = pop_k(t, tc + j * 0.25, 0.3); x = 290 + j * 500
            cr.save(); cr.translate(x, 1110); cr.scale(k, k); rrect(cr, -235, -150, 470, 300, 34); cr.set_source_rgba(*col, 0.3); cr.fill_preserve(); cr.set_source_rgb(*col); cr.set_line_width(7); cr.stroke()
            for q, cc in enumerate(codes): ball(cr, cc, -165 + q * 110, -40 - abs(math.sin(t * 5 + q + j)) * 10, 50, 'angry', 0, 0)
            ptext(cr, nm, 0, 100, fit(cr, nm, 46, 430), WHITE, 1, sw=7); cr.restore()
        chip(cr, 'COMMENT YOUR TEAM', 540, 1350, 46, WHITE, INK, pop_k(t, tc + 0.5), 1)
    ts_ = w('cta', 'subscribe') - 0.1
    if t >= ts_: subscribe_button(cr, t, ts_, 540, 1600)

# ---------- frame wrapper: swap duelists, handheld time, whip-pan cuts ----------
_rf_base = render_frame
_WHIP = {}
def render_frame(cr, t):
    CT[0] = t
    bs = C.TL['beats']; bi = next((n for n, x in enumerate(bs) if x['start'] <= t < x['end']), len(bs) - 1); b = bs[bi]
    a_, b_ = pair_for_key(b['key']); CUR['TA'], CUR['TB'] = a_, b_
    B.FL['TA'], B.FL['TB'] = B.FL[a_], B.FL[b_]; SHORT['TA'], SHORT['TB'] = CN[a_][0], CN[b_][0]
    dt = t - b['start']
    if bi > 0 and dt < 0.14:                                         # whip-pan: motion-blurred slide into the new shot
        if 'surf' not in _WHIP: _WHIP['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        sf = _WHIP['surf']; c2 = cairo.Context(sf); c2.set_operator(cairo.OPERATOR_CLEAR); c2.paint(); c2.set_operator(cairo.OPERATOR_OVER); _rf_base(c2, t); sf.flush()
        k = 1 - dt / 0.14; sgn = -1 if bi % 2 else 1
        cr.set_source_rgb(0, 0, 0); cr.paint()
        for q in range(6):
            dx = sgn * k * (260 - q * 40); cr.set_source_surface(sf, dx, 0); cr.paint_with_alpha(0.22 if q < 5 else 1.0 - 0.6 * k)
        return
    _rf_base(cr, t)

# ---------- engaging stat backgrounds: live split-screen of the two duelling countries ----------
_SPLIT = {}
def arena(cr, t, tint=None):
    """Left = this duel's Tiger country scene, right = the Dragon country scene (soft focus), split by a glowing neon diagonal,
    with a sweeping spotlight and drifting sparks. Changes every duel."""
    m, f = 120, 3
    if 'surf' not in _SPLIT: _SPLIT['surf'] = cairo.ImageSurface(cairo.FORMAT_ARGB32, (W + 2 * m) // f, (H + 2 * m) // f)
    for side, code, col in ((0, CUR['TA'], PH_C), (1, CUR['TB'], VN_C)):
        sm = _SPLIT['surf']; c2 = cairo.Context(sm); c2.scale(1 / f, 1 / f); c2.translate(m, m); SETS[code](c2, t + side * 3)
        cr.save(); cr.new_path()
        if side == 0: cr.move_to(0, 0); cr.line_to(640, 0); cr.line_to(440, H); cr.line_to(0, H)
        else: cr.move_to(640, 0); cr.line_to(W, 0); cr.line_to(W, H); cr.line_to(440, H)
        cr.close_path(); cr.clip(); cr.translate(-m - (90 if side == 0 else -90), -m); cr.scale(f, f)
        pat = cairo.SurfacePattern(sm); pat.set_filter(cairo.FILTER_BILINEAR); cr.set_source(pat); cr.paint(); cr.restore()
    cr.set_source_rgba(0.02, 0.02, 0.08, 0.42); cr.paint()                      # darken so numbers stay readable
    for side, col in ((0, tint or PH_C), (1, tint or VN_C)):
        glow(cr, 0 if side == 0 else W, H * 0.55, 900, col, 0.35)
    for w_, a in ((26, 0.25), (12, 0.6), (5, 1.0)):                             # neon divider
        g = cairo.LinearGradient(640, 0, 440, H); g.add_color_stop_rgba(0, *PH_C, a); g.add_color_stop_rgba(0.5, 1, 1, 1, a); g.add_color_stop_rgba(1, *VN_C, a)
        cr.new_path(); cr.move_to(640, 0); cr.line_to(440, H); cr.set_source(g); cr.set_line_width(w_); cr.stroke()
    a = -math.pi / 2 + 0.7 * math.sin(t * 0.7)                                 # sweeping spotlight
    cr.new_path(); cr.move_to(540, 1900); cr.line_to(540 + 2200 * math.cos(a - 0.09), 1900 + 2200 * math.sin(a - 0.09)); cr.line_to(540 + 2200 * math.cos(a + 0.09), 1900 + 2200 * math.sin(a + 0.09)); cr.close_path(); cr.set_source_rgba(1, 1, 0.9, 0.07); cr.fill()
    for q in range(40):                                                         # sparks
        ph = (t * 0.25 + q * 0.137) % 1; x = (q * 131) % W + 30 * math.sin(t + q); y = H - ph * H
        cr.new_path(); cr.arc(x, y, 2.5 + q % 3, 0, 6.283); cr.set_source_rgba(*(PH_C if q % 2 else VN_C), 0.7 * (1 - ph)); cr.fill()
    vignette(cr, 0.5)

# ---------- ad break: Sparkwit ----------
SPARK = {}
def _icon():
    if 'icon' not in SPARK: SPARK['icon'] = cairo.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'sparkwit-icon.png'))
    return SPARK['icon']
def icon_at(cr, x, y, size, rot=0.0):
    ic = _icon(); s = size / ic.get_width(); cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rrect(cr, -256, -256, 512, 512, 110); cr.clip(); cr.translate(-256, -256); cr.set_source_surface(ic, 0, 0); cr.paint(); cr.restore()
def draw_ad(cr, t):
    b = bt('ad'); k0 = ease_out(prog(t, b['start'], b['start'] + 0.35))
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, 0.36, 0.2, 0.95); g.add_color_stop_rgb(0.6, 0.62, 0.25, 0.95); g.add_color_stop_rgb(1, 1, 0.35, 0.55); cr.set_source(g); cr.paint()
    for j in range(30):                                                         # rotating rays + sparkles
        a = j / 30 * 2 * math.pi + t * 0.3; cr.new_path(); cr.move_to(540, 900); cr.line_to(540 + 2400 * math.cos(a), 900 + 2400 * math.sin(a)); cr.line_to(540 + 2400 * math.cos(a + 0.08), 900 + 2400 * math.sin(a + 0.08)); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.06); cr.fill()
    for q in range(26): emoji(cr, '✨', (q * 173) % W, (q * 271 + t * 60) % H, 40 + q % 3 * 14, 0.6)
    rrect(cr, 40, 140, 300, 70, 35); cr.set_source_rgba(0, 0, 0, 0.35); cr.fill(); ptext(cr, 'QUICK BREAK', 190, 188, 34, WHITE, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
    ts = w('ad', 'Sparkwit') - 0.15
    if t >= ts:                                                                 # icon + name slam
        k = pop_k(t, ts, 0.4); icon_at(cr, 540, 470, 300 * k, 0.08 * math.sin(t * 3))
        slam(cr, 'SPARKWIT', 540, 720, 130, WHITE, t, ts + 0.1)
    tk_ = w('ad', 'Quick') - 0.1
    if t < w('ad', 'How') - 0.1 and t >= tk_: slam(cr, 'QUICK BREAK!', 540, 760, 140, WHITE, t, tk_); emoji(cr, '⏸️', 540, 1000, 160 * pop_k(t, tk_, 0.3), 1)
    tq = w('ad', 'wit') - 0.1
    if t < ts and t >= tq: slam(cr, 'HOW QUICK IS YOUR WIT?', 540, 560, 84, WHITE, t, tq, maxw=980)
    tt = w('ad', 'trivia') - 0.1
    if t >= tt:                                                                 # phone mock-up with a geography question
        kk = ease_out(prog(t, tt, tt + 0.45)); y0 = lerp(1900, 1180, kk)
        cr.save(); cr.translate(540, y0); cr.rotate(-0.05)
        rrect(cr, -250, -330, 500, 660, 60); cr.set_source_rgb(0.08, 0.08, 0.14); cr.fill()
        rrect(cr, -228, -306, 456, 612, 44); g2 = cairo.LinearGradient(0, -306, 0, 306); g2.add_color_stop_rgb(0, 0.45, 0.3, 1); g2.add_color_stop_rgb(1, 0.85, 0.35, 0.8); cr.set_source(g2); cr.fill()
        ptext(cr, 'GEOGRAPHY · ×3 🔥'.replace(' 🔥', ''), 0, -250, 30, (1, 0.85, 0.3), 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        rrect(cr, -200, -220, 400, 120, 22); cr.set_source_rgb(1, 1, 1); cr.fill()
        ptext(cr, 'Most islands?', 0, -150, 40, INK, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        for j, (lab, ok) in enumerate((('Indonesia', True), ('Philippines', False), ('Japan', False))):
            yy = -60 + j * 95; pick = ok and t >= tt + 1.0
            rrect(cr, -200, yy - 38, 400, 76, 38); cr.set_source_rgb(*((0.2, 0.8, 0.45) if pick else (1, 1, 1))); cr.fill()
            ptext(cr, lab, 0, yy + 13, 36, WHITE if pick else INK, 1, fam='Poppins ExtraBold', sw=0, shadow=False)
        bar = clamp(1 - (t - tt) / 4.0); rrect(cr, -200, 250, 400 * bar, 16, 8); cr.set_source_rgb(1, 0.85, 0.3); cr.fill()
        cr.restore()
    td = w('ad', 'Download') - 0.1
    if t >= td:
        k = pop_k(t, td, 0.3); pulse = 1 + 0.05 * math.sin(t * 8); cr.save(); cr.translate(540, 1640); cr.scale(k * pulse, k * pulse)
        rrect(cr, -330, -70, 660, 130, 65); cr.set_source_rgb(0.12, 0.85, 0.45); cr.fill(); ptext(cr, 'DOWNLOAD FREE', 0, 22, 64, WHITE, 1, sw=0, shadow=False); cr.restore()
    tb = w('ad', 'bio') - 0.15
    if t >= tb:
        k = pop_k(t, tb, 0.3); chip(cr, 'LINK IN BIO', 540, 1790, 52, WHITE, INK, k, 1)
        emoji(cr, '👆', 820, 1790 + 12 * math.sin(t * 8), 90 * k, 1)
    if t < td: C.draw_captions(cr, t, 1740)
    f = 1 - prog(t, b['start'], b['start'] + 0.15)
    if f > 0: cr.set_source_rgba(1, 1, 1, 0.7 * f); cr.paint()
_rf_ad = render_frame
def render_frame(cr, t):
    b = next((x for x in C.TL['beats'] if x['start'] <= t < x['end']), C.TL['beats'][-1])
    if b['key'] == 'ad': CT[0] = t; draw_ad(cr, t); return
    _rf_ad(cr, t)
