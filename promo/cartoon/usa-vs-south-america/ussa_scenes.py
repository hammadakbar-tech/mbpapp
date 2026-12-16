# =================== USA vs South America: sets, scenes, hook, title, tie ending ===================
def set_sam(cr, t, zoom=1.0):
    """South America: Andes peaks over a rainforest, warm sky, parrots flying past."""
    _sky(cr, (0.98, 0.6, 0.3), (1.0, 0.85, 0.55), (0.12, 0.4, 0.2))
    glow(cr, 800, 650, 520, (1, 0.85, 0.45), 0.7); cr.new_path(); cr.arc(800, 650, 120, 0, 6.283); cr.set_source_rgba(1, 0.96, 0.8, 0.95); cr.fill()
    for layer, (base, col, amp, snow) in enumerate(((1080, (0.55, 0.45, 0.55), 520, True), (1200, (0.38, 0.32, 0.42), 380, True))):
        cr.new_path(); cr.move_to(-100, H); pts = []
        for k in range(12):
            x = -100 + k * 120 + (t * (6 + 6 * layer)) % 120 - 60; y = base - amp * (0.5 + 0.5 * math.sin(k * 2.1 + layer)) * (1 if k % 2 else 0.55)
            pts.append((x, y)); cr.line_to(x, y)
        cr.line_to(1400, H); cr.close_path(); cr.set_source_rgb(*col); cr.fill()
        if snow:
            for x, y in pts:
                if y < base - amp * 0.6: cr.new_path(); cr.move_to(x - 45, y + 55); cr.line_to(x, y); cr.line_to(x + 45, y + 55); cr.line_to(x + 12, y + 42); cr.line_to(x - 12, y + 58); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.92); cr.fill()
    for j in range(16):                                              # rainforest canopy
        x = j * 75 - 20; y = 1300 + 30 * math.sin(j * 1.3); r = 90 + 20 * math.sin(j * 2.1)
        cr.new_path(); cr.arc(x, y, r, 0, 6.283); cr.set_source_rgb(0.1 + 0.03 * (j % 3), 0.42 + 0.05 * (j % 2), 0.18); cr.fill()
    cr.rectangle(-200, 1330, 1500, 800); g = cairo.LinearGradient(0, 1330, 0, H); g.add_color_stop_rgb(0, 0.1, 0.38, 0.16); g.add_color_stop_rgb(1, 0.05, 0.2, 0.08); cr.set_source(g); cr.fill()
    for q in range(4):                                               # parrots
        x = (q * 300 + t * 90) % 1400 - 150; y = 480 + q * 60 + 15 * math.sin(t * 3 + q); f = 14 * math.sin(t * 10 + q)
        cr.new_path(); cr.move_to(x - 24, y - f); cr.line_to(x, y); cr.line_to(x + 24, y - f); cr.set_source_rgb(*((0.9, 0.15, 0.15) if q % 2 else (0.1, 0.6, 0.9))); cr.set_line_width(7); cr.stroke()
    vignette(cr, 0.4)

UV = lambda us, sa: [('USA', us), ('SAM', sa)]
def tag(cr, t, key, word, txt, y=760, size=46):
    tt = at(key, word) - 0.1
    if t >= tt: chip(cr, txt, 540, y, size, GOLD, INK, pop_k(t, tt), 1)
fi = lambda v: f'{v:,.0f}'
def sc_wc_us(cr, t, b, t0, t1): bars2(cr, t, "MEN'S WORLD CUPS", 'FOOTBALL', UV(0, 3), lambda n: kspan(t, 'r1a', 'zero') if n == 'USA' else 0, fi)
def sc_wc_sa(cr, t, b, t0, t1): bars2(cr, t, "MEN'S WORLD CUPS", 'FOOTBALL', UV(0, 3), lambda n: 1 if n == 'USA' else kspan(t, 'r1b', 'three'), fi); tag(cr, t, 'r1b', 'Messi', 'MESSI SAYS HOLA!')
fm = lambda v: f'{v:.2f}M'
def sc_size_sa(cr, t, b, t0, t1): bars2(cr, t, 'SIZE', 'KM²', UV(9.83, 8.51), lambda n: kspan(t, 'r2a', 'eight') if n == 'SAM' else 0, fm)
def sc_size_us(cr, t, b, t0, t1): bars2(cr, t, 'SIZE', 'KM²', UV(9.83, 8.51), lambda n: 1 if n == 'SAM' else kspan(t, 'r2b', 'Nine'), fm); tag(cr, t, 'r2b', 'Bigger', 'BIGGER, BUDDY!')
fmt_m = lambda v: f'{v:,.0f} M'
def sc_mtn_us(cr, t, b, t0, t1): bars2(cr, t, 'TALLEST MOUNTAIN', 'METRES', UV(6190, 6768), lambda n: kspan(t, 'r3a', 'Six') if n == 'USA' else 0, fmt_m); tag(cr, t, 'r3a', 'Denali', 'DENALI')
def sc_mtn_sa(cr, t, b, t0, t1): bars2(cr, t, 'TALLEST MOUNTAIN', 'METRES', UV(6190, 6768), lambda n: 1 if n == 'USA' else kspan(t, 'r3b', 'Six'), fmt_m); tag(cr, t, 'r3b', 'Huascarán', 'HUASCARÁN')
fp = lambda v: f'{v:.0f}M'
def sc_pop_sa(cr, t, b, t0, t1): bars2(cr, t, 'PEOPLE', 'MILLIONS', UV(340, 53), lambda n: kspan(t, 'r4a', 'Fifty') if n == 'SAM' else 0, fp)
def sc_pop_us(cr, t, b, t0, t1): bars2(cr, t, 'PEOPLE', 'MILLIONS', UV(340, 53), lambda n: 1 if n == 'SAM' else kspan(t, 'r4b', 'Three'), fp)
def sc_fall_us(cr, t, b, t0, t1): bars2(cr, t, 'TALLEST WATERFALL', 'METRES', UV(739, 979), lambda n: kspan(t, 'r5a', 'seven') if n == 'USA' else 0, fmt_m); tag(cr, t, 'r5a', 'Yosemite', 'YOSEMITE FALLS')
def sc_fall_sa(cr, t, b, t0, t1):
    bars2(cr, t, 'TALLEST WATERFALL', 'METRES', UV(739, 979), lambda n: 1 if n == 'USA' else kspan(t, 'r5b', 'Nine'), fmt_m)
    if t < at('r5b', 'tallest') - 0.1: tag(cr, t, 'r5b', 'Angel', 'ANGEL FALLS')
    else: tag(cr, t, 'r5b', 'tallest', 'THE TALLEST ON EARTH!')
fk = lambda v: f'{v:,.0f} KM'
def sc_coast_sa(cr, t, b, t0, t1): bars2(cr, t, 'COASTLINE', 'KILOMETRES', UV(19924, 6435), lambda n: kspan(t, 'r6a', 'Six') if n == 'SAM' else 0, fk)
def sc_coast_us(cr, t, b, t0, t1): bars2(cr, t, 'COASTLINE', 'KILOMETRES', UV(19924, 6435), lambda n: 1 if n == 'SAM' else kspan(t, 'r6b', 'twenty'), fk); tag(cr, t, 'r6b', 'Triple', 'TRIPLE!')
fc = lambda v: '~0.01M' if v < 0.05 else f'{v:g}M+'
def sc_coffee_us(cr, t, b, t0, t1): bars2(cr, t, 'COFFEE GROWN', 'MILLION TONNES A YEAR', UV(0.01, 3), lambda n: kspan(t, 'r7a', 'Hawaii') if n == 'USA' else 0, fc); tag(cr, t, 'r7a', 'Hawaii', 'HAWAII')
def sc_coffee_sa(cr, t, b, t0, t1): bars2(cr, t, 'COFFEE GROWN', 'MILLION TONNES A YEAR', UV(0.01, 3), lambda n: 1 if n == 'USA' else kspan(t, 'r7b', 'three'), fc); tag(cr, t, 'r7b', 'Number', 'NUMBER ONE ON EARTH!')
fg = lambda v: '1,000+' if v > 900 else f'{v:.0f}'
def sc_gold_sa(cr, t, b, t0, t1): bars2(cr, t, 'OLYMPIC GOLD', 'SUMMER GAMES, ALL TIME', UV(1105, 2), lambda n: kspan(t, 'r8a', 'two') if n == 'SAM' else 0, fg); tag(cr, t, 'r8a', 'football', 'IN FOOTBALL!')
def sc_gold_us(cr, t, b, t0, t1): bars2(cr, t, 'OLYMPIC GOLD', 'SUMMER GAMES, ALL TIME', UV(1105, 2), lambda n: 1 if n == 'SAM' else kspan(t, 'r8b', 'one'), fg)
fn = lambda v: '400+' if v > 300 else f'{v:.0f}'
def sc_nobel_sa(cr, t, b, t0, t1): bars2(cr, t, 'NOBEL PRIZES', 'ALL TIME (APPROX.)', UV(400, 0), lambda n: kspan(t, 'r7a', 'zero') if n == 'SAM' else 0, fn); tag(cr, t, 'r7a', 'Pelé', 'BUT I HAVE PELÉ!')
def sc_nobel_us(cr, t, b, t0, t1): bars2(cr, t, 'NOBEL PRIZES', 'ALL TIME (APPROX.)', UV(400, 0), lambda n: 1 if n == 'SAM' else kspan(t, 'r7b', 'four'), fn)
SCENE = {'nobel_sa': sc_nobel_sa, 'nobel_us': sc_nobel_us, 'wc_us': sc_wc_us, 'wc_sa': sc_wc_sa, 'size_sa': sc_size_sa, 'size_us': sc_size_us, 'mtn_us': sc_mtn_us, 'mtn_sa': sc_mtn_sa, 'pop_sa': sc_pop_sa, 'pop_us': sc_pop_us,
         'fall_us': sc_fall_us, 'fall_sa': sc_fall_sa, 'coast_sa': sc_coast_sa, 'coast_us': sc_coast_us, 'coffee_us': sc_coffee_us, 'coffee_sa': sc_coffee_sa, 'gold_sa': sc_gold_sa, 'gold_us': sc_gold_us}

SA_CODES = ('ar', 'br', 'pe', 'co', 've', 'cl', 'uy')
def draw_hook(cr, t):
    if t >= bt('title')['start']: return False
    b1, b2, b3 = bt('h1'), bt('h2'), bt('h3')
    if t < b2['start']:
        sh_close(cr, t, b1, 'SAM', 0, b1['end'], 'angry'); ts = w('h1', 'soccer') - 0.1
        if t >= ts: emoji(cr, '⚽', 860, 820, 160 * pop_k(t, ts, 0.3), 1, rot=t * 3)
        return True
    if t < b3['start']:
        sx, sy = shake(t, w('h2', 'ready') - 0.05, 20, 0.4); cr.save(); cr.translate(sx, sy); sh_low(cr, t, b2, 'USA', b2['start'], b2['end'], 'angry'); cr.restore()
        ta = w('h2', 'South') - 0.1
        if t >= ta:
            for j, c in enumerate(SA_CODES): k = pop_k(t, ta + j * 0.06, 0.3); ball(cr, c, 120 + j * 140, 820 + (j % 2) * 60, 60 * k, 'angry', 0, 0)
        streaks(cr, 1 - ease_out(prog(t, b2['start'], b2['start'] + 0.2))); return True
    arena(cr, t); e = ease_out(prog(t, b3['start'], b3['start'] + 0.4))
    ball(cr, 'USA', lerp(-200, 300, e), 1280 - abs(math.sin(t * 5)) * 10, 200, 'angry', 0, 0.8)
    tc = w('h3', 'continent') - 0.1
    if t >= tc:
        for j, c in enumerate(SA_CODES):
            k = ease_out(prog(t, tc + j * 0.06, tc + j * 0.06 + 0.35)); ball(cr, c, lerp(1300, 700 + (j % 3) * 150, k), 1120 + (j // 3) * 150, 70, 'angry', 0, -0.6)
    for j, (word, em, x, y) in enumerate((('Football', '⚽', 260, 820), ('mountains', '🏔️', 540, 760), ('coffee', '☕', 820, 820))):
        tj = w('h3', word) - 0.1
        if t >= tj: emoji(cr, em, x, y + 10 * math.sin(t * 4 + j), 150 * pop_k(t, tj, 0.3), 1)
    ts_ = w('h3', 'superpower') - 0.1
    if t >= ts_: chip(cr, '1 SUPERPOWER vs 1 CONTINENT', 540, 600, 50, GOLD, INK, pop_k(t, ts_), 1)
    g = cairo.LinearGradient(0, 0, 0, 500); g.add_color_stop_rgba(0, 0, 0, 0.05, 0.8); g.add_color_stop_rgba(1, 0, 0, 0.05, 0); cr.rectangle(0, 0, W, 500); cr.set_source(g); cr.fill()
    tw_ = w('h3', 'wins') - 0.1
    if t >= tw_: sx, sy = shake(t, tw_, 16); cr.save(); cr.translate(sx, sy); slam(cr, 'WHO WINS?', 540, 380, 140, WHITE, t, tw_); cr.restore()
    C.draw_captions(cr, t, 1760)
    f = 1 - prog(t, b3['start'], b3['start'] + 0.15)
    if f > 0: cr.set_source_rgba(1, 1, 1, 0.6 * f); cr.paint()
    return True
def draw_title(cr, t):
    b = bt('title')
    cr.save(); cam(cr, push(t, b['start'], b['end'], 1.0, 1.1), 0.03, 540, 1000); arena(cr, t); e = ease_out(prog(t, b['start'], b['start'] + 0.5))
    ball(cr, 'USA', lerp(-200, 280, e), 1440 - abs(math.sin(t * 6)) * 14, 180, 'angry', 0, 0.8)
    for j, c in enumerate(SA_CODES): ball(cr, c, lerp(1300, 640 + (j % 4) * 120, e), 1380 + (j // 4) * 130, 62, 'angry', 0, -0.8)
    cr.restore()
    slam(cr, 'USA', 540, 560, 200, PH_C, t, w('title', 'USA'))
    tv = w('title', 'versus')
    if t >= tv: k = pop_k(t, tv, 0.3); cr.save(); cr.translate(540, 740); cr.scale(k, k); cr.new_path(); cr.arc(0, 0, 100, 0, 2 * math.pi); cr.set_source_rgb(*GOLD[:3]); cr.fill(); ptext(cr, 'VS', 0, 38, 110, INK, 1, sw=0, shadow=False); cr.restore()
    slam(cr, 'SOUTH AMERICA', 540, 950, 130, VN_C, t, w('title', 'South'))
    tg = w('title', 'Eight')
    if t >= tg: sx, sy = shake(t, tg, 14); cr.save(); cr.translate(sx, sy); slam(cr, '8 ROUNDS · 1 WINNER', 540, 1130, 74, WHITE, t, tg); cr.restore()
    streaks(cr, 1 - ease_out(prog(t, b['start'], b['start'] + 0.22)))
def draw_end(cr, t):
    e1, e2, c = bt('e1'), bt('e2'), bt('cta')
    if t < e2['start']:
        sx, sy = shake(t, e1['l0'], 20, 0.4); cr.save(); cam(cr, push(t, e1['start'], e1['end'], 1.0, 1.15), -0.05, 540 + sx, 1100 + sy); set_sam(cr, t); ball(cr, 'SAM', 540, 1290, 290, 'shock', 0, 0); cr.restore()
        bubble(cr, t, e1, 540, 540); nametag(cr, 'SAM', 540, 1640, VN_C)
        if t >= w('e1', 'Five'): ptext(cr, '5 — 3', 540, 820, 130, WHITE, pop_k(t, w('e1', 'Five')), sw=14)
        return
    if t < c['start']:
        h = hop_of(t, e2); cr.save(); cam(cr, push(t, e2['start'], e2['end'], 1.0, 1.12), 0.05, 540, 1100); set_usa(cr, t)
        ball(cr, 'USA', 540, 1260 - h * 50, 300, 'happy', 0.05 * h, 0); cr.restore()
        emoji(cr, '🏆', 860, 900, 150 * pop_k(t, e2['l0'] + 0.1), 1)
        tn = w('e2', 'fight') - 0.1
        if t >= tn: emoji(cr, '🤔', 220, 900, 150 * pop_k(t, tn), 1)
        bubble(cr, t, e2, 540, 540); nametag(cr, 'USA', 540, 1640, PH_C); return
    cr.save(); cam(cr, push(t, c['start'], c['end'], 1.0, 1.06), 0.02, 540, 1000); arena(cr, t)
    ball(cr, 'USA', 540, 1260 - abs(math.sin(t * 6)) * 20, 165, 'happy', 0, 0); emoji(cr, '👑', 540, 1075, 110, 1)
    for j, c_ in enumerate(SA_CODES): ball(cr, c_, (90 + j * 105) if j < 3 else (770 + (j - 3) * 90), 1300 + (j % 2) * 40, 46, 'shock', 0, 0)
    cr.restore()
    tw_ = w('cta', 'wins') - 0.1
    if t >= tw_:
        sx, sy = shake(t, tw_, 16, 0.4); cr.save(); cr.translate(sx, sy); slam(cr, 'USA WINS!', 540, 480, 140, PH_C, t, tw_); cr.restore()
        ptext(cr, '5 — 3', 540, 610, 90, WHITE, pop_k(t, tw_ + 0.2), sw=12)
        if t - tw_ < 1.6:
            dt = t - tw_
            for q in range(70):
                a = (q * 2.39996) % 6.283; sp = 400 + (q * 53) % 700; x = 540 + math.cos(a) * sp * dt; y = 450 + math.sin(a) * sp * dt + 800 * dt * dt
                cr.save(); cr.translate(x, y); cr.rotate(dt * 10 + q); cr.rectangle(-10, -6, 20, 12); cr.set_source_rgba(*(PH_C if q % 3 else (1, 0.2, 0.25)), 1 - dt / 1.6); cr.fill(); cr.restore()
    tn = w('cta', 'next') - 0.1
    if t >= tn:
        kk = pop_k(t, tn); cr.save(); cr.translate(540, 730); cr.scale(kk, kk); ptext(cr, "WHO'S NEXT?", 0, 0, 76, GOLD, 1, sw=10); cr.restore()
        for j, (em, lab) in enumerate((('🏰', 'EUROPE?'), ('🏯', 'ASIA?'), ('🦁', 'AFRICA?'))):
            tj = tn + 0.3 + j * 0.25
            if t < tj: continue
            x = 220 + j * 320; k2 = pop_k(t, tj); emoji(cr, em, x, 840 + 8 * math.sin(t * 4 + j), 100 * k2, 1); ptext(cr, lab, x, 950, 40, WHITE, k2, fam='Poppins ExtraBold', sw=6)
    tc = w('cta', 'Comment') - 0.1
    if t >= tc: chip(cr, 'COMMENT BELOW', 540, 1490, 46, WHITE, INK, pop_k(t, tc), 1)
    ts_ = w('cta', 'subscribe') - 0.1
    if t >= ts_: subscribe_button(cr, t, ts_, 540, 1640)

_rf_base = render_frame
def render_frame(cr, t):
    """Swap the South America slot to this round's rival (flag + name) before drawing the frame."""
    b = next((x for x in C.TL['beats'] if x['start'] <= t < x['end']), C.TL['beats'][-1])
    code = _riv_of_key(b['key']) if b['key'] not in ('e1', 'cta') else 'ar'
    if b['key'][0] == 'c' and b['key'][1:].isdigit(): code = ROUND_RIV[int(b['key'][1:])]
    B.FL['SAM'] = B.FL[code]; SHORT['SAM'] = RIV[code][0]
    _rf_base(cr, t)
