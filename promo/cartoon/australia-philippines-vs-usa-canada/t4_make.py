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
 ('SIZE', '📏', 'B', [('Philippines', "Together we're eight million square kilometres!", ''), ('Canada', "Sorry… I'm ten million. Alone.", ''),
                     ('Australia', "Mate, that's not fair.", ''), ('USA', "Plus my nine point eight. Almost twenty million! We win!", '')], 'win', 'area',
  {'Australia': 7.69, 'Philippines': 0.30, 'USA': 9.83, 'Canada': 9.98}, 'MILLION KM²'),
 ('CORAL REEFS', '🪸', 'A', [('USA', "I have reefs in Hawaii and Florida!", ''), ('Australia', "I have the Great Barrier Reef. The biggest on Earth!", ''),
                           ('Canada', "Sorry… I have zero reefs.", ''), ('Philippines', "And I'm in the Coral Triangle! Reef team wins!", '')], 'wins', 'sum',
  {'USA': 1, 'Australia': 17, 'Canada': 0, 'Philippines': 9}, '% OF WORLD REEFS'),
 ('PEOPLE', '👥', 'B', [('Australia', "Twenty-eight million Aussies!", ''), ('USA', "Three hundred and forty million Americans!", ''),
                       ('Philippines', "Plus one hundred and twelve million Filipinos!", ''), ('Canada', "Sorry… plus forty-one million Canadians. We win!", '')], 'win', 'sum',
  {'Australia': 27.6, 'USA': 340, 'Philippines': 112.7, 'Canada': 41.5}, 'MILLION PEOPLE'),
 ('YOUNGEST', '🎂', 'A', [('Canada', "My average age is forty-two. Sorry.", ''), ('Philippines', "Mine is twenty-seven!", ''),
                         ('USA', "Mine is thirty-nine.", ''), ('Australia', "Mine's thirty-eight. Young team wins, mate!", '')], 'wins', 'avg_low',
  {'Canada': 41.6, 'Philippines': 27.1, 'USA': 38.9, 'Australia': 38.4}, 'MEDIAN AGE · YOUNGER WINS'),
 ('COASTLINE', '🏖️', 'B', [('Philippines', "Thirty-six thousand kilometres of coast!", ''), ('USA', "I have twenty thousand!", ''),
                          ('Australia', "Plus my twenty-five thousand. Sixty-two thousand!", ''), ('Canada', "Sorry. Two hundred thousand. Just me. The longest on Earth!", '')], 'Earth', 'sum',
  {'Philippines': 36289, 'USA': 19924, 'Australia': 25760, 'Canada': 202080}, 'KM OF COASTLINE'),
 ('BANANAS', '🍌', 'A', [('USA', "I eat lots of bananas!", ''), ('Philippines', "I grow almost six million tonnes of them!", ''),
                        ('Canada', "Sorry… I grow zero bananas. Too cold.", ''), ('Australia', "Plus my bananas from Queensland. Banana team wins!", '')], 'wins', 'sum',
  {'USA': 0.004, 'Philippines': 5.9, 'Canada': 0, 'Australia': 0.4}, 'MILLION TONNES A YEAR'),
 ('HAPPINESS', '😊', 'B', [('Philippines', "My happiness rank is fifty-seven.", ''), ('Canada', "Sorry, I'm eighteen.", ''),
                          ('Australia', "I'm number eleven, mate!", ''), ('USA', "I'm twenty-four. Team average: twenty-one! We win!", '')], 'win', 'avg_low',
  {'Philippines': 57, 'Canada': 18, 'Australia': 11, 'USA': 24}, 'WORLD HAPPINESS RANK · LOWER WINS'),
 ('CHRISTMAS', '🎄', 'A', [('USA', "I celebrate Christmas for a whole month!", ''), ('Australia', "I have Christmas at the beach, mate!", ''),
                          ('Canada', "Sorry… one month for me too.", ''), ('Philippines', "I start in September! Four months! The longest Christmas on Earth!", '')], 'Earth', 'avg_high',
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
b = b.replace("'Russia'", "'USA'").replace("'India'", "'Canada'")
open('t4_body.py', 'w').write(b)

c = open('t3_build.py').read()
c = c.replace("AG = open('tagteam.py').read().split('\\n')", "AG = open('tagteam.py').read().split('\\n'); US = open('usjp.py').read().split('\\n')")
c = c.replace("seg(221, 242, AG)", "seg(204, 220, AG) + seg(174, 189, US)")
c = c.replace("t3_", "t4_").replace("tag3.py", "tag4.py").replace("edge_tag3", "edge_tag4").replace("Team Titans (Russia + India)", "Team North America (USA + Canada)")
assert "US = open" in c and "seg(174, 189, US)" in c
open('t4_build.py', 'w').write(c)
shutil.copy('t3_audio.py', 't4_audio.py'); print('ok')
