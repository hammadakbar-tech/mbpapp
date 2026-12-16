# Builds ussa.py (USA vs South America, 9:16 Short, 4-4 tie) from the Philippines vs Vietnam engine + the Pakistan vs India HQ layer.
# The South America side is one character slot ('SAM') whose flag, name and voice change every round.
s = open('phvn.py').read()
s = s[:s.index('# =================== Philippines vs Vietnam overrides')] + "\nif __name__ == '__main__':\n    main()\n"
s = s.replace('# Countryballs: Philippines vs Vietnam, Coffee vs Christmas (9:16 Short, multi-voice, multi-shot). The Philippines wins 5-3,\n# then asks viewers whether it should go "war mode".',
              '# Countryballs: USA vs South America (9:16 Short). Each round the USA faces a different South American country,\n# 8 rounds, the USA wins 5-3. Every number appears on the word that says it.')
s = s.replace('phvn.py', 'ussa.py').replace('edge_phvn', 'edge_ussa')
i = s.index("PH_C, VN_C = "); j = s.index("bt, w = C.bt, C.w")
s = s[:i] + '''PH_C, VN_C = hexc('#4F8CFF')[:3], hexc('#2BB673')[:3]
A_C, U_C = PH_C, VN_C
NARR = ('en-US-GuyNeural', '+8%')
VOICE = {'USA': ('en-US-EricNeural', '+6%'), 'SAM': ('es-AR-TomasNeural', '+6%')}
RIV = {'ar': ('ARGENTINA', 'es-AR-TomasNeural'), 'br': ('BRAZIL', 'pt-BR-AntonioNeural'), 'pe': ('PERU', 'es-PE-AlexNeural'), 'co': ('COLOMBIA', 'es-CO-GonzaloNeural'),
       've': ('VENEZUELA', 'es-VE-SebastianNeural'), 'cl': ('CHILE', 'es-CL-LorenzoNeural'), 'uy': ('URUGUAY', 'es-UY-MateoNeural')}
ROUND_RIV = {1: 'ar', 2: 'br', 3: 'pe', 4: 'co', 5: 've', 6: 'cl', 7: 'br', 8: 'uy'}
LINES = [
    ('h1', 'SAM', "USA! You call it soccer?!"),
    ('h2', 'USA', "Bring all of South America. I'm ready!"),
    ('h3', None, "One superpower versus a whole continent. Football, mountains, coffee… who wins?"),
    ('title', None, "USA versus South America. Eight rounds. One winner."),
    ('c1', None, "Round one: World Cups."),
    ('r1a', 'USA', "I have zero men's World Cups… yet!"),
    ('r1b', 'SAM', "I have three! Messi says hola!"),
    ('c2', None, "Round two: size."),
    ('r2a', 'SAM', "I'm eight point five million square kilometres!"),
    ('r2b', 'USA', "Nine point eight million. Bigger, buddy!"),
    ('c3', None, "Round three: tallest mountain."),
    ('r3a', 'USA', "Denali! Six thousand one hundred and ninety metres!"),
    ('r3b', 'SAM', "Huascarán! Six thousand seven hundred and sixty eight!"),
    ('c4', None, "Round four: people."),
    ('r4a', 'SAM', "Fifty three million Colombians!"),
    ('r4b', 'USA', "Three hundred and forty million Americans!"),
    ('c5', None, "Round five: tallest waterfall."),
    ('r5a', 'USA', "Yosemite Falls, seven hundred and thirty nine metres!"),
    ('r5b', 'SAM', "Angel Falls! Nine hundred and seventy nine. The tallest on Earth!"),
    ('c6', None, "Round six: coastline."),
    ('r6a', 'SAM', "Six thousand four hundred kilometres of coast!"),
    ('r6b', 'USA', "Nearly twenty thousand. Triple!"),
    ('c7', None, "Round seven: Nobel Prizes."),
    ('r7a', 'SAM', "Nobel Prizes? I have zero. But I have Pelé!"),
    ('r7b', 'USA', "I have over four hundred Nobel Prizes!"),
    ('c8', None, "Final round: Olympic gold."),
    ('r8a', 'SAM', "I won two Olympic golds in football!"),
    ('r8b', 'USA', "I have over one thousand Olympic gold medals!"),
    ('e1', 'SAM', "Five three?! Okay, okay… good game, USA."),
    ('e2', 'USA', "Thanks! Now who should I fight next?"),
    ('cta', None, "The USA wins, five to three! Who should the USA fight next? Comment below, and subscribe!")]
SPK = {k: s for k, s, _ in LINES}
RD = {1: ('WORLD CUPS', 'U', ('r1b', 'hola')), 2: ('SIZE', 'A', ('r2b', 'Bigger')), 3: ('TALLEST MOUNTAIN', 'U', ('r3b', 'sixty')), 4: ('PEOPLE', 'A', ('r4b', 'Americans')),
      5: ('TALLEST WATERFALL', 'U', ('r5b', 'Earth')), 6: ('COASTLINE', 'A', ('r6b', 'Triple')), 7: ('NOBEL PRIZES', 'A', ('r7b', 'Prizes')), 8: ('OLYMPIC GOLD', 'A', ('r8b', 'medals'))}
NR = 8
SHOTS = {
    'r1a': [(None, 'close'), ('zero', 'map:wc_us')], 'r1b': [(None, 'low'), ('three', 'map:wc_sa')],
    'r2a': [(None, 'two'), ('eight', 'map:size_sa')], 'r2b': [(None, 'close'), ('Nine', 'map:size_us')],
    'r3a': [(None, 'ots'), ('Six', 'map:mtn_us')], 'r3b': [(None, 'low'), ('Six', 'map:mtn_sa')],
    'r4a': [(None, 'close'), ('Fifty', 'map:pop_sa')], 'r4b': [(None, 'two'), ('Three', 'map:pop_us')],
    'r5a': [(None, 'ots'), ('seven', 'map:fall_us')], 'r5b': [(None, 'close'), ('Nine', 'map:fall_sa')],
    'r6a': [(None, 'two'), ('Six', 'map:coast_sa')], 'r6b': [(None, 'low'), ('twenty', 'map:coast_us')],
    'r7a': [(None, 'close'), ('zero', 'map:nobel_sa')], 'r7b': [(None, 'ots'), ('four', 'map:nobel_us')],
    'r8a': [(None, 'two'), ('two', 'map:gold_sa')], 'r8b': [(None, 'close'), ('one', 'map:gold_us')]}
C.BEATS = [(k, s, None, None, None, None, None) for k, _, s in LINES]; C.HOOK = ('h1', 'h2', 'h3')
C.SAY = {None: {}}
C.HOT = ('usa', 'america', 'tie', 'tiebreaker', 'comment', 'subscribe', 'winner', 'wins')
C.TAIL_OVERRIDE = {'h1': 0.12, 'h2': 0.2, 'h3': 0.4, 'title': 0.5, 'e1': 0.3, 'e2': 0.35, 'cta': 3.6, **{f'c{i}': 0.15 for i in range(1, 9)},
                   **{k: 0.25 for k, s, _ in LINES if s and k[0] == 'r'}, **{RD[i][2][0]: 1.0 for i in RD}}
def _riv_of_key(k):
    if k in ('h1',): return 'br'
    if k in ('e1', 'e2'): return 'ar'
    return ROUND_RIV.get(int(k[1]), 'br') if k[0] == 'r' and k[1].isdigit() else 'br'
''' + s[j:]
s = s.replace("VOICE_OF = {C.say(k, s): (VOICE[sp] if sp else NARR) for k, sp, s in LINES}",
              "VOICE_OF = {C.say(k, s): ((RIV[_riv_of_key(k)][1], '+6%') if sp == 'SAM' else VOICE[sp] if sp else NARR) for k, sp, s in LINES}")
assert "RIV[_riv_of_key(k)]" in s
s = s.replace("'Philippines'", "'USA'").replace("'Vietnam'", "'SAM'")
s = s.replace("(('PH', 'USA', ['Malaysia', 'Indonesia', 'Taiwan', 'SAM', 'Brunei'])", "(('PH', 'Philippines', ['Malaysia', 'Indonesia', 'Taiwan', 'Vietnam', 'Brunei'])")
assert "('PH', 'Philippines'" in s
s = s.replace("B.FL['USA'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'ph.png')); B.FL['SAM'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'vn.png'))",
              "B.FL['USA'] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', 'us.png'))\n        for c in RIV: B.FL[c] = cairo.ImageSurface.create_from_png(os.path.join(d, 'flags', c + '.png'))\n        B.FL['SAM'] = B.FL['br']")
assert "for c in RIV" in s
s = s.replace("(('A', 250, PH_C, sn, 'PHILIPPINES'), ('U', 830, VN_C, ss, 'VIETNAM'))", "(('A', 250, PH_C, sn, 'USA'), ('U', 830, VN_C, ss, 'S. AMERICA'))")
s = s.replace("('FINAL: 5 — 3' if", "('FINAL: 5 — 3' if")
s = s.replace("txt = ('PHILIPPINES' if win == 'A' else 'VIETNAM') + ' WINS'", "txt = ('USA' if win == 'A' else RIV[ROUND_RIV[i]][0]) + ' WINS'")
s = s.replace("ICON = {1: '☕', 2: '🏖️', 3: '🍚', 4: '🏝️', 5: '🛵', 6: '👥', 7: '🗣️', 8: '🎄'}", "ICON = {1: '⚽', 2: '📏', 3: '🏔️', 4: '👥', 5: '💦', 6: '🏖️', 7: '🏅', 8: '🥇'}")
s = s.replace("def set_of(name, cr, t): (set_philippines if name == 'USA' else set_vietnam)(cr, t)", "def set_of(name, cr, t): (set_usa if name == 'USA' else set_sam)(cr, t)")
s = s.replace("boom(w('h2', 'home') - 0.05, 0.8)", "boom(w('h2', 'ready') - 0.05, 0.8)")
s = s.replace("whoosh(w('h3', 'USA') - 0.2, 0.35, 0.6); ", "whoosh(w('h3', 'Football') - 0.2, 0.35, 0.6); ")
s = s.replace("for wd in ('USA', 'SAM', 'Eight', 'winner'): boom(w('title', wd), 0.7)", "for wd in ('USA', 'South', 'Eight', 'winner'): boom(w('title', wd), 0.7)")
s = s.replace("boom(w('cta', 'war'), 0.7); pop(w('cta', 'go'), 0.14, 900); pop(w('cta', \"don't\"), 0.14, 1200)", "boom(w('cta', 'wins'), 0.8); [pop(w('cta', 'next') + 0.3 + j * 0.25, 0.12, 900 + 200 * j) for j in range(3)]")
for x in ["w('h2', 'ready')", "w('h3', 'Football')", "'South', 'Eight'", "w('cta', 'next')", "RIV[ROUND_RIV[i]][0]", "set_usa if name"]: assert x in s, x
usa = '\n'.join(open('usjp.py').read().split('\n')[173:189]) + '\n'
hq = open('pkin_hq.py').read()
extra = usa + hq + '\n' + open('ussa_scenes.py').read()
k = s.index("\nif __name__ == '__main__':")
s = s[:k] + '\n' + extra + s[k:]
open('ussa.py', 'w').write(s)
import ast; ast.parse(s); print('ok')
