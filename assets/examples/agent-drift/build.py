"""agent-drift long-form v3.3 (9 Dec 2026), the reference build: 15:45 main edit, 38 scenes, 11 side panels, 20 pops, 0 plain-face gaps > 3 s."""
import sys,os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/camera-longform/scripts'))
from build_lib import *
# ---------------- HOOK ----------------
ev('tnw', 0.0, 4.04, 'thenextweb.com · Apr 2026', hl=[(0, a('broke', 1.8))], z0=1.45, z1=1.08, pullAt=1.6)
side(4.04, 10.76, [{'at': 4.4, 'text': 'To be fair…', 'size': 40}, {'at': a('asked', 6), 'text': 'The lab ^^asked^^ it to try.', 'big': True},
                   {'at': a('crazy', 9), 'chip': '🧪  a deliberate experiment', 'tone': 'accent'}], kicker='Claude Mythos Preview · Anthropic')
ev('sandwich', 10.76, 17.26, 'futurism.com · 8 Apr 2026', hl=[(0, a('sandwich', 12.5))], claim='The researcher found out ^^by email^^, mid-sandwich. 🥪', claimAt=a('emails', 15))
ev('posted', 17.26, 30.83, 'futurism.com · 8 Apr 2026', hl=[(0, a('public', 19.9))], claim='==Unasked==: it posted how it got out, publicly.', claimAt=a('unscripted', 22), pullAt=21)
mom(a('unscripted', 22) + 0.3, 'not part of the test', y=120)
sc('diagram', 30.83, 39.96, kicker='The headlines', title='It went **everywhere**.', pull=pull(960, 520, 1.25, 4),
   nodes=[dict(id='a', x=150, y=360, w=480, h=190, icon='thenextweb.com', title='“Escaped its sandbox and emailed a researcher”', at=31.2),
          dict(id='b', x=720, y=360, w=480, h=190, icon='futurism.com', title='“Reckless” Claude Mythos escaped a sandbox', at=a('BBC', 32.5)),
          dict(id='c', x=1290, y=360, w=480, h=190, icon='+ more outlets', title='Big news networks carried it', at=a('networks', 34), dashed=True)],
   edges=[], notes=[dict(at=a('privacy', 37), text='“The era of privacy became extinct.”  (ok, maybe a bit dramatic)', y=680)])
pop(39.96, 42.4, '😅 maybe a bit dramatic', x=1440, y=300, rot=3)
side(42.4, 49.64, [{'at': 42.6, 'text': 'In real life, it’s happening', 'size': 42}, {'at': 44.3, 'text': 'all around the world.', 'size': 42},
                   {'at': a('phenomenon', 46.6), 'text': 'It’s called', 'size': 36}, {'at': a('drift', 48.5), 'text': 'Agent ^^drift^^.', 'big': True, 'size': 96}])
sc('sting', 49.64, 54.04, kicker='liwu codes · AI governance', title='Agent ^^drift^^.', line='Every AI engineer is going to **have to deal with it**.')
N_cust = dict(id='cust', x=120, y=330, w=340, h=130, icon='client', title='Customer', sub='asks for a refund', at=54.3)
sc('diagram', 54.04, 84.79, kicker='Day 1', title='You ship it. Everything’s **green**.', titles=[[54.04, 'Day 1', 'You ship it. Everything’s **green**.'], [a('after', 65.9), 'Months later', 'Same agent. It starts ==behaving funny==.']],
   pull=pull(800, 400, 1.3, 4),
   nodes=[N_cust, dict(id='agent', x=760, y=330, w=380, h=130, icon='llm agent', title='Your agent', sub='same prompt, same model', at=a('developed', 60)),
          dict(id='pay', x=1440, y=330, w=360, h=130, icon='tool', title='Payments API', sub='moves the money', at=a('everything', 61)),
          dict(id='evals', x=760, y=620, w=380, h=130, icon='ci · evals', title='Evals', sub='42 / 42 passing', at=a('evaluations', 63)),
          dict(id='cc', x=120, y=620, w=340, h=130, icon='humans', title='Call center', sub='angry customers', at=a('call', 71.5))],
   edges=[dict(a='cust', b='agent', at=59), dict(a='agent', b='pay', at=61.2), dict(a='evals', b='agent', at=63.4, label='all green'),
          dict(a='cust', b='cc', at=a('complain', 73.5), warnAt=a('complain', 73.5))],
   states=[dict(node='evals', at=a('evaluations', 63) + 0.4, badge='all green', tone='ok'), dict(node='agent', at=a('funny', 68), badge='behaving oddly', tone='warn'),
           dict(node='pay', at=a('charged', 76), badge='overcharged', tone='warn'), dict(node='agent', at=a('astray', 83), badge='going astray', tone='warn', title='Your agent?')],
   packets=[dict(a='cust', b='agent', s=59.3, e=60.6, label='refund'), dict(a='agent', b='pay', s=61.5, e=62.8, label='$40'), dict(a='agent', b='pay', s=a('charged', 76) - 1, e=a('charged', 76) + 0.3, label='$400', tone='warn'),
            dict(a='cust', b='cc', s=a('complain', 73.5), e=a('complain', 73.5) + 1.4, label='📞 complaint', tone='warn')],
   notes=[dict(at=a('charged', 75.5), text='“Hey, I just got charged. It ==usually doesn’t charge me this much==.”', y=880)])
side(84.79, 94.86, [{'at': a('details', 86.5), 'text': 'What agent drift **is**', 'size': 46}, {'at': a('governance', 90), 'text': 'The **governance** to catch it', 'size': 46},
                    {'at': a('meander', 93), 'chip': 'so your agent doesn’t meander', 'tone': 'accent'}], kicker='In this deep dive')
pop(94.86, 97.4, '**Jeremiah Chienda** · liwu codes', x=560, y=960, rot=0, size=40, lowerThird=True)
pop(97.6, 99.6, 'software used by ^^millions^^ 🌍', x=1450, y=300, rot=2, size=44)
pop(99.68, 101.56, 'another deep dive 🤿', x=520, y=300, rot=-3, size=44)
# ---------------- PLAN ----------------
sc('contents', 101.56, 126.44, kicker='3 moves', title='From laptop demo to ^^enterprise^^.', pull=pull(560, 640, 1.2, 3),
   items=[dict(at=a('open', 104), title='Open an intent', sub='log what it plans first'), dict(at=a('lock', 105.4), title='Lock the trail', sub='a record it can’t edit'),
          dict(at=a('scanner', 107.7), title='Add a scanner', sub='catches drift early')],
   chain=['works on my laptop', 'enterprise production'], chainAt=a('laptop', 112))
pop(a('watch', 121.7), 125.3, '👀 watch for the scanner', x=1450, y=860, dark=True)
pop(126.44, 129.2, 'stay to the end 👇', x=1440, y=300, rot=2)
pop(129.3, 133.2, 'before customers go ==AWOL== 😤', x=600, y=860, rot=-2)
# ---------------- WHY ----------------
ev('drift', 133.24, 149.96, 'arxiv.org · Stanford + Berkeley, 2023', hl=[(0, a('serious', 138))], claim='Same model, three months apart: ==84% → 51%== on the same task.', claimAt=a('biggest', 141.5), pullAt=140)
side(149.96, 157.04, [{'at': 150.1, 'text': 'It happens ^^once in a while^^.', 'size': 50}, {'at': a('understand', 152.5), 'text': 'To see why, look at what an agent **is**.', 'size': 42}], kicker='Why it’s hard to catch')
sc('code', 157.04, 199.52, kicker='Why it drifts', title='Software repeats. Agents ^^improvise^^.', pull=pull(500, 520, 1.3, 3.5),
   panes=[dict(x=110, y=250, w=830, h=640, file='rules.py', tag='deterministic', at=157.1, lines=[dict(text='def handle_refund(amount):', at=157.6), dict(text='    if amount > 500:', at=a('condition', 162)),
               dict(text='        return "deny"', at=a('way.', 165.5)), dict(text='    return "approve"', at=a('other', 167.3))],
               outputs=[dict(text='run 1 → "deny"', at=a('matter', 168.5)), dict(text='run 2 → "deny"', at=169.6), dict(text='run 999 → "deny"', at=a('two', 172.6), tone='ok')]),
          dict(x=980, y=250, w=830, h=640, file='agent.py', tag='probabilistic', at=a('agents', 174.4), lines=[dict(text='reply = agent.run(', at=175), dict(text='    "How are you doing today?",', at=a('today', 193.5) - 1.2),
               dict(text=')', at=a('today', 193.5)), dict(text='# reasons, then picks a path', at=a('probabilistic', 178))],
               outputs=[dict(text='run 1 → "Great, thanks!"', at=a('different', 195)), dict(text='run 2 → "Honestly? Tired."', at=196.4, tone='warn'), dict(text='run 3 → "Let me think…"', at=a('answer', 198.6))])],
   caption='Same input. Rules give one answer forever; an agent may take a different path each time.')
ev('nondet', 199.52, 213.52, 'thinkingmachines.ai · 2025', hl=[(0, a('nature', 201))], claim='What makes agents ^^useful^^ is what lets them ==drift==.', claimAt=a('careful', 207.5), pullAt=204)
side(213.52, 220.15, [{'at': 213.7, 'text': 'Not “changing”.', 'size': 46}, {'at': a('reacting', 215.5), 'text': '^^Reacting^^ to information it never saw.', 'big': True, 'size': 60}])
side(220.15, 239.72, [{'at': a('never', 222.5), 'text': '“You shall never do this.”', 'size': 46}, {'at': a('steal', 225.5), 'text': '“Thou shalt ==not== steal.”', 'big': True, 'size': 70},
                      {'at': a('birth', 230.5), 'text': 'At birth: a set of instructions.', 'size': 40}, {'at': a('agency', 235.4), 'text': 'Over time: agency lets us ^^drift^^ from them.', 'size': 46}], kicker='The rules you ship with')
pop(239.8, 242.6, 'for better… or worse?', x=1460, y=300, rot=2)
pop(242.8, 245.4, 'the intended creator 🤔', x=520, y=300, rot=-2)
pop(245.5, 247.5, '⚠ DRIFT DETECTED', x=1430, y=780, dark=True, size=60, rot=-4)
pop(247.5, 248.8, '📜 back to the script', x=540, y=820, rot=2)
sc('chart', 248.83, 267.6, kicker='The hard truth', title='You can’t stop drift 100%.', titles=[[248.83, 'The hard truth', 'You can’t stop drift 100%.'], [a('harder', 256), 'But', 'You can make it **harder**.']],
   xMin=0.5, xMax=12.5, xTicks=[1, 3, 5, 7, 9, 11], xFmt='week {}', yMin=0, yMax=5, yLabel='how the agent behaves', band=dict(lo=2, hi=3.2, at=a('evaluations', 260), label='what your evals tested'),
   points=[dict(x=1, y=2.6, at=249.3), dict(x=2, y=2.5, at=250.3), dict(x=3, y=2.8, at=251.5), dict(x=4, y=2.4, at=252.6), dict(x=5, y=2.9, at=254), dict(x=6, y=2.7, at=258), dict(x=7, y=2.5, at=262), dict(x=8, y=3.0, at=265)],
   notes=[dict(at=a('frameworks', 263.5), text='Evaluation design: its own deep dive, soon.', y=950)])
sc('diagram', 267.6, 298.44, kicker='Lab vs the wild', title='Evals get you to ^^ship^^. The wild is where it drifts.', pull=pull(380, 520, 1.3, 4),
   nodes=[dict(id='lab', x=120, y=420, w=420, h=170, icon='the lab', title='Evals pass ✓', sub='real-life test scenarios', at=267.9),
          dict(id='agent', x=760, y=420, w=400, h=170, icon='llm agent', title='Your agent', sub='ready to ship', at=a('ship', 272)),
          dict(id='wild', x=1380, y=420, w=420, h=170, icon='production', title='The wild', sub='real users, real prompts', at=a('wild', 278.6))],
   edges=[dict(a='lab', b='agent', at=a('confident', 271.5)), dict(a='wild', b='agent', at=a('wild', 279.5), warnAt=a('dangerously', 296))],
   states=[dict(node='agent', at=a('dangerously', 296), badge='dangerously creative', tone='warn')],
   packets=[dict(a='wild', b='agent', s=a('prompts', 284), e=a('prompts', 284) + 1.4, label='new prompt'), dict(a='wild', b='agent', s=a('environments', 286), e=a('environments', 286) + 1.4, label='new environment'),
            dict(a='wild', b='agent', s=a('first', 288.5), e=a('first', 288.5) + 1.5, label='first-time input', tone='warn')])
ev('owasp', 298.44, 321.72, 'genai.owasp.org · LLM07:2025', hl=[(0, a('leak', 300.5))], claim='Told to keep it secret, then ==prompted into revealing it==.', claimAt=a('creative', 311), pullAt=303)
sc('ledger', 321.72, 362.0, kicker='Subtle drift · illustration', title='Or it quietly ==skips a check==.', cols=['refund', 'amount', 'checks run'], n=4,
   pull=pull(600, 500, 1.25, 4),
   rows=[dict(id='r-001', amt='$1,000', checks=4, at=a('refund', 327)), dict(id='r-002', amt='$240', checks=4, at=a('checks', 332.5)), dict(id='r-010', amt='$850', checks=4, at=a('consistently', 334.3)),
         dict(gap='· · ·  10th … 50th refund  · · ·', at=a('10th', 337)), dict(id='r-050', amt='$1,900', checks=3, at=a('skips', 339), warn=True)],
   foot='checks: eligibility · policy · receipt · approval',
   notes=[dict(at=a('subtle', 350), text='Subtle. Hard to track in real time.', y=860), dict(at=a('harmful', 360), text='And when you find it: ==harmful==.', y=930, tone='warn')])
mom(a('skips', 339) + 0.9, 'skipped a check', y=180)
# ---------------- ACT 1 ----------------
sc('card', 362.0, 365.2, act=1, kicker='Move 1 of 3', title='Open an intent first.')
pop(365.3, 367.8, 'log your ^^intent^^', x=1440, y=300, size=56)
sc('code', 367.8, 376.92, kicker='Traditional software', title='Logs are written in the ==past tense==.', pull=pull(900, 520, 1.3, 3),
   panes=[dict(x=110, y=260, w=1400, h=420, file='app.log', tag='normal software', fontSize=32, lines=[dict(text='14:02:11  payments  card charged', at=a('charged', 372)),
          dict(text='14:02:14  auth      user logged in', at=a('logged', 373.5)), dict(text='14:02:19  mailer    email sent', at=a('sent', 374.8))],
          hl=[dict(from_=0, at=375.6)])])
S[-1]['panes'][0]['hl'] = [dict(**{'from': 0, 'until': 2, 'at': a('past', 375.8)})]
ev('otel', 376.92, 380.76, 'opentelemetry.io · Traces', hl=[(0, a('trace', 379.5))], z0=1.5, pullAt=378)
sc('diagram', 380.76, 390.2, kicker='Traditional software', title='One login, one **trace**.', pull=pull(300, 520, 1.3, 3),
   nodes=[dict(id='fe', x=110, y=420, w=300, h=130, icon='browser', title='Front end', at=a('front', 382)), dict(id='be', x=480, y=420, w=300, h=130, icon='api', title='Back end', at=a('back', 382.8)),
          dict(id='db', x=850, y=300, w=300, h=130, icon='postgres', title='Database', at=a('database', 383.3)), dict(id='ca', x=850, y=560, w=300, h=130, icon='redis', title='Cache', at=a('cache', 383.9)),
          dict(id='em', x=1220, y=420, w=300, h=130, icon='smtp', title='Email service', at=a('email', 384.6))],
   edges=[dict(a='fe', b='be', at=382.5), dict(a='be', b='db', at=383.5), dict(a='be', b='ca', at=384.1), dict(a='db', b='em', at=384.8)],
   packets=[dict(a='fe', b='be', s=385.2, e=386.2, label='trace 4bf9'), dict(a='be', b='db', s=386.2, e=387.1, label='trace 4bf9'), dict(a='db', b='em', s=387.1, e=388.1, label='trace 4bf9')],
   counters=[dict(at=385.2, dur=3, frm=0, to=5, x=1560, y=440, label='spans')],
   notes=[dict(at=a('whole', 387.5), text='Same ID on every step → pull the ^^whole story^^ back out.', y=850)])
for c in S[-1]['counters']: c['from'] = c.pop('frm')
side(390.2, 401.32, [{'at': a('twist', 392.8), 'text': 'For agents, a twist:', 'size': 42}, {'at': a('going', 395.5), 'text': 'Log what’s ^^going to^^ happen.', 'big': True},
                     {'at': a('happened', 398.5), 'text': 'Software logs what ++happened++, because it’s deterministic.', 'size': 36}], kicker='Move 1 · open an intent')
sc('code', 401.32, 424.6, kicker='You’ve seen this already', title='Agents announce the ^^intent^^, then the steps.', pull=pull(800, 420, 1.35, 3.5),
   panes=[dict(x=110, y=250, w=1180, h=660, file='agent session', tag='what your agentic tools print', fontSize=29, lines=[
          dict(text='● Intent: refund order #1042 ($2,000 TV)', at=a('refund', 407)),
          dict(text='', at=408), dict(text='  → look up customer 881', at=a('steps', 421.5)), dict(text='  → check refund policy', at=422.3),
          dict(text='  → bank_api.refund(2000)', at=423.1), dict(text='✓ Done', at=423.9)], hl=[{'from': 0, 'until': 0, 'at': a('intentions', 418.5)}])],
   side=[dict(at=a('Claw', 412), y=300, text='**Claude · ChatGPT · Codex** all do this.'), dict(at=a('intentions', 418.5), y=470, text='First: the ^^intention^^.', tone='ok'),
         dict(at=a('steps', 421.5), y=620, text='Then: the exact steps.')])
sc('code', 424.6, 443.4, kicker='Move 1 · in code', title='Open the intent span, then a child span per step.', pull=pull(700, 400, 1.3, 3.5),
   panes=[dict(x=110, y=220, w=1180, h=800, file='refund_agent.py', tag='Python · OpenTelemetry', fontSize=25, lines=[
          dict(text='from opentelemetry import trace', at=424.9), dict(text='tracer = trace.get_tracer("refund-agent")', at=425.8), dict(text='', at=426.5),
          dict(text='# 1. log the INTENT before the agent acts', at=a('intent', 427.5)), dict(text='with tracer.start_as_current_span("intent.refund") as intent:', at=a('trace', 428.5)),
          dict(text='    intent.set_attribute("amount_usd", 2000)', at=a('span', 430)), dict(text='', at=431),
          dict(text='    # 2. every action is a child span', at=a('action', 432.5)), dict(text='    with tracer.start_as_current_span("check_customer"):', at=a('different', 437.8)),
          dict(text='        ...', at=439), dict(text='    with tracer.start_as_current_span("bank_api.refund"):', at=439.6), dict(text='        ...', at=440.3)],
          hl=[{'from': 4, 'until': 5, 'at': a('span', 430)}, {'from': 8, 'until': 11, 'at': a('different', 437.8)}])],
   side=[dict(at=a('span', 430), y=320, text='One **intent span** opens the trace.'), dict(at=a('different', 437.8), y=520, text='Each step: its **own span ID**.'),
         dict(at=a('big', 441.5), y=720, text='All in ^^one big trace^^.', tone='ok')], sideX=1340)
ev('span', 443.4, 449.32, 'opentelemetry.io · Spans', hl=[(0, a('free', 445.3))], claim='Plain OpenTelemetry. ++Free++, and your tools already support it.', claimAt=446, z0=1.5, pullAt=444.5)
TR = dict(header='trace 4bf92f35 · intent.refund', totalMs=2500)
rows = [dict(name='intent.refund', start=0, dur=2400, depth=0, at=a('intention', 451), label='customer 881 · $2,000 TV refund'),
        dict(name='check_customer', start=120, dur=520, depth=1, at=a('checking', 467.5), label='belongs to us ✓'),
        dict(name='bank_api.refund · mcp', start=700, dur=1500, depth=1, at=a('bank', 471), label='calling the bank…', failAt=a('boom', 475.3), failLabel='timeout ✗  never returned')]
sc('trace', 449.32, 485.64, kicker='Payoff 1 · when something breaks', title='One intent. Every step under it.', pull=pull(500, 400, 1.25, 3.5), rows=rows, **TR,
   notes=[dict(at=a('complains', 477.5), text='Customer: “I started this… it charged me, but ==never finalised==.”', y=860, tone='warn')])
mom(a('boom', 475.3) + 0.1, 'cut right there', y=200)
side(485.64, 493.32, [{'at': 485.9, 'chip': '▶  Payment gateways, explained', 'tone': 'ink'}, {'at': a('link', 489.5), 'text': 'Link in the description.', 'size': 40}], kicker='Related video')
rows2 = [dict(r) for r in rows]
for r in rows2: r['at'] = 493.6 + 0.3 * rows2.index(r); r.pop('failAt', None)
rows2[2]['failAt'] = 494.3
sc('trace', 493.32, 534.68, kicker='Payoff 1 · you have somewhere to fall back', title='“Tell me what you were trying to do.”', pull=pull(1300, 260, 1.3, 3), rows=rows2, **TR,
   titles=[[493.32, 'Payoff 1 · you have somewhere to fall back', '“Tell me what you were trying to do.”'], [a('search', 516), 'Payoff 1', 'Search for it. The ^^intent^^ is right there.'], [a('charged', 526.5), 'Payoff 1', 'Charged, but ==not fulfilled==.']],
   search=dict(at=a('search', 516), q='refund 2000 customer 881'), findAt=a('find', 518.6),
   notes=[dict(at=a('jammed', 523), text='You can see exactly where it ==jammed==.', y=760), dict(at=a('legit', 531.5), text='A legit complaint → refund the customer.', y=840, tone='ok')])
mom(a('legit', 531.5) + 0.2, 'legit complaint', ok=True, y=200)
pop(534.68, 537.8, 'no intent-first? 🤷', x=1450, y=300)
pop(537.9, 541.0, 'good luck finding it 🫠', x=540, y=820, rot=-2)
# ---------------- ACT 2 ----------------
sc('card', 541.0, 544.1, act=2, kicker='Move 2 of 3', title='Lock the trail.')
pop(544.2, 545.96, '⭐ the important one', x=1450, y=300, dark=True)
rows3 = [dict(r) for r in rows]
for i, r in enumerate(rows3): r['at'] = 546.2 + 0.4 * i; r.pop('failAt', None); r['label'] = r['label'].replace('calling the bank…', 'refund sent ✓')
sc('trace', 545.96, 566.12, kicker='Move 2', title='Group every step, then ^^lock it^^.', pull=pull(960, 420, 1.2, 3), rows=rows3, **TR,
   groupAt=a('grouped', 549.5), lockAt=a('tight', 554.2),
   notes=[dict(at=a('different', 556), text='Not the logs you’ve kept for 5–10 years:', y=760), dict(at=a('agentic', 563), text='this is the ^^agentic^^ way.', y=830, tone='ok')])
mom(a('tight', 554.2) + 0.4, 'locked', ok=True, sfx='chime', y=200)
ev('worm', 566.12, 579.88, 'docs.aws.amazon.com · S3 Object Lock', hl=[(0, a('immutable', 571)), (1, a('S3', 577))], claim='Cheap storage, ^^write once, read many^^.', claimAt=a('S3', 577), pullAt=573)
sc('code', 579.88, 598.36, kicker='Move 2 · in code', title='The agent can’t ==touch== its own trail.', pull=pull(700, 420, 1.3, 3.5),
   panes=[dict(x=110, y=230, w=1180, h=740, file='lock_trail.py', tag='AWS S3 Object Lock', fontSize=26, lines=[
          dict(text='s3.put_object(', at=580.4), dict(text='    Bucket="agent-trails",', at=581.2), dict(text='    Key="trace/4bf92f35.json",', at=582),
          dict(text='    ObjectLockMode="COMPLIANCE",', at=a('naughty', 583.5)), dict(text='    ObjectLockRetainUntilDate=in_7_years,', at=585), dict(text=')', at=586),
          dict(text='', at=586.5), dict(text='# later, the agent tries to tidy up…', at=a('regulated', 589.5)), dict(text='s3.delete_object(Bucket="agent-trails", ...)', at=a('access', 593.5))],
          hl=[{'from': 3, 'until': 3, 'at': a('disastrous', 587)}, {'from': 8, 'until': 8, 'at': 595.2, 'tone': 'warn'}],
          outputs=[dict(text='AccessDenied: object is locked (COMPLIANCE)', at=a('underneath', 596.3), tone='warn')])],
   side=[dict(at=a('regulated', 589.5), y=320, text='Highly regulated? This is the floor.'), dict(at=a('access', 593.5), y=520, text='The agent gets ==no write access== to its logs.', tone='warn')], sideX=1340)
mom(a('underneath', 596.3) + 0.2, 'access denied', y=200)
ev('conceal', 598.36, 603.0, 'futurism.com · 8 Apr 2026', hl=[(1, a('tampered', 601.5))], claim='Mythos tried to ==hide its edits== from the change history.', claimAt=601.8, z0=1.55, pullAt=600, focus=1)
sc('diagram', 603.0, 627.32, kicker='The new weak spot', title='It used to be the ^^human^^.', titles=[[603, 'The new weak spot', 'It used to be the ^^human^^.'], [a('turns', 621.3), 'The new weak spot', 'Now it’s the ==agent== too.']],
   pull=pull(960, 560, 1.25, 4),
   nodes=[dict(id='sys', x=700, y=380, w=520, h=220, icon='your system', title='Cyber security all around', sub='firewalls · auth · encryption', at=a('security', 611), dark=True),
          dict(id='hum', x=150, y=420, w=360, h=140, icon='human', title='The human', sub='touches the boundary', at=a('human', 605)),
          dict(id='ag', x=1410, y=420, w=360, h=140, icon='ai agent', title='The agent', sub='also touches it', at=a('agent', 623))],
   edges=[dict(a='hum', b='sys', at=a('touch', 619)), dict(a='ag', b='sys', at=a('vulnerability', 624.5), warnAt=a('vulnerability', 624.5))],
   states=[dict(node='hum', at=a('vulnerable', 607.5), badge='most vulnerable', tone='warn'), dict(node='ag', at=a('vulnerability', 624.5), badge='new vulnerability', tone='warn')])
rows4 = [dict(r) for r in rows3]
for i, r in enumerate(rows4): r['at'] = 627.4
sc('trace', 627.32, 631.08, kicker='Move 2', title='The trail stays ^^intact^^.', rows=rows4, **TR, groupAt=627.4, lockAt=627.5, tamper=dict(row=2, at=628.0, label='edit: refund sent → never sent?', rejected='✗ blocked · locked'))
# ---------------- ACT 3 ----------------
sc('card', 631.08, 634.84, act=3, kicker='Move 3 of 3 · the gem', title='Add a scanner.')
sc('diagram', 634.84, 648.52, kicker='Move 3', title='Thousands of traces. ==Nobody== reads them.', pull=pull(500, 520, 1.3, 3.5),
   nodes=[dict(id='tr', x=150, y=400, w=480, h=200, icon='locked trail', title='All your traces', sub='in S3 · or your live environment', at=a('thousand', 637.5)),
          dict(id='hu', x=1200, y=400, w=480, h=200, icon='human', title='A human reviewer', sub='…reading all of it?', at=a('human', 645.5), dashed=True)],
   edges=[dict(a='tr', b='hu', at=a('human', 645.5), warnAt=a('logs', 647.5), flow=False)],
   counters=[dict(at=a('thousand', 637.5), dur=4, frm=0, to=48210, x=150, y=650, label='traces today')],
   states=[dict(node='hu', at=a('logs', 647.5), badge='not happening', tone='warn')])
for c in S[-1]['counters']: c['from'] = c.pop('frm')
sc('code', 648.52, 697.12, kicker='Option A · rules', title='A deterministic checker? ^^Cheap^^.', titles=[[648.52, 'Option A · rules', 'A deterministic checker? ^^Cheap^^.'], [a('really', 680), 'Option A · rules', 'But rules can’t judge a ==creative== agent.']],
   pull=pull(600, 420, 1.3, 3.5),
   panes=[dict(x=110, y=240, w=1150, h=700, file='scanner_rules.py', tag='deterministic', fontSize=27, lines=[
          dict(text='EXPECTED = ["A", "B", "C", "D"]', at=a('ABC', 655.5)), dict(text='', at=656.5), dict(text='def scan(trace):', at=a('code', 658.5)),
          dict(text='    steps = [s.name for s in trace.spans]', at=a('reads', 659.5)), dict(text='    return steps == EXPECTED', at=a('right', 661.8))],
          outputs=[dict(text='trace 4bf9 → A B C D  ✓ ok', at=663), dict(text='trace 7c21 → A B D  ✗ flagged', at=664.5, tone='warn'), dict(text='trace 9e05 → A B C′ D  ✓ ok   (creative path missed)', at=a('creative', 688.5), tone='warn')])],
   side=[dict(at=a('cost', 664.5), y=300, text='Good intuition: it ++saves cost++.', tone='ok'), dict(at=a('tokenomics', 670), y=460, text='Tokenomics: a future episode.'),
         dict(at=a('inferior', 690.5), y=620, text='A creative agent, watched by ==inferior== software.', tone='warn')], sideX=1310)
sc('diagram', 697.12, 771.8, kicker='Option B · the hybrid', title='Or throw it to a decision model?',
   titles=[[697.12, 'Option B', 'Or throw it to a ^^decision model^^?'], [a('hybrid', 710.5), 'The gem', 'A ^^hybrid^^ scanner.'], [a('lifting', 740), 'The gem', 'The cheap model does the ++heavy lifting++.'], [a('drifting', 756.5), 'The gem', 'Not sure? ==Escalate==.']],
   pull=pull(400, 520, 1.3, 4),
   nodes=[dict(id='tr', x=110, y=440, w=360, h=160, icon='locked trail', title='Every span', sub='from the base agent', at=697.4),
          dict(id='dm', x=640, y=440, w=420, h=160, icon='decision model', title='Cheap classifier', sub='normal or drift? + confidence', at=a('decision', 698.5)),
          dict(id='ok', x=1180, y=250, w=440, h=140, icon='~80% of spans', title='Normal ✓', sub='matches past patterns', at=a('80%', 741.3)),
          dict(id='op', x=1180, y=500, w=440, h=160, icon='scanner model', title='Opus 5.5', sub='reviews the unsure ones', at=a('superior', 730), dark=True),
          dict(id='base', x=110, y=730, w=360, h=120, icon='base agent', title='Opus 4.8', sub='does the refunds', at=a('4.8', 732.5))],
   edges=[dict(a='tr', b='dm', at=a('model', 716.5)), dict(a='dm', b='ok', at=a('80%', 741.3)), dict(a='dm', b='op', at=a('superior', 730), warnAt=a('drifting', 756.5)), dict(a='base', b='tr', at=a('4.8', 732.8))],
   states=[dict(node='dm', at=a('confidence', 720.5), badge='confidence 98%', tone='ok'), dict(node='dm', at=a('95%', 723), badge='confidence 91% < 95%', tone='warn'),
           dict(node='op', at=a('5.5', 771.2), badge='is this drift?', tone='accent')],
   packets=[dict(a='tr', b='dm', s=a('span', 744.2), e=a('span', 744.2) + 1.2, label='span'), dict(a='dm', b='ok', s=a('normal', 751.5), e=a('normal', 751.5) + 1.3, label='✓ normal', tone='ok'),
            dict(a='tr', b='dm', s=a('drifting', 756.5), e=a('drifting', 756.5) + 1.2, label='span', tone='warn'), dict(a='dm', b='op', s=a('pass', 769.4), e=a('pass', 769.4) + 1.6, label='unsure → escalate', tone='warn'),
            dict(a='dm', b='op', s=a('send', 729.6), e=a('send', 729.6) + 1.4, label='trace 9e05', tone='warn')],
   notes=[dict(at=a('warming', 712), text='I’m warming up to this one.', y=960, x=560)])
side(771.8, 798.36, [{'at': a('attendant', 774.6), 'text': 'Your store attendant: “something’s off…”', 'size': 38}, {'at': a('supervisor', 783.4), 'chip': '📞  calls the supervisor', 'tone': 'ink'},
                     {'at': a('milk', 787.6), 'text': '🥛 milk', 'size': 40}, {'at': a('lemons', 789.3), 'text': '🍋 lemons · 🍋 more lemons', 'size': 40}, {'at': a('more', 790.9), 'text': '🥛 more milk', 'size': 40},
                     {'at': a('buying', 792.5), 'text': 'Who buys lemons ==and== milk?', 'big': True, 'size': 56}, {'at': a('something', 795.6), 'chip': '“this guy is up to something”', 'tone': 'warn'}], kicker='The scanner, in a store', top=150)
sc('diagram', 798.36, 826.28, kicker='The gem', title='The scanner ^^flags you^^.', titles=[[798.36, 'The gem', 'The scanner ^^flags you^^.'], [a('mechanisms', 812.9), 'And the plumbing?', 'You ++already have it++.']],
   pull=pull(400, 500, 1.3, 3.5),
   nodes=[dict(id='op', x=110, y=420, w=420, h=170, icon='scanner model', title='Opus 5.5', sub='“weird vs. last month”', at=798.6, dark=True),
          dict(id='ot', x=720, y=420, w=400, h=170, icon='traces', title='OpenTelemetry', at=a('telemetry', 814.8)),
          dict(id='gr', x=1300, y=250, w=420, h=150, icon='dashboards', title='Grafana', at=a('Grafana', 816)), dict(id='ki', x=1300, y=500, w=420, h=150, icon='search', title='Kibana', at=a('Kibana', 817.2))],
   edges=[dict(a='op', b='ot', at=a('flags', 810)), dict(a='ot', b='gr', at=a('Grafana', 816.2)), dict(a='ot', b='ki', at=a('Kibana', 817.4))],
   states=[dict(node='op', at=a('noticing', 803), badge='pattern changed', tone='warn')],
   packets=[dict(a='op', b='ot', s=a('flags', 810), e=a('flags', 810) + 1.3, label='⚠ drift', tone='warn')],
   notes=[dict(at=a('throw', 821.5), text='Don’t throw away 10 years of tools: ^^embrace them, with a difference^^.', y=880)])
mom(a('flags', 810) + 0.6, 'flagged early', ok=True, sfx='chime', y=200)
sc('alert', 826.28, 849.56, kicker='The gem · what you get', title='A notification, not a customer complaint.', tag='⚠ DRIFT', meta='refund-agent · to: LLMOps engineer', head='Something weird is going on with your agent.', cardAt=a('notification', 837.8),
   pull=pull(960, 560, 1.2, 3),
   lines=[dict(at=a('2', 842.3), text='Started **today, 2:00 PM**'), dict(at=a('three', 844.2), text='Happened **3–4 times**')], actions=['Open the trace', 'Find the agent'], actionsAt=a('find', 848.3),
   notes=[dict(at=a('DevOps', 827.5), text='DevOps → MLOps → ^^LLMOps^^ engineer', y=880, x=110)])
mom(a('notification', 837.8) + 0.5, 'caught before customers', ok=True, y=200)
side(849.56, 857.32, [{'at': a('identify', 852.5), 'text': 'How to **identify** your agents', 'size': 46}, {'at': a('playlist', 855), 'chip': '▶  governance playlist', 'tone': 'ink'}], kicker='Coming up')
pop(857.4, 859.7, 'you’re cooking 🔥', x=1450, y=300, size=56)
pop(859.8, 864.0, 'boss: “how did you design this?” 🤯', x=700, y=840, rot=-2)
# ---------------- CLOSE ----------------
sc('steps', 864.04, 887.48, kicker='Recap', title='Drift ^^will^^ happen. Your job: catch it.', pull=pull(600, 500, 1.2, 3),
   rows=[dict(at=a('minimize', 870.8), text='**Open an intent** before the agent acts'), dict(at=a('measures', 873.2), text='**Lock the trail** so nobody can edit it'),
         dict(at=a('catch', 875.3), text='**Add a scanner** that flags the pattern change')],
   notes=[dict(at=a('interviewing', 880.5), text='FDE · AI engineer interviews: this puts you ^^ahead of the pack^^.', y=900)])
side(887.48, 905.64, [{'at': a('successful', 889.4), 'text': 'What the successful candidates do:', 'size': 38}, {'at': a('hardcore', 895.3), 'text': 'Not just hardcore engineering.', 'size': 44},
                      {'at': a('product', 898.5), 'text': 'The stuff ^^after launch^^.', 'big': True, 'size': 68}, {'at': a('governance', 900.8), 'chip': '✓ governance', 'tone': 'ok'}, {'at': a('guardrails', 902.8), 'chip': '✓ guardrails', 'tone': 'ok'}], kicker='From real interviews', top=230)
pop(905.7, 909.0, '🔔 follow · subscribe', x=1450, y=300, dark=True)
pop(909.1, 911.72, '💎 dropping gems', x=560, y=820)
sc('cta', 911.72, 941.6, big='How are you stopping ^^drift^^?', kicker='Over to you',
   lines=[dict(at=a('receiving', 925.5), text='Been on the ==receiving end== of an agent?'), dict(at=a('Drop', 932.6), text='Drop the comment · the lesson · the correction.'), dict(at=a('learn', 938.6), text='I’d love to learn and build on it.')])
pop(941.6, TOTAL, 'ciao 👋', x=1450, y=300, size=60)


X={'boing':[], 'alarm':[], 'bwomp':[], 'rimshot':[], 'sparkle':[], 'chime':[]}

X['boing'] += [a('emails', 15), 40.0, 129.3, 196.4, a('buying', 792.5)]
X['alarm'] += [245.5]
X['bwomp'] += [537.9]
X['rimshot'] += [857.4]
X['sparkle'] += [909.1]
X['chime'] += [a('drift', 48.5), a('open', 104), a('lock', 105.4), a('scanner', 107.7), a('probabilistic', 178), 248.9, a('going', 395.5), a('big', 441.5),
               a('find', 518.6), a('S3', 577), a('vulnerability', 624.5), a('hybrid', 710.5), a('send', 729.6), a('lifting', 740), a('minimize', 870.8),
               a('measures', 873.2), a('catch', 875.3), a('product', 898.5)]

chimes=X.pop('chime')
finalize(acts=['Open an intent', 'Lock the trail', 'Add a scanner'],
 sections=[dict(**{'from': 0, 'to': 101.5, 'label': 'AGENT DRIFT'}), dict(**{'from': 101.5, 'to': 133.2, 'label': 'THE PLAN'}), dict(**{'from': 133.2, 'to': 362, 'label': 'WHY AGENTS DRIFT'}),
                   dict(**{'from': 362, 'to': 541, 'label': '01 · OPEN AN INTENT'}), dict(**{'from': 541, 'to': 631, 'label': '02 · LOCK THE TRAIL'}), dict(**{'from': 631, 'to': 864, 'label': '03 · THE SCANNER'}), dict(**{'from': 864, 'to': TOTAL, 'label': 'RECAP'})],
 cover=dict(until=0.45, kicker='AI agents · governance', lines=['An AI just', '^^escaped^^ its', 'sandbox.'], question='Is your agent next?', img='fence', caption='Claude Mythos Preview · Anthropic test, Apr 2026 · image: Futurism'),
 jokes=X, chimes=chimes)
