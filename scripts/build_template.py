"""<slug> long-form timeline. Copy to the project as build.py, replace every scene, run `python3 build.py` (prints the 3-second-rule
check), then stills. Full worked example: assets/examples/agent-drift/build.py (15:45, 60+ scenes).
Times: OUTPUT seconds from vw_lines.txt. Anchor beats with a('word', approx_time)."""
import sys, os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/camera-longform/scripts'))
from build_lib import *

# ---------------- INTRO (0 → ~100 s): evidence first, the promise inside 10 s ----------------
ev('shot_id', 0.0, 4.0, 'site.com · Mon 2026', hl=[(0, a('word', 1.8))], z0=1.45, z1=1.08, pullAt=1.6)
side(4.0, 10.0, [{'at': 4.3, 'text': 'Setup line', 'size': 40}, {'at': a('word', 6), 'text': 'The ^^key^^ line.', 'big': True},
                 {'at': a('word', 9), 'chip': 'handwritten aside', 'tone': 'accent'}], kicker='Source · Org')
sc('sting', 10.0, 14.0, kicker='liwu codes · <series>', title='<Topic> ^^word^^.', line='Why it **matters** in one line.')
pop(14.0, 16.5, 'aside while full-face', x=1440, y=300, rot=3)

# ---------------- THE PLAN: contents card (3 moves, the gem last) ----------------
sc('contents', 20.0, 40.0, kicker='3 moves', title='From A to ^^B^^.', pull=pull(560, 640, 1.2, 3),
   items=[dict(at=a('one', 22), title='Move one', sub='short why'), dict(at=a('two', 24), title='Move two', sub='short why'),
          dict(at=a('three', 26), title='Move three', sub='the gem')], chain=['works on my laptop', 'enterprise production'], chainAt=a('laptop', 30))

# ---------------- ACTS: card → explanation (diagram / code (dark) / chart / ledger / trace / evidence) ----------------
sc('card', 60.0, 63.2, act=1, kicker='Move 1 of 3', title='Move one, as an imperative.')
sc('diagram', 63.2, 80.0, kicker='How it works', title='One **thing**, step by step.', pull=pull(800, 400, 1.3, 4),
   nodes=[dict(id='a', x=120, y=330, w=340, h=130, icon='client', title='Customer', sub='does X', at=a('customer', 64)),
          dict(id='b', x=760, y=330, w=380, h=130, icon='llm agent', title='Your agent', sub='does Y', at=a('agent', 66))],
   edges=[dict(a='a', b='b', at=67)], packets=[dict(a='a', b='b', s=67.5, e=68.8, label='request')],
   states=[dict(node='b', at=a('wrong', 75), badge='goes wrong', tone='warn')],
   notes=[dict(at=a('so', 78), text='The takeaway in one line, with a ==mark==.', y=880)])
mom(a('skips', 79), 'skipped a check')            # cross: reject SFX; ok=True: tick + ching

# ---------------- RECAP + CTA ----------------
sc('cta', 120.0, 140.0, big='How are you doing ^^X^^?', kicker='Over to you',
   lines=[dict(at=a('comment', 125), text='Drop the comment · the lesson · the correction.')])
pop(140.0, TOTAL, 'ciao', x=1450, y=300, size=60)

finalize(acts=['Move one', 'Move two', 'Move three'],
         sections=[dict(**{'from': 0, 'to': 20, 'label': '<TOPIC>'}), dict(**{'from': 20, 'to': 60, 'label': 'THE PLAN'}), dict(**{'from': 60, 'to': TOTAL, 'label': '01 · MOVE ONE'})],
         cover=dict(until=0.45, kicker='topic · series', lines=['Three-line', '^^cover^^', 'headline.'], question='Is your X next?', img='cover_img', caption='source · credit'),
         jokes={'boing': [], 'alarm': [], 'bwomp': [], 'rimshot': [], 'sparkle': []},
         chimes=[])
