def set_nz(cr, t, zoom=1.0):
    """New Zealand: snowy Southern Alps over a turquoise lake, green hills with sheep."""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(0.5, 0.82, 0.92, 1.0); g.add_color_stop_rgb(1, 0.2, 0.5, 0.3); cr.set_source(g); cr.paint()
    for k in range(6):
        x = -80 + k * 230; h_ = 420 + 140 * math.sin(k * 1.7)
        cr.new_path(); cr.move_to(x - 260, 1150); cr.line_to(x, 1150 - h_); cr.line_to(x + 260, 1150); cr.close_path(); cr.set_source_rgb(0.42, 0.46, 0.58); cr.fill()
        cr.new_path(); cr.move_to(x - 80, 1150 - h_ * 0.7); cr.line_to(x, 1150 - h_); cr.line_to(x + 80, 1150 - h_ * 0.7); cr.close_path(); cr.set_source_rgb(0.97, 0.98, 1); cr.fill()
    cr.rectangle(-200, 1140, 1500, 140); cr.set_source_rgb(0.25, 0.75, 0.8); cr.fill()
    for j in range(10): cr.rectangle((j * 137 + t * 30) % 1200 - 60, 1170 + (j % 3) * 30, 90, 4); cr.set_source_rgba(1, 1, 1, 0.5); cr.fill()
    cr.new_path(); cr.move_to(-200, 1280); cr.curve_to(300, 1220, 700, 1300, 1300, 1250); cr.line_to(1300, 2100); cr.line_to(-200, 2100); cr.close_path(); cr.set_source_rgb(0.3, 0.62, 0.3); cr.fill()
    for j in range(7):
        x = 80 + j * 150; y = 1400 + (j % 2) * 50
        for dx, dy, r in ((0, 0, 22), (18, -6, 20), (-18, -6, 20), (0, -14, 20)): cr.new_path(); cr.arc(x + dx, y + dy, r, 0, 6.283); cr.set_source_rgb(0.97, 0.97, 0.95); cr.fill()
        cr.new_path(); cr.arc(x + 26, y - 4, 10, 0, 6.283); cr.set_source_rgb(0.15, 0.15, 0.18); cr.fill()
def set_uk(cr, t, zoom=1.0):
    """UK: grey-blue sky, rain, red phone box and a clock tower silhouette."""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.42, 0.48, 0.6); g.add_color_stop_rgb(0.6, 0.62, 0.66, 0.74); g.add_color_stop_rgb(1, 0.25, 0.27, 0.32); cr.set_source(g); cr.paint()
    cr.set_source_rgb(0.3, 0.3, 0.36); cr.rectangle(700, 520, 150, 800); cr.fill(); cr.new_path(); cr.move_to(690, 520); cr.line_to(775, 340); cr.line_to(860, 520); cr.close_path(); cr.fill()
    cr.new_path(); cr.arc(775, 610, 55, 0, 6.283); cr.set_source_rgb(0.95, 0.9, 0.7); cr.fill()
    cr.set_source_rgb(0.2, 0.2, 0.25); cr.move_to(775, 610); cr.line_to(775, 572); cr.move_to(775, 610); cr.line_to(800, 620); cr.set_line_width(5); cr.stroke()
    rrect(cr, 120, 960, 170, 380, 14); cr.set_source_rgb(0.85, 0.1, 0.12); cr.fill()
    for r_ in range(4):
        for c_ in range(2): cr.rectangle(140 + c_ * 70, 1020 + r_ * 60, 55, 45); cr.set_source_rgba(0.85, 0.9, 1, 0.8); cr.fill()
    cr.rectangle(-200, 1320, 1500, 800); cr.set_source_rgb(0.22, 0.24, 0.28); cr.fill()
    for q in range(70):
        x = (q * 97 + t * 120) % 1150; y = (q * 151 + t * 900) % 1900
        cr.move_to(x, y); cr.line_to(x - 8, y + 34); cr.set_source_rgba(0.85, 0.9, 1, 0.45); cr.set_line_width(3); cr.stroke()
def set_za(cr, t, zoom=1.0):
    """South Africa: Table Mountain at golden hour over the ocean."""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.98, 0.55, 0.3); g.add_color_stop_rgb(0.55, 1.0, 0.82, 0.5); g.add_color_stop_rgb(1, 0.15, 0.4, 0.6); cr.set_source(g); cr.paint()
    cr.new_path(); cr.arc(820, 640, 120, 0, 6.283); cr.set_source_rgba(1, 0.95, 0.75, 0.95); cr.fill()
    cr.new_path(); cr.move_to(-100, 1200); cr.line_to(140, 820); cr.line_to(760, 800); cr.line_to(900, 1000); cr.line_to(1200, 1200); cr.close_path(); cr.set_source_rgb(0.35, 0.3, 0.32); cr.fill()
    cr.new_path(); cr.move_to(120, 840); cr.curve_to(300, 780, 600, 790, 780, 810); cr.line_to(760, 830); cr.curve_to(560, 810, 300, 810, 140, 860); cr.close_path(); cr.set_source_rgba(1, 1, 1, 0.75); cr.fill()
    cr.rectangle(-200, 1200, 1500, 900); g = cairo.LinearGradient(0, 1200, 0, H); g.add_color_stop_rgb(0, 0.15, 0.45, 0.65); g.add_color_stop_rgb(1, 0.05, 0.2, 0.35); cr.set_source(g); cr.fill()
    for j in range(14): cr.rectangle((j * 131 + t * 40) % 1200 - 60, 1240 + (j % 4) * 50, 110, 4); cr.set_source_rgba(1, 1, 1, 0.45); cr.fill()

def draw_end(cr, t):
    e1, e2, c = bt('e1'), bt('e2'), bt('cta')
    if t < e2['start']:
        sx, sy = shake(t, e1['l0'], 20, 0.4); cr.save(); cam(cr, push(t, e1['start'], e1['end'], 1.0, 1.15), -0.05, 540 + sx, 1100 + sy); set_australia(cr, t); ball(cr, 'Australia', 540, 1290, 290, 'shock', 0, 0); cr.restore()
        bubble(cr, t, e1, 540, 540); nametag(cr, 'Australia', 540, 1640, col_of('Australia'))
        tt = w('e1', 'Three')
        if t >= tt: ptext(cr, '3 — 3', 540, 820, 130, WHITE, pop_k(t, tt), sw=14)
        return
    if t < c['start']:
        h = hop_of(t, e2); cr.save(); cam(cr, push(t, e2['start'], e2['end'], 1.0, 1.12), 0.05, 540, 1100); set_za(cr, t); ball(cr, 'South Africa', 540, 1260 - h * 50, 300, 'happy', 0.05 * h, 0); cr.restore()
        tc_ = w('e2', 'comments') - 0.1
        if t >= tc_: emoji(cr, '💬', 220, 900, 150 * pop_k(t, tc_), 1)
        bubble(cr, t, e2, 540, 540); nametag(cr, 'South Africa', 540, 1640, col_of('South Africa')); return
    cr.save(); cam(cr, push(t, c['start'], c['end'], 1.0, 1.05), 0.02, 540, 1000); arena(cr, t); cr.restore()
    sx, sy = shake(t, c['start'], 16, 0.4); cr.save(); cr.translate(sx, sy); slam(cr, "IT'S A TIE!", 540, 470, 140, GOLD, t, c['start']); cr.restore()
    ptext(cr, 'OCEANIA', 220, 590, 52, TA_C, 1, sw=8); ptext(cr, '3 — 3', 540, 600, 84, WHITE, 1, sw=10); ptext(cr, 'GIANTS', 860, 590, 52, TB_C, 1, sw=8)
    tl = w('cta', 'liked') - 0.15
    if t >= tl:
        kk = pop_k(t, tl); cr.save(); cr.translate(540, 720); cr.scale(kk, kk); ptext(cr, 'MOST-LIKED COMMENT WINS!', 0, 0, 62, WHITE, 1, sw=9); cr.restore()
        emoji(cr, '👍', 540, 840, 110 * pop_k(t, tl + 0.2), 1, rot=0.15 * math.sin(t * 6))
    tc = w('cta', 'Comment') - 0.1
    if t >= tc:
        for j, tm in enumerate(('A', 'B')):
            k = pop_k(t, tc + j * 0.25, 0.3); x = 290 + j * 500
            cr.save(); cr.translate(x, 1110); cr.scale(k, k); rrect(cr, -230, -150, 460, 300, 34); cr.set_source_rgba(*tcol(tm), 0.3); cr.fill_preserve(); cr.set_source_rgb(*tcol(tm)); cr.set_line_width(7); cr.stroke()
            for q, n in enumerate(TMEM[tm]): ball(cr, n, -130 + q * 130, -40 - abs(math.sin(t * 5 + q + j)) * 10, 58, 'angry', 0, 0)
            ptext(cr, TNAME[tm], 0, 100, fit(cr, TNAME[tm], 46, 420), WHITE, 1, sw=7); cr.restore()
        chip(cr, 'COMMENT YOUR TEAM', 540, 1350, 46, WHITE, INK, pop_k(t, tc + 0.5), 1)
    ts_ = w('cta', 'subscribe') - 0.1
    if t >= ts_: subscribe_button(cr, t, ts_, 540, 1600)
