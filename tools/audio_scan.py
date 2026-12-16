"""Coverage scan: which app items already have free, native-speaker audio online?
Sources checked:
  1. Wikimedia Commons / Lingua Libre single-word recordings (CC BY-SA 4.0)
       Kannada files: "LL-Q33673 (kan)-<speaker>-<word>.wav", Telugu: "LL-Q8097 (tel)-<speaker>-<word>.wav"
  2. Google crowdsourced sentence corpora on OpenSLR (CC BY-SA 4.0): SLR79 Kannada, SLR66 Telugu
       (word appears inside a recorded sentence -> could be cut out with forced alignment)
Writes audio/coverage.json and audio/COVERAGE.md
"""
import re, json, time, urllib.request, urllib.parse, io, os, collections
UA={'User-Agent':'BhashaQuest-audio-scan/1.0 (https://github.com/ag00904/bhasha-quest)'}
def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return r.read()
        except Exception as e:
            time.sleep(2*(i+1)); err=e
    raise err
src=open('index.html',encoding='utf-8').read()
def block(name):
    i=src.index('const %s=['%name); j=src.index('\n];',i); return src[i:j]
items={}
for code,name in (('kn','KN'),('te','TE'),('mr','MR')):
    b=block(name); units=re.split(r"\n\{kind:'",b)[1:]
    out=[]
    for u in units:
        kind=u.split("'")[0]; title=re.search(r"en:'([^']*)'",u).group(1)
        for row in re.findall(r'^([^|`\n]+)\|([^|\n]*)\|',u,re.M):
            out.append({'k':row[0].strip(),'t':row[1],'kind':kind,'unit':title})
    items[code]=out
Q={'kn':'Q33673','te':'Q8097','mr':'Q1571'}
API='https://commons.wikimedia.org/w/api.php?'
def commons(code,word):
    w=re.sub(r'[?!.,।]','',word).strip()
    q=urllib.parse.urlencode({'action':'query','list':'search','srnamespace':6,'srlimit':50,'format':'json',
        'srsearch':'intitle:"LL-%s" intitle:"%s"'%(Q[code],w)})
    try: res=json.loads(get(API+q))['query']['search']
    except Exception: return []
    return [r['title'] for r in res if r['title'].endswith('-%s.wav'%w)]
slr={'kn':79,'te':66,'mr':64}
def corpus(code):
    lines=[]
    for g in ('female','male'):
        try: t=get('https://www.openslr.org/resources/%d/line_index_%s.tsv'%(slr[code],g)).decode('utf-8')
        except Exception: t=''
        lines+= [l.split('\t',1)[1] for l in t.splitlines() if '\t' in l]
    return lines
report={}
for code,its in items.items():
    lines=corpus(code); toks=collections.Counter(tok for l in lines for tok in re.findall(r'[ऀ-෿]+',l))
    rows=[]
    for it in its:
        w=re.sub(r'[?!.,।]','',it['k']).strip()
        files=commons(code,w); time.sleep(0.15)
        words=w.split(); inCorpus=all(toks[x]>0 for x in words)
        exact=sum(1 for l in lines if re.sub(r'[?!.,।]','',l).strip()==w)
        rows.append({**it,'commons':files,'corpus_hits':min(toks[w],999) if len(words)==1 else (999 if inCorpus else 0),'sentence_exact':exact})
    report[code]=rows
os.makedirs('audio',exist_ok=True)
json.dump(report,open('audio/coverage.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
md=['# Audio coverage scan\n']
for code,rows in report.items():
    n=len(rows); c=sum(1 for r in rows if r['commons']); s=sum(1 for r in rows if not r['commons'] and r['corpus_hits']); none=n-c-s
    md.append(f"## {code}: {n} items — Commons word recording: {c} · only inside corpus sentences: {s} · not found: {none}\n")
    for kind in ('let','word','sen'):
        sub=[r for r in rows if r['kind']==kind]
        if not sub: continue
        md.append(f"### {kind} ({len(sub)})\n| item | romanized | Commons files | corpus hits |\n|---|---|---|---|")
        for r in sub: md.append(f"| {r['k']} | {r['t']} | {len(r['commons'])} | {r['corpus_hits']} |")
        md.append('')
open('audio/COVERAGE.md','w',encoding='utf-8').write('\n'.join(md))
print('\n'.join(md[:3]))
