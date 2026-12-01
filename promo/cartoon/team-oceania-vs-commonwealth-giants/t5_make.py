# Team Oceania (Australia + Philippines + New Zealand) vs Team Commonwealth Giants (UK + Canada + South Africa): 3v3, 6 rounds, 3-3 tie,
# the most-liked comment decides. Builds t5_head.py / t5_body.py / t5_audio.py / t5_build.py from the 2v2 team engine (t4_*).
import shutil
s = open('t4_head.py').read()
i = s.index("TA_C, TB_C"); j = s.index("NR = len(ROUNDS)")
s = s[:i] + '''TA_C, TB_C = hexc('#FFC233')[:3], hexc('#FF5A5F')[:3]
A_C, U_C = TA_C, TB_C
COL = {'Australia': hexc('#FFC233')[:3], 'Philippines': hexc('#3D7BFF')[:3], 'New Zealand': hexc('#1FA7A0')[:3],
       'UK': hexc('#3D5BD9')[:3], 'Canada': hexc('#FF4D5A')[:3], 'South Africa': hexc('#2BB673')[:3]}
TEAM = {'Australia': 'A', 'Philippines': 'A', 'New Zealand': 'A', 'UK': 'B', 'Canada': 'B', 'South Africa': 'B'}
TNAME = {'A': 'TEAM OCEANIA', 'B': 'TEAM GIANTS'}; TMEM = {'A': ('Australia', 'Philippines', 'New Zealand'), 'B': ('UK', 'Canada', 'South Africa')}
SHORT = {'New Zealand': 'NEW ZEALAND', 'South Africa': 'SOUTH AFRICA'}
NARR = ('en-US-GuyNeural', '+8%')
VOICE = {'Australia': ('en-AU-WilliamNeural', '+8%'), 'Philippines': ('fil-PH-AngeloNeural', '+8%'), 'New Zealand': ('en-NZ-MitchellNeural', '+8%'),
         'UK': ('en-GB-RyanNeural', '+8%'), 'Canada': ('en-CA-LiamNeural', '+8%'), 'South Africa': ('en-ZA-LukeNeural', '+8%')}
ROUNDS = [
 ('SIZE', '📏', 'B', [('Philippines', "I'm three hundred thousand square kilometres!", 'three'), ('UK', "I'm two hundred and forty thousand.", 'two'),
                     ('New Zealand', "Two hundred and seventy thousand, bro!", 'Two'), ('South Africa', "I'm one point two million!", 'one'),
                     ('Australia', "Seven point seven million, mate!", 'Seven'), ('Canada', "Sorry… ten million. Total: over eleven million! We win!", 'ten|Total')], 'win', 'area',
  {'Philippines': 0.30, 'UK': 0.24, 'New Zealand': 0.27, 'South Africa': 1.22, 'Australia': 7.69, 'Canada': 9.98}, 'MILLION KM²'),
 ('CORAL REEFS', '🪸', 'A', [('Canada', "Sorry… zero reefs. Too cold.", 'zero'), ('New Zealand', "Zero for me too, bro.", 'Zero'),
                           ('UK', "I have about one percent, overseas.", 'one'), ('Australia', "Seventeen percent! The Great Barrier Reef!", 'Seventeen'),
                           ('South Africa', "Almost zero for me.", 'zero'), ('Philippines', "Nine percent, in the Coral Triangle! Total: twenty six! We win!", 'Nine|Total')], 'win', 'sum',
  {'Canada': 0, 'New Zealand': 0, 'UK': 1, 'Australia': 17, 'South Africa': 0, 'Philippines': 9}, '% OF WORLD REEFS'),
 ('PEOPLE', '👥', 'B', [('New Zealand', "Five point three million Kiwis!", 'Five'), ('South Africa', "Sixty five million South Africans!", 'Sixty'),
                       ('Philippines', "One hundred and seventeen point seven million Filipinos!", 'One'), ('Canada', "Sorry, forty two million.", 'forty'),
                       ('Australia', "Twenty eight million Aussies!", 'Twenty'), ('UK', "Seventy million Brits. Total: one hundred and seventy seven million! We win!", 'Seventy|Total')], 'win', 'sum',
  {'New Zealand': 5.3, 'South Africa': 65, 'Philippines': 117.7, 'Canada': 42, 'Australia': 28, 'UK': 70}, 'MILLION PEOPLE'),
 ('SHEEP', '🐑', 'A', [('UK', "Thirty one million sheep!", 'Thirty'), ('Philippines', "Sheep? Almost zero. But lots of goats!", 'zero'),
                      ('South Africa', "Twenty one million!", 'Twenty'), ('New Zealand', "Twenty three million, bro. More sheep than people!", 'Twenty'),
                      ('Canada', "Sorry… under one million.", 'one'), ('Australia', "Over seventy million! Total: over ninety! We win!", 'seventy|Total')], 'win', 'sum',
  {'UK': 31, 'Philippines': 0.03, 'South Africa': 21, 'New Zealand': 23, 'Canada': 0.8, 'Australia': 70}, 'MILLION SHEEP (APPROX.)'),
 ('COASTLINE', '🏖️', 'B', [('Australia', "Twenty six thousand kilometres!", 'Twenty'), ('UK', "Twelve thousand!", 'Twelve'),
                          ('Philippines', "Thirty six thousand!", 'Thirty'), ('South Africa', "Almost three thousand.", 'three'),
                          ('New Zealand', "Fifteen thousand, bro!", 'Fifteen'), ('Canada', "Sorry… two hundred thousand. The longest on Earth!", 'two')], 'Earth', 'sum',
  {'Australia': 25760, 'UK': 12429, 'Philippines': 36289, 'South Africa': 2798, 'New Zealand': 15134, 'Canada': 202080}, 'KM OF COASTLINE'),
 ('CHRISTMAS', '🎄', 'A', [('UK', "One month of Christmas, with snow!", 'One'), ('New Zealand', "One month, at the beach!", 'One'),
                          ('Canada', "Sorry… one month for me too.", 'one'), ('Australia', "One month for me, mate!", 'One'),
                          ('South Africa', "One month, in the sunshine!", 'One'), ('Philippines', "Four months! I start in September! Team average: two! We win!", 'Four|Team')], 'win', 'avg_high',
  {'UK': 1, 'New Zealand': 1, 'Canada': 1, 'Australia': 1, 'South Africa': 1, 'Philippines': 4}, 'MONTHS (APPROX.)')]
''' + s[j:]
a = s.index("LINES = [('h1'"); b = s.index("RD = {}")
s = s[:a] + '''NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six']
LINES = [('h1', 'Philippines', "Australia! New Zealand! Let's team up!"),
         ('h2', 'Australia', "For once, mate! Team Oceania!"),
         ('h3', 'UK', "Team Oceania? You lot fancy a fight?"),
         ('h4', 'Canada', "Sorry… but we're the giants, eh!"),
         ('title', None, "Team Oceania versus Team Commonwealth Giants. Six rounds. Only one team wins!")]
''' + s[b:]
R = [("for j, (sp, ln, lab) in enumerate(lines): LINES.append((f'r{i}{\"abcd\"[j]}', sp, ln))", "for j, (sp, ln, lab) in enumerate(lines): LINES.append((f'r{i}{\"abcdef\"[j]}', sp, ln))"),
     ("else 'Team North America'}!", "else 'Team Giants'}!"), ("'Team Pacific' if win == 'A'", "'Team Oceania' if win == 'A'"),
     ("RD[i] = (ttl, win, (f'r{i}d', vw))", "RD[i] = (ttl, win, (f'r{i}f', vw))"),
     ("LINES += [('e1', 'Australia', \"Four all?! Not again!\"), ('e2', 'Canada', \"Sorry… then let the viewers decide!\"),\n          ('cta', None, \"It's a tie! You pick the tiebreaker. Comment it below, and subscribe to see who wins!\")]",
      "LINES += [('e1', 'Australia', \"Three all?! Again?!\"), ('e2', 'South Africa', \"Then let the comments decide!\"),\n          ('cta', None, \"It's a tie! The most liked comment decides the winner. Comment your team, and subscribe!\")]"),
     ("C.HOOK = ('h1', 'h2', 'h3', 'h4')", "C.HOOK = ('h1', 'h2', 'h3', 'h4')"),
     ("C.HOT = ('pacific', 'america', 'sorry',", "C.HOT = ('oceania', 'giants', 'sorry', 'liked',"),
     ("**{f'r{i}d': 0.75 for i in range(1, NR + 1)}", "**{f'r{i}f': 0.75 for i in range(1, NR + 1)}")]
for x, y in R:
    assert x in s, x; s = s.replace(x, y)
s = s.replace("NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight']\n", "")
open('t5_head.py', 'w').write(s)

b = open('t4_body.py').read()
R = [("for nm, f in (('Australia', 'au'), ('Philippines', 'ph'), ('USA', 'us'), ('Canada', 'ca')):",
      "for nm, f in (('Australia', 'au'), ('Philippines', 'ph'), ('New Zealand', 'nz'), ('UK', 'gb'), ('Canada', 'ca'), ('South Africa', 'za')):"),
     ("def partner(name): a, b = TMEM[TEAM[name]]; return b if name == a else a", "def mates(name): return [n for n in TMEM[TEAM[name]] if n != name]"),
     ("{'Australia': 'Canada', 'Philippines': 'USA', 'USA': 'Philippines', 'Canada': 'Australia'}",
      "{'Australia': 'Canada', 'Philippines': 'UK', 'New Zealand': 'South Africa', 'UK': 'Philippines', 'Canada': 'Australia', 'South Africa': 'New Zealand'}"),
     ("{'Australia': set_australia, 'Philippines': set_philippines, 'USA': set_usa, 'Canada': set_canada}",
      "{'Australia': set_australia, 'Philippines': set_philippines, 'New Zealand': set_nz, 'UK': set_uk, 'Canada': set_canada, 'South Africa': set_za}"),
     ("""    h = hop_of(t, b); p = partner(name); pan = lerp(-40, 40, prog(t, t0, t1))
    cr.save(); cam(cr, 1.0, 0.0, 540 + pan, 1000); set_of(name, cr, t)
    xs = {name: 330, p: 760} if TEAM[name] == 'A' else {p: 320, name: 750}
    for n, x in xs.items():
        hh = h if n == name else 0; ball(cr, n, x, 1300 - hh * 40, 220 if n == name else 180, mood if n == name else 'happy', 0.05 * hh, 0.3 if x < 540 else -0.3)""",
      """    h = hop_of(t, b); pan = lerp(-40, 40, prog(t, t0, t1))
    cr.save(); cam(cr, 1.0, 0.0, 540 + pan, 1000); set_of(name, cr, t)
    others = mates(name); xs = {others[0]: 200, name: 540, others[1]: 880}
    for n, x in xs.items():
        hh = h if n == name else 0; ball(cr, n, x, (1300 if n == name else 1340) - hh * 40, 200 if n == name else 140, mood if n == name else 'happy', 0.05 * hh, 0.3 if x < 540 else -0.3 if x > 540 else 0)"""),
     ("    for n, x in (('Australia', 150), ('Philippines', 390), ('USA', 690), ('Canada', 930)):\n        hh = h if n == name else 0; ball(cr, n, x, 1300 - hh * 40, 150 if n == name else 120,",
      "    for n, x in zip(TMEM['A'] + TMEM['B'], SIX_X):\n        hh = h if n == name else 0; ball(cr, n, x, 1300 - hh * 40, 105 if n == name else 85,"),
     ("    sx = {'Australia': 150, 'Philippines': 390, 'USA': 690, 'Canada': 930}[name]; bubble", "    sx = dict(zip(TMEM['A'] + TMEM['B'], SIX_X))[name]; bubble"),
     ("    for j, n in enumerate(losers): ball(cr, n, 300 + j * 480, 1180, 230, 'shock', 0, 0)", "    for j, n in enumerate(losers): ball(cr, n, 200 + j * 340, 1180, 165, 'shock', 0, 0)"),
     ("    for j, n in enumerate(losers): nametag(cr, n, 300 + j * 480, 1500, col_of(n))", "    for j, n in enumerate(losers): nametag(cr, n, 200 + j * 340, 1430, col_of(n))"),
     ("    if unit == 'MILLION PEOPLE':", "    if unit.startswith('MILLION SHEEP'): return '~0' if v < 0.1 else f'{v:g}M'\n    if unit == 'MILLION PEOPLE':"),
     ("{sp: (w(f'r{i}{\"abcd\"[j]}', cue.split('|')[0]) - 0.05 if cue else bt(f'r{i}{\"abcd\"[j]}')['start'] + 0.2)", "{sp: (w(f'r{i}{\"abcdef\"[j]}', cue.split('|')[0]) - 0.05 if cue else bt(f'r{i}{\"abcdef\"[j]}')['start'] + 0.2)"),
     ("return w(f'r{i}d', last_cue.split('|')[1]) - 0.45", "return w(f'r{i}f', last_cue.split('|')[1]) - 0.45"),
     ("            y = 800 + j * 210; ball(cr, n, cx - 150, y, 62, 'happy', 0, 0)", "            y = 790 + j * 150; ball(cr, n, cx - 150, y, 52, 'happy', 0, 0)"),
     ("ptext(cr, lab, cx + 75, y + 22, fit(cr, lab, 62, 250), WHITE, k, sw=8)", "ptext(cr, lab, cx + 75, y + 20, fit(cr, lab, 56, 250), WHITE, k, sw=8)"),
     ("av = sum(vals[n] for n in TMEM[tm]) / 2", "av = sum(vals[n] for n in TMEM[tm]) / 3"),
     ("        for j, n in enumerate(TMEM[tm]): ball(cr, n, x - 110 + j * 220, 260, 32, 'happy', 0, 0)", "        for j, n in enumerate(TMEM[tm]): ball(cr, n, x - 120 + j * 120, 260, 28, 'happy', 0, 0)"),
     ("('FINAL: 4 — 4' if", "('FINAL: 3 — 3' if"),
     ("    for j, n in enumerate(TMEM[win]): ball(cr, n, 330 + j * 420, 1050 - abs(math.sin(t * 6 + j)) * 24, 190 * k + 1, 'happy', 0, 0)",
      "    for j, n in enumerate(TMEM[win]): ball(cr, n, 220 + j * 320, 1050 - abs(math.sin(t * 6 + j)) * 24, 145 * k + 1, 'happy', 0, 0)"),
     ("ptext(cr, 'PACIFIC', 300, 1530, 40, TA_C, 1, fam='Poppins ExtraBold', sw=6); ptext(cr, 'N. AMERICA', 780, 1530, 40, TB_C, 1, fam='Poppins ExtraBold', sw=6)",
      "ptext(cr, 'OCEANIA', 300, 1530, 40, TA_C, 1, fam='Poppins ExtraBold', sw=6); ptext(cr, 'GIANTS', 780, 1530, 40, TB_C, 1, fam='Poppins ExtraBold', sw=6)"),
     ("(('h1', 'USA', sh_close, 'angry'), ('h2', 'Canada', sh_team, 'angry'), ('h3', 'Philippines', sh_low, 'shock'), ('h4', 'Australia', sh_team, 'angry'))",
      "(('h1', 'Philippines', sh_close, 'happy'), ('h2', 'Australia', sh_team, 'happy'), ('h3', 'UK', sh_low, 'angry'), ('h4', 'Canada', sh_team, 'angry'))"),
     ("            if k_ == 'h3': emoji(cr, '🌎', 860, 820,", "            if k_ == 'h1' and t >= w('h1', 'team'): emoji(cr, '🤝', 860, 820, 150 * pop_k(t, w('h1', 'team'), 0.3), 1)\n            if k_ == 'h3': emoji(cr, '☕', 860, 820,"),
     ("emoji(cr, '🦘', 540, 1450,", "emoji(cr, '🍁', 540, 1450,"),
     ("    for n, x0, x1 in (('Australia', -300, 170), ('Philippines', -300, 400), ('USA', 1380, 680), ('Canada', 1380, 910)):\n        ball(cr, n, lerp(x0, x1, e), 1450 - abs(math.sin(t * 6 + x1)) * 14, 130,",
      "    for n, x1 in zip(TMEM['A'] + TMEM['B'], SIX_X):\n        x0 = -300 if x1 < 540 else 1380; ball(cr, n, lerp(x0, x1, e), 1450 - abs(math.sin(t * 6 + x1)) * 14, 85,"),
     ("slam(cr, 'TEAM PACIFIC', 540, 500, 120, TA_C, t, w('title', 'Team'))", "slam(cr, 'TEAM OCEANIA', 540, 500, 120, TA_C, t, w('title', 'Team'))"),
     ("slam(cr, 'TEAM TITANS', 540, 820, 120, TB_C, t, w('title', 'Team', 1))", "slam(cr, 'TEAM GIANTS', 540, 820, 120, TB_C, t, w('title', 'Team', 1))"),
     ("    tg = w('title', 'Eight')\n    if t >= tg: sx, sy = shake(t, tg, 14); cr.save(); cr.translate(sx, sy); slam(cr, '8 ROUNDS', 540, 1050, 110, WHITE, t, tg); cr.restore()",
      "    tg = w('title', 'Six')\n    if t >= tg: sx, sy = shake(t, tg, 14); cr.save(); cr.translate(sx, sy); slam(cr, '6 ROUNDS', 540, 1050, 110, WHITE, t, tg); cr.restore()"),
     ("j = 'abcd'.index(key[-1])", "j = 'abcdef'.index(key[-1])"),
     ("    if j == 3: shots.append((tv_of(i) + 0.6, 'react'))", "    if j == 5: shots.append((tv_of(i) + 0.6, 'react'))"),
     ("'team', 'low', 'four'][(i + j) % 4]", "'team', 'low', 'four'][(i + j) % 4]")]
for x, y in R:
    assert x in b, x; b = b.replace(x, y)
# new tie ending + new sets
i = b.index("def draw_end(cr, t):"); j = b.index("def draw_line(cr, t, key):")
b = b[:i] + open('t5_end.py').read() + '\n' + b[j:]
assert "'TEAM N. AMERICA'" not in b and "'USA'" not in b, 'leftover'
b = "SIX_X = (95, 270, 445, 635, 810, 985)\n" + b
open('t5_body.py', 'w').write(b)
c = open('t4_build.py').read().replace("t4_", "t5_").replace("tag4.py", "tag5.py").replace("edge_tag4", "edge_tag5")
c = c.replace("Team North America (USA + Canada)", "Team Commonwealth Giants (UK + Canada + South Africa), 3v3")
open('t5_build.py', 'w').write(c); shutil.copy('t4_audio.py', 't5_audio.py'); print('ok')
au = open('t5_audio.py').read()
for x, y in [("('Team', 1), ('Eight', 0)", "('Team', 1), ('Six', 0)"), ("horn(w('title', 'Eight'), 0.09)", "horn(w('title', 'Six'), 0.09)"),
             ("for j in range(3): pop(w('cta', 'pick') + 0.3 + j * 0.25, 0.12, 900 + 200 * j)", "pop(w('cta', 'liked'), 0.14, 900); pop(w('cta', 'Comment'), 0.12, 1100); pop(w('cta', 'Comment') + 0.25, 0.12, 1300)")]:
    assert x in au, x; au = au.replace(x, y)
open('t5_audio.py', 'w').write(au); print('audio ok')
b = open('t5_body.py').read()
for x, y in [("and shown == 2 and t >= tot_t(tm) + 0.4:", "and shown == 3 and t >= tot_t(tm) + 0.4:"),
             ("        for j, n in enumerate(TMEM[tm]): ball(cr, n, x - 120 + j * 120, 260, 28, 'happy', 0, 0)", "        for j, n in enumerate(TMEM[tm]): ball(cr, n, x - 70 + j * 70, 228, 22, 'happy', 0, 0)"),
             ("cr.save(); cr.translate(x, 290); cr.scale(k, k); ptext(cr, str(sc), 0, 0, 90, WHITE, a, sw=0, shadow=False); cr.restore()",
              "cr.save(); cr.translate(x, 308); cr.scale(k, k); ptext(cr, str(sc), 0, 0, 66, WHITE, a, sw=0, shadow=False); cr.restore()")]:
    assert x in b, x; b = b.replace(x, y)
open('t5_body.py', 'w').write(b); print('body fix ok')
