# =================== Australia vs Russia: sets, scenes, hook, title, tie ending ===================
def set_aus(cr, t, zoom=1.0):
    """Outback at sunset: Uluru, red earth, gum trees, hopping kangaroo silhouettes."""
    _sky(cr, (0.98, 0.45, 0.25), (1.0, 0.72, 0.4), (0.62, 0.28, 0.12))
    glow(cr, 780, 700, 520, (1, 0.8, 0.4), 0.7); cr.new_path(); cr.arc(780, 700, 130, 0, 6.283); cr.set_source_rgba(1, 0.92, 0.7, 0.95); cr.fill()
    cr.new_path(); cr.move_to(120, 1180); cr.curve_to(160, 1020, 260, 990, 480, 985); cr.curve_to(700, 985, 820, 1010, 900, 1180); cr.close_path(); cr.set_source_rgb(0.72, 0.28, 0.12); cr.fill()
    for j in range(5): cr.new_path(); cr.move_to(220 + j * 140, 1000); cr.curve_to(230 + j * 140, 1080, 215 + j * 140, 1140, 230 + j * 140, 1180); cr.set_source_rgba(0.5, 0.18, 0.08, 0.6); cr.set_line_width(5); cr.stroke()
    cr.rectangle(-200, 1170, 1500, 900); g = cairo.LinearGradient(0, 1170, 0, H); g.add_color_stop_rgb(0, 0.82, 0.42, 0.2); g.add_color_stop_rgb(1, 0.5, 0.2, 0.08); cr.set_source(g); cr.fill()
    for x in (90, 990):                                              # gum trees
        cr.new_path(); cr.move_to(x - 10, 1250); cr.curve_to(x, 1100, x + 20, 1000, x + 10, 900); cr.set_source_rgb(0.85, 0.82, 0.75); cr.set_line_width(22); cr.stroke()
        for k in range(5): cr.new_path(); cr.arc(x + 10 + (k - 2) * 45, 880 + abs(k - 2) * 25, 60, 0, 6.283); cr.set_source_rgb(0.3, 0.45, 0.25); cr.fill()
    for q in range(3):                                               # kangaroos hopping
        ph = (t * 0.6 + q / 3) % 1; x = -100 + ph * 1300; y = 1300 + q * 40 - 70 * abs(math.sin(ph * math.pi * 6))
        cr.save(); cr.translate(x, y); cr.set_source_rgba(0.25, 0.1, 0.05, 0.85)
        cr.new_path(); cr.arc(0, 0, 26, 0, 6.283); cr.fill(); cr.new_path(); cr.arc(28, -30, 13, 0, 6.283); cr.fill()
        cr.move_to(-20, 10); cr.curve_to(-60, 20, -80, 30, -95, 25); cr.set_line_width(9); cr.stroke(); cr.restore()
    vignette(cr, 0.4)
def set_rus(cr, t, zoom=1.0):
    """Snowy Russian night: aurora, onion domes, snowy pines, falling snow."""
    _sky(cr, (0.02, 0.05, 0.16), (0.08, 0.14, 0.32), (0.75, 0.82, 0.92))
    for j, col in enumerate(((0.2, 1, 0.6), (0.5, 0.4, 1))):
        cr.new_path(); cr.move_to(-100, 520 + j * 90)
        for k in range(12): cr.line_to(-100 + k * 120, 520 + j * 90 + 70 * math.sin(k * 0.8 + t * 0.7 + j))
        cr.set_source_rgba(*col, 0.28); cr.set_line_width(70); cr.stroke()
    x0, base = 640, 1180                                             # onion-dome cathedral
    for dx, h_, r, col in ((-170, 220, 60, (0.15, 0.6, 0.35)), (0, 320, 85, (0.85, 0.2, 0.2)), (170, 220, 60, (0.2, 0.4, 0.85))):
        cr.rectangle(x0 + dx - r * 0.7, base - h_, r * 1.4, h_); cr.set_source_rgb(0.92, 0.88, 0.82); cr.fill()
        cr.new_path(); cr.move_to(x0 + dx - r, base - h_); cr.curve_to(x0 + dx - r * 1.2, base - h_ - r * 1.3, x0 + dx - 6, base - h_ - r * 1.4, x0 + dx, base - h_ - r * 2.0)
        cr.curve_to(x0 + dx + 6, base - h_ - r * 1.4, x0 + dx + r * 1.2, base - h_ - r * 1.3, x0 + dx + r, base - h_); cr.close_path(); cr.set_source_rgb(*col); cr.fill()
    for x in (60, 200, 940, 1060):                                   # snowy pines
        for k in range(4): w_ = 120 - k * 25; cr.new_path(); cr.move_to(x - w_, 1220 - k * 70); cr.line_to(x, 1080 - k * 70); cr.line_to(x + w_, 1220 - k * 70); cr.close_path(); cr.set_source_rgb(0.1, 0.3, 0.2); cr.fill()
    cr.rectangle(-200, 1200, 1500, 900); cr.set_source_rgb(0.92, 0.95, 1); cr.fill()
    for q in range(60):
        x = (q * 97 + 30 * math.sin(t + q)) % 1100; y = (q * 151 + t * 120) % 1950
        cr.new_path(); cr.arc(x, y, 3 + q % 3, 0, 6.283); cr.set_source_rgba(1, 1, 1, 0.85); cr.fill()
    vignette(cr, 0.4)

AR = lambda au, ru: [('Australia', au), ('Russia', ru)]
def tag(cr, t, key, word, txt, y=760, size=46):
    tt = at(key, word) - 0.1
    if t >= tt: chip(cr, txt, 540, y, size, GOLD, INK, pop_k(t, tt), 1)
fm = lambda v: f'{v:.1f}M'
def sc_size_au(cr, t, b, t0, t1): bars2(cr, t, 'SIZE', 'MILLION KM²', AR(7.69, 17.1), lambda n: kspan(t, 'r1a', 'seven') if n == 'Australia' else 0, fm)
def sc_size_ru(cr, t, b, t0, t1): bars2(cr, t, 'SIZE', 'MILLION KM²', AR(7.69, 17.1), lambda n: 1 if n == 'Australia' else kspan(t, 'r1b', 'Seventeen'), fm); tag(cr, t, 'r1b', 'biggest', 'THE BIGGEST ON EARTH!')
fr = lambda v: '0' if v < 1 else f'~{v:.0f}M'
def sc_roo_ru(cr, t, b, t0, t1): bars2(cr, t, 'KANGAROOS', 'MILLIONS (APPROX.)', AR(40, 0), lambda n: kspan(t, 'r2a', 'zero') if n == 'Russia' else 0, fr); tag(cr, t, 'r2a', 'bears', 'BUT I HAVE BEARS!')
def sc_roo_au(cr, t, b, t0, t1): bars2(cr, t, 'KANGAROOS', 'MILLIONS (APPROX.)', AR(40, 0), lambda n: 1 if n == 'Russia' else kspan(t, 'r2b', 'forty'), fr)
fc = lambda v: f'−{v:g}°C'
def sc_cold_au(cr, t, b, t0, t1): bars2(cr, t, 'COLDEST EVER', 'DEGREES BELOW ZERO', AR(23, 67.7), lambda n: kspan(t, 'r3a', 'twenty') if n == 'Australia' else 0, fc)
def sc_cold_ru(cr, t, b, t0, t1): bars2(cr, t, 'COLDEST EVER', 'DEGREES BELOW ZERO', AR(23, 67.7), lambda n: 1 if n == 'Australia' else kspan(t, 'r3b', 'sixty'), fc); tag(cr, t, 'r3b', 'Oymyakon', 'OYMYAKON')
fy = lambda v: f'{v:g}'
def sc_life_ru(cr, t, b, t0, t1): bars2(cr, t, 'LIFE EXPECTANCY', 'YEARS', AR(83.1, 73.2), lambda n: kspan(t, 'r4a', 'seventy') if n == 'Russia' else 0, fy)
def sc_life_au(cr, t, b, t0, t1): bars2(cr, t, 'LIFE EXPECTANCY', 'YEARS', AR(83.1, 73.2), lambda n: 1 if n == 'Russia' else kspan(t, 'r4b', 'eighty'), fy)
def sc_tz_au(cr, t, b, t0, t1): bars2(cr, t, 'TIME ZONES', '', AR(3, 11), lambda n: kspan(t, 'r5a', 'three') if n == 'Australia' else 0, fy); tag(cr, t, 'r5a', 'mainland', 'ON THE MAINLAND')
def sc_tz_ru(cr, t, b, t0, t1): bars2(cr, t, 'TIME ZONES', '', AR(3, 11), lambda n: 1 if n == 'Australia' else kspan(t, 'r5b', 'Eleven'), fy); tag(cr, t, 'r5b', 'most', 'THE MOST OF ANY COUNTRY!')
fp = lambda v: f'~{v:g}%' if v else '0%'
def sc_reef_ru(cr, t, b, t0, t1): bars2(cr, t, 'CORAL REEFS', "% OF THE WORLD'S REEFS", AR(17, 0), lambda n: kspan(t, 'r6a', 'Zero') if n == 'Russia' else 0, fp); tag(cr, t, 'r6a', 'cold', 'TOO COLD!')
def sc_reef_au(cr, t, b, t0, t1): bars2(cr, t, 'CORAL REEFS', "% OF THE WORLD'S REEFS", AR(17, 0), lambda n: 1 if n == 'Russia' else kspan(t, 'r6b', 'seventeen'), fp); tag(cr, t, 'r6b', 'Great', 'THE GREAT BARRIER REEF!')
fl = lambda v: f'{v:,.0f} M' if v > 500 else f'~{v:.0f} M'
def sc_lake_au(cr, t, b, t0, t1): bars2(cr, t, 'DEEPEST LAKE', 'METRES', AR(160, 1642), lambda n: kspan(t, 'r7a', 'one') if n == 'Australia' else 0, fl)
def sc_lake_ru(cr, t, b, t0, t1): bars2(cr, t, 'DEEPEST LAKE', 'METRES', AR(160, 1642), lambda n: 1 if n == 'Australia' else kspan(t, 'r7b', 'One'), fl); tag(cr, t, 'r7b', 'Baikal', 'LAKE BAIKAL');
def sc_cric_ru(cr, t, b, t0, t1): bars2(cr, t, 'CRICKET WORLD CUPS', "MEN'S ODI", AR(6, 0), lambda n: kspan(t, 'r8a', 'Zero') if n == 'Russia' else 0, fy); tag(cr, t, 'r8a', 'hockey', 'I PREFER HOCKEY!')
def sc_cric_au(cr, t, b, t0, t1): bars2(cr, t, 'CRICKET WORLD CUPS', "MEN'S ODI", AR(6, 0), lambda n: 1 if n == 'Russia' else kspan(t, 'r8b', 'Six'), fy); tag(cr, t, 'r8b', 'most', 'THE MOST EVER!')
SCENE = {'size_au': sc_size_au, 'size_ru': sc_size_ru, 'roo_ru': sc_roo_ru, 'roo_au': sc_roo_au, 'cold_au': sc_cold_au, 'cold_ru': sc_cold_ru,
         'life_ru': sc_life_ru, 'life_au': sc_life_au, 'tz_au': sc_tz_au, 'tz_ru': sc_tz_ru, 'reef_ru': sc_reef_ru, 'reef_au': sc_reef_au,
         'lake_au': sc_lake_au, 'lake_ru': sc_lake_ru, 'cric_ru': sc_cric_ru, 'cric_au': sc_cric_au}

def draw_hook(cr, t):
    if t >= bt('title')['start']: return False
    b1, b2, b3 = bt('h1'), bt('h2'), bt('h3')
    if t < b2['start']:
        sh_close(cr, t, b1, 'Russia', 0, b1['end'], 'angry'); tw_ = w('h1', 'twice') - 0.1
        if t >= tw_: chip(cr, '2× BIGGER', 540, 820, 70, GOLD, INK, pop_k(t, tw_), 1)
        return True
    if t < b3['start']:
        sx, sy = shake(t, w('h2', 'kangaroos') - 0.05, 20, 0.4); cr.save(); cr.translate(sx, sy); sh_low(cr, t, b2, 'Australia', b2['start'], b2['end'], 'angry'); cr.restore()
        tk = w('h2', 'kangaroos') - 0.1
        if t >= tk: emoji(cr, '🦘', 860, 820, 170 * pop_k(t, tk, 0.3), 1)
        streaks(cr, 1 - ease_out(prog(t, b2['start'], b2['start'] + 0.2))); return True
    arena(cr, t); e = ease_out(prog(t, b3['start'], b3['start'] + 0.4))
    ball(cr, 'Russia', lerp(1280, 760, e), 1280 - abs(math.sin(t * 5 + 1)) * 10, 230, 'angry', 0, -0.8)
    ti = w('h3', 'island') - 0.1
    if t >= ti: ball(cr, 'Australia', lerp(-200, 300, ease_out(prog(t, ti, ti + 0.4))), 1300 - abs(math.sin(t * 5)) * 10, 170, 'angry', 0, 0.8)
    tb = w('h3', 'biggest') - 0.1
    if t >= tb: chip(cr, 'BIGGEST COUNTRY', 760, 980, 44, WHITE, INK, pop_k(t, tb), 1)
    for word, em, x in (('Snow', '❄️', 760), ('sunshine', '☀️', 300)):
        tj = w('h3', word) - 0.1
        if t >= tj: emoji(cr, em, x, 760 + 10 * math.sin(t * 4), 150 * pop_k(t, tj, 0.3), 1)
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
    ball(cr, 'Australia', lerp(-200, 290, e), 1440 - abs(math.sin(t * 6)) * 14, 190, 'angry', 0, 0.8); ball(cr, 'Russia', lerp(1280, 790, e), 1440 - abs(math.sin(t * 6 + 1)) * 14, 190, 'angry', 0, -0.8)
    cr.restore()
    slam(cr, 'AUSTRALIA', 540, 560, 150, PH_C, t, w('title', 'Australia'))
    tv = w('title', 'versus')
    if t >= tv: k = pop_k(t, tv, 0.3); cr.save(); cr.translate(540, 740); cr.scale(k, k); cr.new_path(); cr.arc(0, 0, 100, 0, 2 * math.pi); cr.set_source_rgb(*GOLD[:3]); cr.fill(); ptext(cr, 'VS', 0, 38, 110, INK, 1, sw=0, shadow=False); cr.restore()
    slam(cr, 'RUSSIA', 540, 960, 180, VN_C, t, w('title', 'Russia'))
    tg = w('title', 'Eight')
    if t >= tg: sx, sy = shake(t, tg, 14); cr.save(); cr.translate(sx, sy); slam(cr, '8 ROUNDS · 1 WINNER', 540, 1150, 74, WHITE, t, tg); cr.restore()
    streaks(cr, 1 - ease_out(prog(t, b['start'], b['start'] + 0.22)))
def draw_end(cr, t):
    e1, e2, c = bt('e1'), bt('e2'), bt('cta')
    if t < e2['start']:
        sx, sy = shake(t, e1['l0'], 20, 0.4); cr.save(); cam(cr, push(t, e1['start'], e1['end'], 1.0, 1.15), -0.05, 540 + sx, 1100 + sy); set_rus(cr, t); ball(cr, 'Russia', 540, 1290, 290, 'shock', 0, 0); cr.restore()
        bubble(cr, t, e1, 540, 540); nametag(cr, 'Russia', 540, 1640, VN_C)
        tf = w('e1', 'Four')
        if t >= tf: ptext(cr, '4 — 4', 540, 820, 130, WHITE, pop_k(t, tf), sw=14)
        return
    if t < c['start']:
        h = hop_of(t, e2); cr.save(); cam(cr, push(t, e2['start'], e2['end'], 1.0, 1.12), 0.05, 540, 1100); set_aus(cr, t)
        ball(cr, 'Australia', 540, 1260 - h * 50, 300, 'happy', 0.05 * h, 0); cr.restore()
        td = w('e2', 'viewers') - 0.1
        if t >= td: emoji(cr, '🗳️', 220, 900, 150 * pop_k(t, td), 1)
        bubble(cr, t, e2, 540, 540); nametag(cr, 'Australia', 540, 1640, PH_C); return
    cr.save(); cam(cr, push(t, c['start'], c['end'], 1.0, 1.06), 0.02, 540, 1000); arena(cr, t)
    for n, x, lk in (('Australia', 290, 0.8), ('Russia', 790, -0.8)): ball(cr, n, x, 1280 - abs(math.sin(t * 5 + x)) * 10, 170, 'angry', 0, lk)
    emoji(cr, '⚡', 540, 1280, 140, 1, rot=0.2 * math.sin(t * 10)); cr.restore()
    sx, sy = shake(t, c['start'], 16, 0.4); cr.save(); cr.translate(sx, sy); slam(cr, "IT'S A TIE!", 540, 470, 140, GOLD, t, c['start']); cr.restore()
    ptext(cr, 'AUSTRALIA', 230, 590, 48, PH_C, 1, sw=8); ptext(cr, '4 — 4', 540, 600, 84, WHITE, 1, sw=10); ptext(cr, 'RUSSIA', 860, 590, 54, VN_C, 1, sw=8)
    tp = w('cta', 'pick') - 0.1
    if t >= tp:
        kk = pop_k(t, tp); cr.save(); cr.translate(540, 730); cr.scale(kk, kk); ptext(cr, 'YOU PICK THE TIEBREAKER', 0, 0, 66, WHITE, 1, sw=9); cr.restore()
        for j, (em, lab) in enumerate((('🏒', 'SPORT?'), ('🍔', 'FOOD?'), ('🐻', 'ANIMALS?'))):
            tj = tp + 0.4 + j * 0.25
            if t < tj: continue
            x = 220 + j * 320; k2 = pop_k(t, tj); emoji(cr, em, x, 880 + 8 * math.sin(t * 4 + j), 120 * k2, 1); ptext(cr, lab, x, 1010, 40, GOLD, k2, fam='Poppins ExtraBold', sw=6)
    tc = w('cta', 'Comment') - 0.1
    if t >= tc: chip(cr, 'COMMENT THE TIEBREAKER', 540, 1460, 46, WHITE, INK, pop_k(t, tc), 1)
    ts_ = w('cta', 'subscribe') - 0.1
    if t >= ts_: subscribe_button(cr, t, ts_, 540, 1640)
