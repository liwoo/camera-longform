import json
d=json.load(open('transcript_words.json'))['transcription']
W=[]
for t in d:
    tx=t['text']
    if not tx.strip(): continue
    a=t['offsets']['from']/1000;b=t['offsets']['to']/1000
    if tx.startswith(' ') or not W: W.append([a,b,tx.strip()])
    else: W[-1][1]=b; W[-1][2]+=tx
json.dump(W,open('words.json','w'))
print(len(W))
