# Writes t4_head.py / t4_body.py / t4_build.py / t4_audio.py for Team Pacific (AUS + PH) vs Team North America (USA + Canada).
import shutil
s = open('t3_head.py').read()
i = s.index("TA_C, TB_C"); j = s.index("NR = len(ROUNDS)")
new = '''TA_C, TB_C = hexc('#FFC233')[:3], hexc('#FF5A5F')[:3]
A_C, U_C = TA_C, TB_C
COL = {'Australia': hexc('#FFC233')[:3], 'Philippines': hexc('#3D7BFF')[:3], 'USA': hexc('#4F8CFF')[:3], 'Canada': hexc('#FF4D5A')[:3]}
TEAM = {'Australia': 'A', 'Philippines': 'A', 'USA': 'B', 'Canada': 'B'}
TNAME = {'A': 'TEAM PACIFIC', 'B': 'TEAM N. AMERICA'}; TMEM = {'A': ('Australia', 'Philippines'), 'B': ('USA', 'Canada')}
NARR = ('en-US-GuyNeural', '+8%')
VOICE = {'Australia': ('en-AU-WilliamNeural', '+8%'), 'Philippines': ('fil-PH-AngeloNeural', '+8%'), 'USA': ('en-US-EricNeural', '+6%'), 'Canada': ('en-CA-LiamNeural', '+8%')}
ROUNDS = [
 ('SIZE', '📏', 'B', [('Philippines', "I'm three hundred thousand square kilometres!", 'three'), ('Canada', "Sorry… I'm ten million. Alone.", 'ten'),
                     ('Australia', "I'm seven point seven million, mate!", 'seven'), ('USA', "I'm nine point eight. Total: almost twenty million! We win!", 'nine|Total')], 'win', 'area',
  {'Australia': 7.69, 'Philippines': 0.30, 'USA': 9.83, 'Canada': 9.98}, 'MILLION KM²'),
 ('CORAL REEFS', '🪸', 'A', [('USA', "I have one percent of the world's reefs.", 'one'), ('Australia', "I have seventeen percent. The Great Barrier Reef!", 'seventeen'),
                           ('Canada', "Sorry… I have zero reefs.", 'zero'), ('Philippines', "I have nine percent! Total: twenty-six! Reef team wins!", 'nine|Total')], 'wins', 'sum',
  {'USA': 1, 'Australia': 17, 'Canada': 0, 'Philippines': 9}, '% OF WORLD REEFS'),
 ('PEOPLE', '👥', 'B', [('Australia', "Twenty-eight million Aussies!", 'Twenty'), ('USA', "Three hundred and forty million Americans!", 'Three'),
                       ('Philippines', "One hundred and twelve million Filipinos!", 'One'), ('Canada', "Sorry… forty-one million Canadians. Total: three hundred and eighty million! We win!", 'forty|Total')], 'win', 'sum',
  {'Australia': 27.6, 'USA': 340, 'Philippines': 112.7, 'Canada': 41.5}, 'MILLION PEOPLE'),
 ('YOUNGEST', '🎂', 'A', [('Canada', "My average age is forty-two. Sorry.", 'forty'), ('Philippines', "Mine is twenty-seven!", 'twenty'),
                         ('USA', "Mine is thirty-nine.", 'thirty'), ('Australia', "Mine's thirty-eight. Team average: about thirty-three! Young team wins!", 'thirty|Team')], 'wins', 'avg_low',
  {'Canada': 41.6, 'Philippines': 27.1, 'USA': 38.9, 'Australia': 38.4}, 'MEDIAN AGE · YOUNGER WINS'),
 ('COASTLINE', '🏖️', 'B', [('Philippines', "Thirty-six thousand kilometres of coast!", 'Thirty'), ('USA', "I have twenty thousand!", 'twenty'),
                          ('Australia', "I have twenty-six thousand, mate!", 'twenty'), ('Canada', "Sorry… two hundred thousand. The longest on Earth!", 'two')], 'Earth', 'sum',
  {'Philippines': 36289, 'USA': 19924, 'Australia': 25760, 'Canada': 202080}, 'KM OF COASTLINE'),
 ('BANANAS', '🍌', 'A', [('USA', "I grow almost zero bananas.", 'zero'), ('Philippines', "I grow almost six million tonnes!", 'six'),
                        ('Canada', "Sorry… zero. Too cold.", 'zero'), ('Australia', "And I grow four hundred thousand tonnes! Banana team wins!", 'four')], 'wins', 'sum',
  {'USA': 0.004, 'Philippines': 5.9, 'Canada': 0, 'Australia': 0.4}, 'MILLION TONNES A YEAR'),
 ('HAPPINESS', '😊', 'B', [('Philippines', "My happiness rank is fifty-seven.", 'fifty'), ('Canada', "Sorry, I'm eighteen.", 'eighteen'),
                          ('Australia', "I'm number eleven, mate!", 'eleven'), ('USA', "I'm twenty-four. Team average: twenty-one! We win!", 'twenty|Team')], 'win', 'avg_low',
  {'Philippines': 57, 'Canada': 18, 'Australia': 11, 'USA': 24}, 'WORLD HAPPINESS RANK · LOWER WINS'),
 ('CHRISTMAS', '🎄', 'A', [('USA', "I celebrate Christmas for one month!", 'one'), ('Australia', "One month for me too, at the beach!", 'One'),
                          ('Canada', "Sorry… one month for me too.", 'one'), ('Philippines', "Four months! I start in September! The longest Christmas on Earth!", 'Four')], 'Earth', 'avg_high',
  {'USA': 1, 'Australia': 1, 'Canada': 1, 'Philippines': 4}, 'MONTHS (APPROX.)')]
'''
s = s[:i] + new + s[j:]
a = s.index("LINES = [('h1'"); b = s.index("RD = {}")
s = s[:a] + '''LINES = [('h1', 'USA', "Australia! Philippines! You two… against US?"),
         ('h2', 'Canada', "Sorry… but you're going down, eh!"),
         ('h3', 'Philippines', "Australia… they're the size of a continent!"),
         ('h4', 'Australia', "So are we, mate. Let's go!"),
         ('title', None, "Team Pacific versus Team North America. Eight rounds. Only one team wins!")]
''' + s[b:]
R = [("else 'Team Titans'}!", "else 'Team North America'}!"),
     ("('e2', 'India', \"Then let the viewers decide!\")", "('e2', 'Canada', \"Sorry… then let the viewers decide!\")"),
     ("C.SAY = {None: {'Diwata-1': 'Dee-wah-tah one', 'Aryabhata': 'Arya-bhata', 'Sputnik': 'Sput-nik'}}", "C.SAY = {None: {}}"),
     ("C.HOT = ('pacific', 'titans',", "C.HOT = ('pacific', 'america', 'sorry',")]
for x, y in R:
    assert x in s, x; s = s.replace(x, y)
open('t4_head.py', 'w').write(s)

b = open('t3_body.py').read()
R = [("('Russia', 'ru'), ('India', 'in')", "('USA', 'us'), ('Canada', 'ca')"),
     ("{'Australia': 'India', 'Philippines': 'Russia', 'Russia': 'Philippines', 'India': 'Australia'}", "{'Australia': 'Canada', 'Philippines': 'USA', 'USA': 'Philippines', 'Canada': 'Australia'}"),
     ("'Russia': set_russia, 'India': set_india", "'USA': set_usa, 'Canada': set_canada"),
     ("(('h1', 'Philippines', sh_close, 'happy'), ('h2', 'Australia', sh_team, 'happy'), ('h3', 'Russia', sh_low, 'angry'), ('h4', 'India', sh_team, 'angry'))",
      "(('h1', 'USA', sh_close, 'angry'), ('h2', 'Canada', sh_team, 'angry'), ('h3', 'Philippines', sh_low, 'shock'), ('h4', 'Australia', sh_team, 'angry'))"),
     ("emoji(cr, '❄️', 860, 820,", "emoji(cr, '🌎', 860, 820,"), ("emoji(cr, '👥', 540, 1450,", "emoji(cr, '🦘', 540, 1450,"),
     ("set_india(cr, t); ball(cr, 'India',", "set_canada(cr, t); ball(cr, 'Canada',"),
     ("nametag(cr, 'India', 540, 1640, col_of('India')); emoji(cr, '🙏',", "nametag(cr, 'Canada', 540, 1640, col_of('Canada')); emoji(cr, '🍁',"),
     ("('🏏', 'CRICKET?'), ('🍛', 'FOOD?'), ('⚽', 'FOOTBALL?')", "('🏀', 'BASKETBALL?'), ('🍔', 'FOOD?'), ('🦘', 'ANIMALS?')"),
     ("'TITANS'", "'N. AMERICA'"),
     ("    if unit == 'MILLION PEOPLE':", "    if unit.startswith('%'): return f'~{v:g}%' if v else '0%'\n    if unit.startswith('MILLION TONNES'): return '~0' if v < 0.05 else f'{v:g}M'\n    if unit == 'MILLION PEOPLE':")]
for x, y in R:
    assert x in b, x; b = b.replace(x, y)
b = b.replace("    spoke = {sp: bt(f'r{i}{\"abcd\"[j]}')['start'] + 0.2 for j, (sp, _, _) in enumerate(lines)}",
 "    spoke = {sp: (w(f'r{i}{\"abcd\"[j]}', cue.split('|')[0]) - 0.05 if cue else bt(f'r{i}{\"abcd\"[j]}')['start'] + 0.2) for j, (sp, _, cue) in enumerate(lines)}\n"
 "    def tot_t(tm):\n"
 "        last_sp, _, last_cue = lines[-1]\n"
 "        if TEAM[last_sp] == tm and '|' in last_cue: return w(f'r{i}d', last_cue.split('|')[1]) - 0.45\n"
 "        return max(spoke[n] for n in TMEM[tm]) + 0.25")
b = b.replace("tk = max(spoke[n] for n in TMEM[tm]); kk", "tk = tot_t(tm); kk")
b = b.replace("    shots = [(b['start'], ['close', 'team', 'low', 'four'][(i + j) % 4]), (b['start'] + 0.45 * d, 'stat')]",
 "    cue = ROUNDS[i - 1][3][j][2].split('|')[0]; tc = w(key, cue)            # cut to the table just before the number is spoken\n"
 "    cut = min(tc - 0.12, max(b['start'] + 0.35, tc - 0.4))\n"
 "    shots = [(b['start'], ['close', 'team', 'low', 'four'][(i + j) % 4]), (cut, 'stat')]")
assert "cut to the table" in b
assert b.count("and shown == 2:") >= 2
b = b.replace("and shown == 2:", "and shown == 2 and t >= tot_t(tm) + 0.4:")
assert "def tot_t" in b and "tk = tot_t(tm)" in b
b = b.replace("'Russia'", "'USA'").replace("'India'", "'Canada'")
open('t4_body.py', 'w').write(b)

c = open('t3_build.py').read()
c = c.replace("AG = open('tagteam.py').read().split('\\n')", "AG = open('tagteam.py').read().split('\\n'); US = open('usjp.py').read().split('\\n')")
c = c.replace("seg(221, 242, AG)", "seg(204, 220, AG) + seg(174, 189, US)")
c = c.replace("t3_", "t4_").replace("tag3.py", "tag4.py").replace("edge_tag3", "edge_tag4").replace("Team Titans (Russia + India)", "Team North America (USA + Canada)")
assert "US = open" in c and "seg(174, 189, US)" in c
open('t4_build.py', 'w').write(c)
shutil.copy('t3_audio.py', 't4_audio.py'); print('ok')
