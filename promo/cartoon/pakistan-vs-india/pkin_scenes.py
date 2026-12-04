# =================== Pakistan vs India: sets, scenes, hook, title, tie ending ===================
def set_pakistan(cr, t, zoom=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.22, 0.16); g.add_color_stop_rgb(0.45, 0.35, 0.62, 0.5); g.add_color_stop_rgb(0.62, 0.85, 0.92, 0.85); g.add_color_stop_rgb(1, 0.2, 0.5, 0.25); cr.set_source(g); cr.paint()
    cr.new_path(); cr.arc(800, 560, 95, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.95); cr.fill()            # crescent moon
    cr.new_path(); cr.arc(835, 535, 85, 0, 2 * math.pi); cr.set_source_rgb(0.12, 0.34, 0.26); cr.fill()
    for j in range(5):                                                                                          # snowy Karakoram peaks
        x = -60 + j * 280; h_ = 430 + 120 * math.sin(j * 1.7)
        cr.new_path(); cr.move_to(x - 260, 1250); cr.line_to(x, 1250 - h_); cr.line_to(x + 260, 1250); cr.close_path(); cr.set_source_rgb(0.42, 0.45, 0.55); cr.fill()
        cr.new_path(); cr.move_to(x - 70, 1250 - h_ * 0.72); cr.line_to(x, 1250 - h_); cr.line_to(x + 70, 1250 - h_ * 0.72); cr.close_path(); cr.set_source_rgb(0.97, 0.98, 1); cr.fill()
    cr.rectangle(-200, 1240, 1500, 900); cr.set_source_rgb(0.18, 0.5, 0.24); cr.fill()
    for j in range(14): cr.new_path(); cr.arc((j * 97) % 1080, 1300 + (j * 53) % 300, 10, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.5); cr.fill()
def set_india(cr, t, zoom=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.98, 0.55, 0.22); g.add_color_stop_rgb(0.55, 1.0, 0.78, 0.45); g.add_color_stop_rgb(1, 0.6, 0.35, 0.25); cr.set_source(g); cr.paint()
    cr.new_path(); cr.arc(300, 820, 140, 0, 2 * math.pi); cr.set_source_rgba(1, 0.95, 0.8, 0.9); cr.fill()
    x0, base = 760, 1320
    cr.rectangle(x0 - 210, base - 260, 420, 260); cr.set_source_rgb(0.98, 0.94, 0.9); cr.fill()
    cr.new_path(); cr.move_to(x0 - 130, base - 260); cr.curve_to(x0 - 190, base - 480, x0 - 20, base - 520, x0, base - 600); cr.curve_to(x0 + 20, base - 520, x0 + 190, base - 480, x0 + 130, base - 260); cr.close_path(); cr.fill()
    for dx in (-290, 290): cr.rectangle(x0 + dx - 18, base - 480, 36, 480); cr.fill(); cr.new_path(); cr.arc(x0 + dx, base - 480, 26, math.pi, 2 * math.pi); cr.fill()
    cr.rectangle(x0 - 60, base - 160, 120, 160); cr.set_source_rgb(0.85, 0.75, 0.68); cr.fill()
    cr.rectangle(-200, base, 1500, 800); cr.set_source_rgb(0.72, 0.45, 0.3); cr.fill()
    for j in range(10): cr.new_path(); cr.arc(80 + j * 110, base + 60 + (j % 2) * 30, 14, 0, 2 * math.pi); cr.set_source_rgba(1, 0.6, 0.1, 0.8); cr.fill()

PK_IN = lambda pk, ind: [('Pakistan', pk), ('India', ind)]
def bars2(cr, t, title, sub, vals, kfun, fmt):
    """Shorter bars than the base engine, so the callout tag under the title never covers a number."""
    arena(cr, t); label(cr, title, 540, 600, 72, WHITE); ptext(cr, sub, 540, 680, 30, WHITE, 0.75, fam='Poppins ExtraBold', sw=5)
    vmax = max(v for _, v in vals)
    for j, (n, v) in enumerate(vals):
        k = kfun(n); x = 330 + j * 420
        if k <= 0: ball(cr, n, x, 1290, 62, 'happy', 0, 0); continue
        hh = max(12, 290 * v / vmax * k); rrect(cr, x - 120, 1200 - hh, 240, hh, 22); cr.set_source_rgb(*col_of(n)); cr.fill_preserve(); cr.set_source_rgb(1, 1, 1); cr.set_line_width(5); cr.stroke()
        ptext(cr, fmt(v), x, 1200 - hh - 28, 64, WHITE, clamp(k * 2), sw=8); ball(cr, n, x, 1290, 62, 'happy', 0, 0)
def tag(cr, t, key, word, txt, y=760, size=46):
    tt = at(key, word) - 0.1
    if t >= tt: chip(cr, txt, 540, y, size, GOLD, INK, pop_k(t, tt), 1)
def fmt_pop(v): return f'{v / 1000:.2f}B' if v >= 1000 else f'{v:.0f}M'
def sc_pop_pk(cr, t, b, t0, t1): bars2(cr, t, 'PEOPLE', 'MILLIONS', PK_IN(240, 1460), lambda n: kspan(t, 'r1a', 'Two') if n == 'Pakistan' else 0, fmt_pop)
def sc_pop_in(cr, t, b, t0, t1):
    bars2(cr, t, 'PEOPLE', 'MILLIONS', PK_IN(240, 1460), lambda n: 1 if n == 'Pakistan' else kspan(t, 'r1b', 'One'), fmt_pop); tag(cr, t, 'r1b', 'most', 'THE MOST PEOPLE ON EARTH')
def sc_squash_in(cr, t, b, t0, t1):
    set_india(cr, t); cr.set_source_rgba(0, 0, 0.05, 0.35); cr.paint()
    emoji(cr, '🎾', 540, 1050, 260 * pop_k(t, t0 + 0.05), 1); label(cr, 'SQUASH', 540, 620, 130, VN_C)
def sc_squash_pk(cr, t, b, t0, t1):
    bars2(cr, t, 'SQUASH WORLD OPEN', 'MEN’S TITLES, ALL TIME', PK_IN(14, 0), lambda n: kspan(t, 'r2b', 'fourteen') if n == 'Pakistan' else 1, lambda v: f'{v:g}')
    tag(cr, t, 'r2b', 'Jahangir', 'JAHANGIR KHAN ALONE: 6')
def fmt_km(v): return f'{v / 1000:.2f}M' if v >= 1000 else f'{v:.0f}K'
def sc_size_pk(cr, t, b, t0, t1): bars2(cr, t, 'SIZE', 'KM²', PK_IN(796, 3287), lambda n: kspan(t, 'r3a', 'eight') if n == 'Pakistan' else 0, fmt_km)
def sc_size_in(cr, t, b, t0, t1):
    bars2(cr, t, 'SIZE', 'KM²', PK_IN(796, 3287), lambda n: 1 if n == 'Pakistan' else kspan(t, 'r3b', 'Three'), fmt_km); tag(cr, t, 'r3b', 'Four', '4× BIGGER')
def sc_age_in(cr, t, b, t0, t1): bars2(cr, t, 'MEDIAN AGE', 'YOUNGER WINS', PK_IN(23, 30), lambda n: kspan(t, 'r4a', 'thirty') if n == 'India' else 0, lambda v: f'{v:g}')
def sc_age_pk(cr, t, b, t0, t1):
    bars2(cr, t, 'MEDIAN AGE', 'YOUNGER WINS', PK_IN(23, 30), lambda n: 1 if n == 'India' else kspan(t, 'r4b', 'twenty'), lambda v: f'{v:g}'); tag(cr, t, 'r4b', 'Young', 'YOUNG AND FAST!')
def sc_mango_pk(cr, t, b, t0, t1):
    bars2(cr, t, 'MANGOES GROWN', 'MILLION TONNES A YEAR', PK_IN(2.8, 26.3), lambda n: kspan(t, 'r5a', 'three') if n == 'Pakistan' else 0, lambda v: f'{v:g}M')
    tag(cr, t, 'r5a', 'sweetest', 'THE SWEETEST!')
def sc_mango_in(cr, t, b, t0, t1):
    bars2(cr, t, 'MANGOES GROWN', 'MILLION TONNES A YEAR', PK_IN(2.8, 26.3), lambda n: 1 if n == 'Pakistan' else kspan(t, 'r5b', 'twenty'), lambda v: f'{v:g}M')
    tag(cr, t, 'r5b', 'Number', 'NUMBER ONE ON EARTH')
def sc_hockey_in(cr, t, b, t0, t1): bars2(cr, t, 'HOCKEY WORLD CUPS', 'MEN', PK_IN(4, 1), lambda n: kspan(t, 'r6a', 'once') if n == 'India' else 0, lambda v: f'{v:g}')
def sc_hockey_pk(cr, t, b, t0, t1):
    bars2(cr, t, 'HOCKEY WORLD CUPS', 'MEN', PK_IN(4, 1), lambda n: 1 if n == 'India' else kspan(t, 'r6b', 'four'), lambda v: f'{v:g}')
    tag(cr, t, 'r6b', 'most', 'THE MOST EVER!')
def space(cr, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.01, 0.01, 0.06); g.add_color_stop_rgb(1, 0.05, 0.04, 0.16); cr.set_source(g); cr.paint()
    for q in range(80): cr.new_path(); cr.arc((q * 137) % W, (q * 241) % H, 1.5 + q % 3, 0, 6.3); cr.set_source_rgba(1, 1, 1, 0.4 + 0.4 * math.sin(t * 2 + q)); cr.fill()
def moon(cr, x, y, r):
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r); g.add_color_stop_rgb(0, 0.95, 0.95, 0.92); g.add_color_stop_rgb(1, 0.6, 0.6, 0.62)
    cr.new_path(); cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(g); cr.fill()
    for (dx, dy, rr) in ((-0.3, -0.2, 0.15), (0.25, 0.1, 0.2), (-0.1, 0.4, 0.1), (0.35, -0.35, 0.08)): cr.new_path(); cr.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); cr.set_source_rgba(0.45, 0.45, 0.5, 0.5); cr.fill()
def sc_moon_pk(cr, t, b, t0, t1):
    space(cr, t); moon(cr, 540, 1050, 230); a = (t - t0) * 1.6
    emoji(cr, '🛰️', 540 + 360 * math.cos(a), 1050 + 140 * math.sin(a), 110, 1)
    label(cr, 'AROUND THE MOON', 540, 600, 96, PH_C)
def sc_moon_in(cr, t, b, t0, t1):
    space(cr, t); moon(cr, 540, 1500, 520); tl = at('r7b', 'landed') - 0.2; k = ease_out(prog(t, tl, tl + 1.0))
    emoji(cr, '🚀', 540, lerp(700, 1000, k), 150, 1, rot=math.pi if k < 1 else math.pi)
    label(cr, 'LANDED ON THE MOON!', 540, 600, 90, VN_C); tag(cr, t, 'r7b', 'Near', 'NEAR THE SOUTH POLE', 700, 50); tag(cr, t, 'r7b', 'First', 'FIRST EVER!', 790, 50)
def sc_salt_in(cr, t, b, t0, t1):
    ocean(cr, t); emoji(cr, '🌊', 380, 1080, 230 * pop_k(t, t0 + 0.05), 1); emoji(cr, '🧂', 720, 1080, 200 * pop_k(t, t0 + 0.3), 1)
    label(cr, 'SEA SALT', 540, 620, 130, VN_C)
def sc_salt_pk(cr, t, b, t0, t1):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.35, 0.1, 0.18); g.add_color_stop_rgb(1, 0.85, 0.45, 0.5); cr.set_source(g); cr.paint()
    for q in range(16):
        k = pop_k(t, t0 + q * 0.05, 0.3); x = 120 + (q % 4) * 280; y = 960 + (q // 4) * 150; s_ = (60 + (q * 17) % 40) * k
        cr.new_path(); cr.move_to(x, y - s_); cr.line_to(x + s_ * 0.8, y - s_ * 0.2); cr.line_to(x + s_ * 0.5, y + s_ * 0.8); cr.line_to(x - s_ * 0.6, y + s_ * 0.7); cr.line_to(x - s_ * 0.9, y - s_ * 0.1); cr.close_path()
        cr.set_source_rgba(1, 0.72 - 0.02 * (q % 4), 0.76, 0.95); cr.fill_preserve(); cr.set_source_rgba(1, 1, 1, 0.6); cr.set_line_width(4); cr.stroke()
    label(cr, 'PINK HIMALAYAN SALT', 540, 600, 86, (1, 0.75, 0.8)); tag(cr, t, 'r8b', 'second', 'SECOND BIGGEST SALT MINE ON EARTH', 700, 42)
SCENE = {'pop_pk': sc_pop_pk, 'pop_in': sc_pop_in, 'squash_in': sc_squash_in, 'squash_pk': sc_squash_pk, 'size_pk': sc_size_pk, 'size_in': sc_size_in,
         'age_in': sc_age_in, 'age_pk': sc_age_pk, 'mango_pk': sc_mango_pk, 'mango_in': sc_mango_in, 'hockey_in': sc_hockey_in, 'hockey_pk': sc_hockey_pk,
         'moon_pk': sc_moon_pk, 'moon_in': sc_moon_in, 'salt_in': sc_salt_in, 'salt_pk': sc_salt_pk}

def draw_hook(cr, t):
    if t >= bt('title')['start']: return False
    b1, b2, b3 = bt('h1'), bt('h2'), bt('h3')
    if t < b2['start']:
        sh_close(cr, t, b1, 'Pakistan', 0, b1['end'], 'angry'); tl = w('h1', 'lose')
        if t >= tl: emoji(cr, '😏', 860, 820, 150 * pop_k(t, tl, 0.3), 1)
        return True
    if t < b3['start']:
        sx, sy = shake(t, w('h2', 'everything') - 0.05, 20, 0.4); cr.save(); cr.translate(sx, sy); sh_low(cr, t, b2, 'India', b2['start'], b2['end'], 'angry'); cr.restore()
        streaks(cr, 1 - ease_out(prog(t, b2['start'], b2['start'] + 0.2))); return True
    arena(cr, t); e = ease_out(prog(t, b3['start'], b3['start'] + 0.4))
    ball(cr, 'Pakistan', lerp(-200, 290, e), 1300 - abs(math.sin(t * 5)) * 10, 170, 'angry', 0, 0.8); ball(cr, 'India', lerp(1280, 790, e), 1300 - abs(math.sin(t * 5 + 1)) * 10, 190, 'angry', 0, -0.8)
    tn = w('h3', 'Neighbours') - 0.1
    if t >= tn: emoji(cr, '🤝', 540, 1300, 120 * pop_k(t, tn, 0.3), 1)
    tc = w('h3', 'Cricket') - 0.1
    if t >= tc: emoji(cr, '🏏', 540, 980, 170 * pop_k(t, tc, 0.3), 1, rot=0.2 * math.sin(t * 6))
    tp = w('h3', 'Two') - 0.1
    if t >= tp: slam(cr, '240M', 290, 760, 110, PH_C, t, tp)
    ti = w('h3', 'One') - 0.1
    if t >= ti: slam(cr, '1.46B', 790, 760, 110, VN_C, t, ti)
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
    ball(cr, 'Pakistan', lerp(-200, 290, e), 1440 - abs(math.sin(t * 6)) * 14, 190, 'angry', 0, 0.8); ball(cr, 'India', lerp(1280, 790, e), 1440 - abs(math.sin(t * 6 + 1)) * 14, 190, 'angry', 0, -0.8)
    cr.restore()
    slam(cr, 'PAKISTAN', 540, 560, 160, PH_C, t, w('title', 'Pakistan'))
    tv = w('title', 'versus')
    if t >= tv: k = pop_k(t, tv, 0.3); cr.save(); cr.translate(540, 740); cr.scale(k, k); cr.new_path(); cr.arc(0, 0, 100, 0, 2 * math.pi); cr.set_source_rgb(*GOLD[:3]); cr.fill(); ptext(cr, 'VS', 0, 38, 110, INK, 1, sw=0, shadow=False); cr.restore()
    slam(cr, 'INDIA', 540, 960, 190, VN_C, t, w('title', 'India'))
    tg = w('title', 'Eight')
    if t >= tg: sx, sy = shake(t, tg, 14); cr.save(); cr.translate(sx, sy); slam(cr, '8 ROUNDS · 1 WINNER', 540, 1150, 74, WHITE, t, tg); cr.restore()
    streaks(cr, 1 - ease_out(prog(t, b['start'], b['start'] + 0.22)))
def draw_end(cr, t):
    e1, e2, c = bt('e1'), bt('e2'), bt('cta')
    if t < e2['start']:
        sx, sy = shake(t, e1['l0'], 20, 0.4); cr.save(); cam(cr, push(t, e1['start'], e1['end'], 1.0, 1.15), -0.05, 540 + sx, 1100 + sy); set_india(cr, t); ball(cr, 'India', 540, 1290, 290, 'shock', 0, 0); cr.restore()
        bubble(cr, t, e1, 540, 540); nametag(cr, 'India', 540, 1640, VN_C)
        ptext(cr, '4 — 4', 540, 820, 130, WHITE, pop_k(t, w('e1', 'Four')), sw=14) if t >= w('e1', 'Four') else None; return
    if t < c['start']:
        h = hop_of(t, e2); cr.save(); cam(cr, push(t, e2['start'], e2['end'], 1.0, 1.12), 0.05, 540, 1100); set_pakistan(cr, t)
        ball(cr, 'Pakistan', 540, 1260 - h * 50, 300, 'happy', 0.05 * h, 0); cr.restore()
        td = w('e2', 'viewers') - 0.1
        if t >= td: emoji(cr, '🗳️', 220, 900, 150 * pop_k(t, td), 1)
        bubble(cr, t, e2, 540, 540); nametag(cr, 'Pakistan', 540, 1640, PH_C); return
    cr.save(); cam(cr, push(t, c['start'], c['end'], 1.0, 1.06), 0.02, 540, 1000); arena(cr, t)
    for n, x, lk in (('Pakistan', 290, 0.8), ('India', 790, -0.8)): ball(cr, n, x, 1280 - abs(math.sin(t * 5 + x)) * 10, 170, 'angry', 0, lk)
    emoji(cr, '⚡', 540, 1280, 140, 1, rot=0.2 * math.sin(t * 10)); cr.restore()
    sx, sy = shake(t, c['start'], 16, 0.4); cr.save(); cr.translate(sx, sy); slam(cr, "IT'S A TIE!", 540, 470, 140, GOLD, t, c['start']); cr.restore()
    ptext(cr, 'PAKISTAN', 230, 590, 50, PH_C, 1, sw=8); ptext(cr, '4 — 4', 540, 600, 84, WHITE, 1, sw=10); ptext(cr, 'INDIA', 860, 590, 56, VN_C, 1, sw=8)
    tp = w('cta', 'pick') - 0.1
    if t >= tp:
        kk = pop_k(t, tp); cr.save(); cr.translate(540, 730); cr.scale(kk, kk); ptext(cr, 'YOU PICK THE TIEBREAKER', 0, 0, 66, WHITE, 1, sw=9); cr.restore()
        for j, (em, lab) in enumerate((('🏏', 'CRICKET?'), ('🍛', 'FOOD?'), ('🎬', 'MOVIES?'))):
            tj = tp + 0.4 + j * 0.25
            if t < tj: continue
            x = 220 + j * 320; k2 = pop_k(t, tj); emoji(cr, em, x, 880 + 8 * math.sin(t * 4 + j), 120 * k2, 1); ptext(cr, lab, x, 1010, 40, GOLD, k2, fam='Poppins ExtraBold', sw=6)
    tc = w('cta', 'Comment') - 0.1
    if t >= tc: chip(cr, 'COMMENT THE TIEBREAKER', 540, 1460, 46, WHITE, INK, pop_k(t, tc), 1)
    ts_ = w('cta', 'subscribe') - 0.1
    if t >= ts_: subscribe_button(cr, t, ts_, 540, 1640)
