# Builds asean.py: Team Tigers (Philippines, Vietnam, Thailand, Malaysia) vs Team Dragons (Indonesia, Singapore, Cambodia, Laos).
# 4v4 as six head-to-head duels; both team slots ('TA', 'TB') swap flag, name, voice and background every round. 3-3 tie,
# the most-liked comment decides. Adds handheld camera sway, depth-of-field background blur and whip-pan cuts.
s = open('phvn.py').read()
s = s[:s.index('# =================== Philippines vs Vietnam overrides')] + "\nif __name__ == '__main__':\n    main()\n"
s = s.replace('# Countryballs: Philippines vs Vietnam, Coffee vs Christmas (9:16 Short, multi-voice, multi-shot). The Philippines wins 5-3,\n# then asks viewers whether it should go "war mode".',
              '# Countryballs: ASEAN Derby 4v4, Team Tigers vs Team Dragons (9:16 Short). Six duels, a 3-3 tie, the most-liked comment decides.')
s = s.replace('phvn.py', 'asean.py').replace('edge_phvn', 'edge_asean')
i = s.index("PH_C, VN_C = "); j = s.index("bt, w = C.bt, C.w")
s = s[:i] + '''PH_C, VN_C = hexc('#FF9F1C')[:3], hexc('#22C3B4')[:3]
A_C, U_C = PH_C, VN_C
NARR = ('en-US-GuyNeural', '+8%')
CN = {'ph': ('PHILIPPINES', 'fil-PH-AngeloNeural'), 'vn': ('VIETNAM', 'vi-VN-NamMinhNeural'), 'th': ('THAILAND', 'th-TH-NiwatNeural'), 'my': ('MALAYSIA', 'ms-MY-OsmanNeural'),
      'id': ('INDONESIA', 'id-ID-ArdiNeural'), 'sg': ('SINGAPORE', 'en-SG-WayneNeural'), 'kh': ('CAMBODIA', 'km-KH-PisethNeural'), 'la': ('LAOS', 'lo-LA-ChanthavongNeural')}
TIGERS, DRAGONS = ('ph', 'vn', 'th', 'my'), ('id', 'sg', 'kh', 'la')
ROUND_PAIR = {1: ('ph', 'id'), 2: ('vn', 'sg'), 3: ('th', 'kh'), 4: ('my', 'la'), 5: ('ph', 'sg'), 6: ('th', 'id')}
def pair_for_key(k):
    if k[:1] in 'cr' and k[1:2].isdigit(): return ROUND_PAIR[int(k[1])]
    return {'h3': ('ph', 'sg')}.get(k, ('ph', 'id'))
VOICE = {'TA': ('fil-PH-AngeloNeural', '+6%'), 'TB': ('id-ID-ArdiNeural', '+6%')}
LINES = [
    ('h1', 'TA', "Vietnam! Thailand! Malaysia! Team up!"),
    ('h2', 'TB', "Philippines! You took Vietnam AND Thailand?!"),
    ('h3', 'TB', "Fine. Indonesia, Cambodia, Laos… with me!"),
    ('title', None, "Team Tigers versus Team Dragons. Four versus four. Six rounds!"),
    ('c1', None, "Round one: islands. Philippines versus Indonesia!"),
    ('r1a', 'TA', "Seven thousand six hundred and forty one islands!"),
    ('r1b', 'TB', "Over seventeen thousand! The biggest archipelago on Earth!"),
    ('c2', None, "Round two: coastline. Vietnam versus Singapore!"),
    ('r2a', 'TB', "My coastline is one hundred and ninety three kilometres."),
    ('r2b', 'TA', "Three thousand four hundred and forty four! Way more!"),
    ('c3', None, "Round three: tourists. Thailand versus Cambodia!"),
    ('r3a', 'TB', "About six point seven million tourists. And Angkor Wat!"),
    ('r3b', 'TA', "About thirty five million a year! Sawasdee!"),
    ('ad', None, "Quick break! How quick is your wit? Play Sparkwit, the fast trivia quiz game. Download it free, link in bio!"),
    ('c4', None, "Round four: coastline. Malaysia versus Laos!"),
    ('r4a', 'TB', "Coastline? Zero. I'm landlocked!"),
    ('r4b', 'TA', "Four thousand six hundred and seventy five kilometres!"),
    ('c5', None, "Round five: richest per person. Philippines versus Singapore!"),
    ('r5a', 'TA', "About four thousand dollars per person."),
    ('r5b', 'TB', "About ninety thousand. Sorry, kapatid!"),
    ('c6', None, "Final round: volcanoes. Thailand versus Indonesia!"),
    ('r6a', 'TA', "Active volcanoes? Zero!"),
    ('r6b', 'TB', "About one hundred and twenty seven! Boom!"),
    ('e1', 'TA', "Three all?! Again?!"),
    ('e2', 'TB', "Then let the comments decide!"),
    ('cta', None, "It's a tie! The most liked comment decides the winner. Comment your team, and subscribe!")]
SPK = {k: s for k, s, _ in LINES}
RD = {1: ('ISLANDS', 'U', ('r1b', 'Earth')), 2: ('COASTLINE', 'A', ('r2b', 'more')), 3: ('TOURISTS', 'A', ('r3b', 'Sawasdee')),
      4: ('COASTLINE', 'A', ('r4b', 'kilometres')), 5: ('RICHEST PER PERSON', 'U', ('r5b', 'kapatid')), 6: ('VOLCANOES', 'U', ('r6b', 'Boom'))}
NR = 6
SHOTS = {
    'r1a': [(None, 'close'), ('Seven', 'map:isl_a')], 'r1b': [(None, 'low'), ('seventeen', 'map:isl_b')],
    'r2a': [(None, 'two'), ('one', 'map:co2_b')], 'r2b': [(None, 'close'), ('Three', 'map:co2_a')],
    'r3a': [(None, 'ots'), ('six', 'map:tour_b')], 'r3b': [(None, 'close'), ('thirty', 'map:tour_a')],
    'r4a': [(None, 'two'), ('Zero', 'map:co4_b')], 'r4b': [(None, 'low'), ('Four', 'map:co4_a')],
    'r5a': [(None, 'close'), ('four', 'map:rich_a')], 'r5b': [(None, 'ots'), ('ninety', 'map:rich_b')],
    'r6a': [(None, 'two'), ('Zero', 'map:vol_a')], 'r6b': [(None, 'close'), ('one', 'map:vol_b')]}
C.BEATS = [(k, s, None, None, None, None, None) for k, _, s in LINES]; C.HOOK = ('h1', 'h2', 'h3')
C.SAY = {None: {}}
C.HOT = ('tigers', 'dragons', 'tie', 'liked', 'comment', 'subscribe', 'winner', 'wins')
C.TAIL_OVERRIDE = {'ad': 1.0, 'h1': 0.12, 'h2': 0.15, 'h3': 0.3, 'title': 0.5, 'e1': 0.3, 'e2': 0.35, 'cta': 3.6, **{f'c{i}': 0.15 for i in range(1, NR + 1)},
                   **{k: 0.25 for k, s, _ in LINES if s and k[0] == 'r'}, **{RD[i][2][0]: 1.0 for i in RD}}
''' + s[j:]
s = s.replace("VOICE_OF = {C.say(k, s): (VOICE[sp] if sp else NARR) for k, sp, s in LINES}",
              "VOICE_OF = {C.say(k, s): ((CN[pair_for_key(k)[0 if sp == 'TA' else 1]][1], '+6%') if sp else NARR) for k, sp, s in LINES}")
assert "CN[pair_for_key(k)" in s
s = s.replace("'Philippines'", "'TA'").replace("'Vietnam'", "'TB'")
s = s.replace("(('PH', 'TA', ['Malaysia', 'Indonesia', 'Taiwan', 'TB', 'Brunei'])", "(('PH', 'Philippines', ['Malaysia', 'Indonesia', 'Taiwan', 'Vietnam', 'Brunei'])")
assert "('PH', 'Philippines'" in s
s = s.replace("B.FL['TA'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'ph.png')); B.FL['TB'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'vn.png'))",
              "for c in CN: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', c + '.png'))\n        B.FL['TA'], B.FL['TB'] = B.FL['ph'], B.FL['id']")
assert "for c in CN" in s
s = s.replace("(('A', 250, PH_C, sn, 'PHILIPPINES'), ('U', 830, VN_C, ss, 'VIETNAM'))", "(('A', 250, PH_C, sn, 'TIGERS'), ('U', 830, VN_C, ss, 'DRAGONS'))")
s = s.replace("lab = f'ROUND {i}/8' if i else ('FINAL: 5 — 3' if", "lab = f'ROUND {i}/{NR}' if i else ('FINAL: 3 — 3' if")
assert "ROUND {i}/{NR}" in s
s = s.replace("txt = ('PHILIPPINES' if win == 'A' else 'VIETNAM') + ' WINS'", "txt = CN[ROUND_PAIR[i][0 if win == 'A' else 1]][0] + ' WINS'")
s = s.replace("ICON = {1: '☕', 2: '🏖️', 3: '🍚', 4: '🏝️', 5: '🛵', 6: '👥', 7: '🗣️', 8: '🎄'}", "ICON = {1: '🏝️', 2: '🏖️', 3: '🧳', 4: '🏖️', 5: '💰', 6: '🌋'}")
s = s.replace("boom(w('h2', 'home') - 0.05, 0.8)", "boom(w('h2', 'Thailand') - 0.05, 0.8)")
s = s.replace("whoosh(w('h3', 'TA') - 0.2, 0.35, 0.6); boom(w('h3', 'wins') - 0.1, 1.0); ", "whoosh(w('h3', 'Indonesia') - 0.2, 0.35, 0.6); ")
s = s.replace("for wd in ('TA', 'TB', 'Eight', 'winner'): boom(w('title', wd), 0.7)", "for wd, n_ in (('Tigers', 0), ('Dragons', 0), ('Four', 0), ('Six', 0)): boom(w('title', wd, n_), 0.7)")
s = s.replace("boom(w('cta', 'war'), 0.7); pop(w('cta', 'go'), 0.14, 900); pop(w('cta', \"don't\"), 0.14, 1200)", "pop(w('cta', 'liked'), 0.14, 900); pop(w('cta', 'Comment'), 0.12, 1100); pop(w('cta', 'Comment') + 0.25, 0.12, 1300)")
for x in ["w('h2', 'Thailand')", "w('h3', 'Indonesia')", "('Tigers', 0)", "w('cta', 'liked')", "CN[ROUND_PAIR[i]"]: assert x in s, x
viet = open('phvn.py').read(); a = viet.index('def set_vietnam'); b = viet.index('def sc_barako')
extra = viet[a:b] + '\n' + open('pkin_hq.py').read() + '\n' + open('asean_scenes.py').read()
k = s.index("\nif __name__ == '__main__':")
s = s[:k] + '\n' + extra + s[k:]
open('asean.py', 'w').write(s)
import ast; ast.parse(s); print('ok')
