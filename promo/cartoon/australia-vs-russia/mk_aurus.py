# Builds aurus.py (Australia vs Russia, 9:16 Short, 4-4 tie) from the Philippines vs Vietnam engine + the HQ layer.
s = open('phvn.py').read()
s = s[:s.index('# =================== Philippines vs Vietnam overrides')] + "\nif __name__ == '__main__':\n    main()\n"
s = s.replace('# Countryballs: Philippines vs Vietnam, Coffee vs Christmas (9:16 Short, multi-voice, multi-shot). The Philippines wins 5-3,\n# then asks viewers whether it should go "war mode".',
              '# Countryballs: Australia vs Russia (9:16 Short). 8 rounds of nature/sport/record facts, a 4-4 tie, viewers pick the tiebreaker.\n# Every number appears on the word that says it.')
s = s.replace('phvn.py', 'aurus.py').replace('edge_phvn', 'edge_aurus')
i = s.index("PH_C, VN_C = "); j = s.index("bt, w = C.bt, C.w")
s = s[:i] + '''PH_C, VN_C = hexc('#FFC233')[:3], hexc('#E8333F')[:3]
A_C, U_C = PH_C, VN_C
NARR = ('en-US-GuyNeural', '+8%')
VOICE = {'Australia': ('en-AU-WilliamNeural', '+8%'), 'Russia': ('bg-BG-BorislavNeural', '+4%')}
LINES = [
    ('h1', 'Russia', "Australia! I am more than twice your size."),
    ('h2', 'Australia', "Big deal, mate. I've got kangaroos!"),
    ('h3', None, "The biggest country on Earth versus the island continent. Snow versus sunshine. Who wins?"),
    ('title', None, "Australia versus Russia. Eight rounds. One winner."),
    ('c1', None, "Round one: size."),
    ('r1a', 'Australia', "I'm seven point seven million square kilometres!"),
    ('r1b', 'Russia', "Seventeen point one million. The biggest on Earth!"),
    ('c2', None, "Round two: kangaroos."),
    ('r2a', 'Russia', "Kangaroos? I have zero. But I have bears!"),
    ('r2b', 'Australia', "I've got about forty million kangaroos, mate!"),
    ('c3', None, "Round three: coldest place."),
    ('r3a', 'Australia', "My coldest ever was minus twenty three degrees."),
    ('r3b', 'Russia', "Oymyakon! Minus sixty seven point seven degrees!"),
    ('c4', None, "Round four: living longer."),
    ('r4a', 'Russia', "Russians live to about seventy three."),
    ('r4b', 'Australia', "Aussies live to eighty three, mate!"),
    ('c5', None, "Round five: time zones."),
    ('r5a', 'Australia', "I have three time zones on the mainland."),
    ('r5b', 'Russia', "Eleven time zones. The most of any country!"),
    ('c6', None, "Round six: coral reefs."),
    ('r6a', 'Russia', "Coral reefs? Zero. Too cold."),
    ('r6b', 'Australia', "I've got seventeen percent of the world's reefs. The Great Barrier Reef!"),
    ('c7', None, "Round seven: deepest lake."),
    ('r7a', 'Australia', "My deepest lake is about one hundred and sixty metres."),
    ('r7b', 'Russia', "Lake Baikal! One thousand six hundred and forty two metres. The deepest on Earth!"),
    ('c8', None, "Final round: cricket."),
    ('r8a', 'Russia', "Cricket World Cups? Zero. I prefer hockey."),
    ('r8b', 'Australia', "Six Cricket World Cups. The most ever, mate!"),
    ('e1', 'Russia', "Four all?! Impossible!"),
    ('e2', 'Australia', "Then let the viewers decide, mate!"),
    ('cta', None, "It's a tie! You pick the tiebreaker. Comment it below, and subscribe to see who wins!")]
SPK = {k: s for k, s, _ in LINES}
RD = {1: ('SIZE', 'U', ('r1b', 'biggest')), 2: ('KANGAROOS', 'A', ('r2b', 'kangaroos')), 3: ('COLDEST PLACE', 'U', ('r3b', 'degrees')), 4: ('LIVING LONGER', 'A', ('r4b', 'mate')),
      5: ('TIME ZONES', 'U', ('r5b', 'country')), 6: ('CORAL REEFS', 'A', ('r6b', 'Reef')), 7: ('DEEPEST LAKE', 'U', ('r7b', 'Earth')), 8: ('CRICKET', 'A', ('r8b', 'ever'))}
NR = 8
SHOTS = {
    'r1a': [(None, 'close'), ('seven', 'map:size_au')], 'r1b': [(None, 'low'), ('Seventeen', 'map:size_ru')],
    'r2a': [(None, 'two'), ('zero', 'map:roo_ru')], 'r2b': [(None, 'close'), ('forty', 'map:roo_au')],
    'r3a': [(None, 'ots'), ('minus', 'map:cold_au')], 'r3b': [(None, 'close'), ('Minus', 'map:cold_ru')],
    'r4a': [(None, 'two'), ('seventy', 'map:life_ru')], 'r4b': [(None, 'low'), ('eighty', 'map:life_au')],
    'r5a': [(None, 'close'), ('three', 'map:tz_au')], 'r5b': [(None, 'ots'), ('Eleven', 'map:tz_ru')],
    'r6a': [(None, 'two'), ('Zero', 'map:reef_ru')], 'r6b': [(None, 'close'), ('seventeen', 'map:reef_au')],
    'r7a': [(None, 'ots'), ('one', 'map:lake_au')], 'r7b': [(None, 'low'), ('One', 'map:lake_ru')],
    'r8a': [(None, 'two'), ('Zero', 'map:cric_ru')], 'r8b': [(None, 'close'), ('Six', 'map:cric_au')]}
C.BEATS = [(k, s, None, None, None, None, None) for k, _, s in LINES]; C.HOOK = ('h1', 'h2', 'h3')
C.SAY = {None: {}}
C.HOT = ('australia', 'russia', 'mate', 'tie', 'tiebreaker', 'comment', 'subscribe', 'winner', 'wins')
C.TAIL_OVERRIDE = {'h1': 0.12, 'h2': 0.2, 'h3': 0.4, 'title': 0.5, 'e1': 0.3, 'e2': 0.35, 'cta': 3.6, **{f'c{i}': 0.15 for i in range(1, 9)},
                   **{k: 0.25 for k, s, _ in LINES if s and k[0] == 'r'}, **{RD[i][2][0]: 1.0 for i in RD}}
''' + s[j:]
s = s.replace("'Philippines'", "'Australia'").replace("'Vietnam'", "'Russia'")
s = s.replace("(('PH', 'Australia', ['Malaysia', 'Indonesia', 'Taiwan', 'Russia', 'Brunei'])", "(('PH', 'Philippines', ['Malaysia', 'Indonesia', 'Taiwan', 'Vietnam', 'Brunei'])")
assert "('PH', 'Philippines'" in s
s = s.replace("B.FL['Australia'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'ph.png')); B.FL['Russia'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'vn.png'))",
              "B.FL['Australia'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'au.png')); B.FL['Russia'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'ru.png'))")
assert "'au.png'" in s
s = s.replace("(('A', 250, PH_C, sn, 'PHILIPPINES'), ('U', 830, VN_C, ss, 'VIETNAM'))", "(('A', 250, PH_C, sn, 'AUSTRALIA'), ('U', 830, VN_C, ss, 'RUSSIA'))")
s = s.replace("('FINAL: 5 — 3' if", "('FINAL: 4 — 4' if")
s = s.replace("txt = ('PHILIPPINES' if win == 'A' else 'VIETNAM') + ' WINS'", "txt = ('AUSTRALIA' if win == 'A' else 'RUSSIA') + ' WINS'")
s = s.replace("ICON = {1: '☕', 2: '🏖️', 3: '🍚', 4: '🏝️', 5: '🛵', 6: '👥', 7: '🗣️', 8: '🎄'}", "ICON = {1: '📏', 2: '🦘', 3: '🥶', 4: '❤️', 5: '🕐', 6: '🪸', 7: '🌊', 8: '🏏'}")
s = s.replace("def set_of(name, cr, t): (set_philippines if name == 'Australia' else set_vietnam)(cr, t)", "def set_of(name, cr, t): (set_aus if name == 'Australia' else set_rus)(cr, t)")
s = s.replace("boom(w('h2', 'home') - 0.05, 0.8)", "boom(w('h2', 'kangaroos') - 0.05, 0.8)")
s = s.replace("whoosh(w('h3', 'Australia') - 0.2, 0.35, 0.6); ", "whoosh(w('h3', 'Snow') - 0.2, 0.35, 0.6); ")
s = s.replace("boom(w('cta', 'war'), 0.7); pop(w('cta', 'go'), 0.14, 900); pop(w('cta', \"don't\"), 0.14, 1200)", "for j in range(3): pop(w('cta', 'pick') + 0.3 + j * 0.25, 0.12, 900 + 200 * j)")
for x in ["w('h2', 'kangaroos')", "w('h3', 'Snow')", "w('cta', 'pick')", "set_aus if name", "'RUSSIA') + ' WINS'", "'FINAL: 4 — 4'"]: assert x in s, x
extra = open('pkin_hq.py').read() + '\n' + open('aurus_scenes.py').read()
k = s.index("\nif __name__ == '__main__':")
s = s[:k] + '\n' + extra + s[k:]
open('aurus.py', 'w').write(s)
import ast; ast.parse(s); print('ok')
