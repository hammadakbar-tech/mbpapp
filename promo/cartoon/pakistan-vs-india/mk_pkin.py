# Builds pkin.py (Pakistan vs India, 9:16 Short, 4-4 tie) from the Philippines vs Vietnam engine.
s = open('phvn.py').read()
s = s[:s.index('# =================== Philippines vs Vietnam overrides')] + "\nif __name__ == '__main__':\n    main()\n"
s = s.replace('# Countryballs: Philippines vs Vietnam, Coffee vs Christmas (9:16 Short, multi-voice, multi-shot). The Philippines wins 5-3,\n# then asks viewers whether it should go "war mode".',
              '# Countryballs: Pakistan vs India, the friendly neighbour rivalry (9:16 Short, multi-voice, multi-shot). 8 rounds, a 4-4 tie,\n# viewers pick the tiebreaker. Every number appears on the word that says it.')
s = s.replace('phvn.py', 'pkin.py').replace('edge_phvn', 'edge_pkin')
i = s.index("PH_C, VN_C = "); j = s.index("bt, w = C.bt, C.w")
s = s[:i] + '''PH_C, VN_C = hexc('#22B357')[:3], hexc('#FF8C2B')[:3]
A_C, U_C = PH_C, VN_C
NARR = ('en-US-GuyNeural', '+8%')
VOICE = {'Pakistan': ('ur-PK-AsadNeural', '+6%'), 'India': ('en-IN-PrabhatNeural', '+6%')}
LINES = [
    ('h1', 'Pakistan', "India! Ready to lose again?"),
    ('h2', 'India', "Bhai, today I win everything!"),
    ('h3', None, "Neighbours. Cricket rivals. Two hundred and forty million versus one point four six billion. Who wins?"),
    ('title', None, "Pakistan versus India. Eight rounds. One winner."),
    ('c1', None, "Round one: people."),
    ('r1a', 'Pakistan', "Two hundred and forty million Pakistanis!"),
    ('r1b', 'India', "One point four six billion Indians. The most on Earth!"),
    ('c2', None, "Round two: squash."),
    ('r2a', 'India', "I play squash too!"),
    ('r2b', 'Pakistan', "My players won fourteen World Open titles. Jahangir Khan alone won six!"),
    ('c3', None, "Round three: size."),
    ('r3a', 'Pakistan', "Almost eight hundred thousand square kilometres!"),
    ('r3b', 'India', "Three point three million. Four times bigger!"),
    ('c4', None, "Round four: youngest."),
    ('r4a', 'India', "My average age is thirty."),
    ('r4b', 'Pakistan', "Mine is twenty three! Young and fast!"),
    ('c5', None, "Round five: mangoes."),
    ('r5a', 'Pakistan', "I grow nearly three million tonnes of mangoes. The sweetest!"),
    ('r5b', 'India', "I grow twenty-six million. Number one on Earth!"),
    ('c6', None, "Round six: hockey."),
    ('r6a', 'India', "I won the Hockey World Cup once!"),
    ('r6b', 'Pakistan', "I won it four times. The most ever!"),
    ('c7', None, "Round seven: the Moon."),
    ('r7a', 'Pakistan', "My satellite flew around the Moon!"),
    ('r7b', 'India', "I landed on the Moon! Near the south pole. First ever!"),
    ('c8', None, "Final round: salt."),
    ('r8a', 'India', "I have salt from the sea."),
    ('r8b', 'Pakistan', "Pink Himalayan salt comes from me! From the second biggest salt mine on Earth!"),
    ('e1', 'India', "Four all?! Again?!"),
    ('e2', 'Pakistan', "Then let the viewers decide, bhai!"),
    ('cta', None, "It's a tie! You pick the tiebreaker. Comment it below, and subscribe to see who wins!")]
SPK = {k: s for k, s, _ in LINES}
RD = {1: ('PEOPLE', 'U', ('r1b', 'Earth')), 2: ('SQUASH', 'A', ('r2b', 'six')), 3: ('SIZE', 'U', ('r3b', 'bigger')), 4: ('YOUNGEST', 'A', ('r4b', 'fast')),
      5: ('MANGOES', 'U', ('r5b', 'Earth')), 6: ('HOCKEY', 'A', ('r6b', 'ever')), 7: ('THE MOON', 'U', ('r7b', 'First')), 8: ('SALT', 'A', ('r8b', 'Earth'))}
NR = 8
SHOTS = {
    'r1a': [(None, 'close'), ('Two', 'map:pop_pk')], 'r1b': [(None, 'low'), ('One', 'map:pop_in')],
    'r2a': [(None, 'two'), ('squash', 'map:squash_in')], 'r2b': [(None, 'close'), ('fourteen', 'map:squash_pk')],
    'r3a': [(None, 'ots'), ('Eight', 'map:size_pk')], 'r3b': [(None, 'close'), ('Three', 'map:size_in')],
    'r4a': [(None, 'two'), ('thirty', 'map:age_in')], 'r4b': [(None, 'low'), ('twenty', 'map:age_pk')],
    'r5a': [(None, 'close'), ('three', 'map:mango_pk')], 'r5b': [(None, 'ots'), ('twenty', 'map:mango_in')],
    'r6a': [(None, 'two'), ('once', 'map:hockey_in')], 'r6b': [(None, 'close'), ('four', 'map:hockey_pk')],
    'r7a': [(None, 'ots'), ('satellite', 'map:moon_pk')], 'r7b': [(None, 'low'), ('landed', 'map:moon_in')],
    'r8a': [(None, 'two'), ('sea', 'map:salt_in')], 'r8b': [(None, 'close'), ('Pink', 'map:salt_pk')]}
C.BEATS = [(k, s, None, None, None, None, None) for k, _, s in LINES]; C.HOOK = ('h1', 'h2', 'h3')
C.SAY = {None: {}}
C.HOT = ('pakistan', 'india', 'cricket', 'tie', 'tiebreaker', 'comment', 'subscribe', 'winner', 'wins', 'bhai')
C.TAIL_OVERRIDE = {'h1': 0.12, 'h2': 0.2, 'h3': 0.4, 'title': 0.5, 'e1': 0.3, 'e2': 0.35, 'cta': 3.6, **{f'c{i}': 0.15 for i in range(1, 9)},
                   **{k: 0.25 for k, s, _ in LINES if s and k[0] == 'r'}, **{RD[i][2][0]: 1.0 for i in RD}}
''' + s[j:]
s = s.replace("'Philippines'", "'Pakistan'").replace("'Vietnam'", "'India'")
s = s.replace("B.FL['Pakistan'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'ph.png')); B.FL['India'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'vn.png'))",
              "B.FL['Pakistan'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'pk.png')); B.FL['India'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'in.png'))")
assert "'pk.png'" in s
s = s.replace("(('A', 250, PH_C, sn, 'PHILIPPINES'), ('U', 830, VN_C, ss, 'VIETNAM'))", "(('A', 250, PH_C, sn, 'PAKISTAN'), ('U', 830, VN_C, ss, 'INDIA'))")
s = s.replace("('FINAL: 5 — 3' if", "('FINAL: 4 — 4' if")
s = s.replace("txt = ('PHILIPPINES' if win == 'A' else 'VIETNAM') + ' WINS'", "txt = ('PAKISTAN' if win == 'A' else 'INDIA') + ' WINS'")
s = s.replace("ICON = {1: '☕', 2: '🏖️', 3: '🍚', 4: '🏝️', 5: '🛵', 6: '👥', 7: '🗣️', 8: '🎄'}", "ICON = {1: '👥', 2: '🎾', 3: '📏', 4: '🎂', 5: '🥭', 6: '🏑', 7: '🌕', 8: '🧂'}")
s = s.replace("def set_of(name, cr, t): (set_philippines if name == 'Pakistan' else set_vietnam)(cr, t)", "def set_of(name, cr, t): (set_pakistan if name == 'Pakistan' else set_india)(cr, t)")
# audio cues
s = s.replace("boom(w('h2', 'home') - 0.05, 0.8)", "boom(w('h2', 'everything') - 0.05, 0.8)")
s = s.replace("whoosh(w('h3', 'Pakistan') - 0.2, 0.35, 0.6); ", "whoosh(w('h3', 'Two') - 0.2, 0.35, 0.6); ")
s = s.replace("for wd in ('Pakistan', 'India', 'Eight', 'winner'): boom(w('title', wd), 0.7)", "for wd in ('Pakistan', 'India', 'Eight', 'winner'): boom(w('title', wd), 0.7)")
s = s.replace("boom(w('cta', 'war'), 0.7); pop(w('cta', 'go'), 0.14, 900); pop(w('cta', \"don't\"), 0.14, 1200)", "for j in range(3): pop(w('cta', 'pick') + 0.3 + j * 0.25, 0.12, 900 + 200 * j)")
assert "w('cta', 'pick')" in s and "'everything'" in s
extra = open('pkin_scenes.py').read() + '\n' + open('pkin_hq.py').read()
k = s.index("\nif __name__ == '__main__':")
s = s[:k] + '\n' + extra + s[k:]
open('pkin.py', 'w').write(s)
import ast; ast.parse(s); print('ok')
