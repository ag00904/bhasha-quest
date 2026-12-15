"""Download native-speaker recordings from Wikimedia Commons (Lingua Libre) for every app item that has one,
trim silence, normalise loudness, encode small MP3s, run sanity checks, and write:
  audio/<lang>/<id>.mp3, audio/manifest.json, audio/CREDITS.md
Licence: Lingua Libre recordings are CC BY-SA 4.0 (some CC BY). Credits are kept per file."""
import json, re, os, time, hashlib, subprocess, urllib.request, urllib.parse, collections, html
UA={'User-Agent':'BhashaQuest-audio-build/1.0 (https://github.com/ag00904/bhasha-quest)'}
def get(url,binary=False):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=90) as r:
                d=r.read(); return d if binary else d.decode('utf-8')
        except Exception as e: err=e; time.sleep(2*(i+1))
    raise err
cov=json.load(open('audio/coverage.json',encoding='utf-8'))
API='https://commons.wikimedia.org/w/api.php?'
def info(title):
    q=urllib.parse.urlencode({'action':'query','titles':title,'prop':'imageinfo','iiprop':'url|extmetadata','format':'json'})
    p=next(iter(json.loads(get(API+q))['query']['pages'].values()))
    ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
    strip=lambda s: re.sub('<[^>]+>','',html.unescape(s or '')).strip()
    return ii['url'], strip(m.get('LicenseShortName',{}).get('value')), strip(m.get('Artist',{}).get('value')), ii.get('descriptionurl')
def probe(path):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    dur=re.search(r'Duration: (\d+):(\d+):([\d.]+)',out); mean=re.search(r'mean_volume: (-?[\d.]+)',out); mx=re.search(r'max_volume: (-?[\d.]+)',out)
    d=int(dur.group(1))*3600+int(dur.group(2))*60+float(dur.group(3)) if dur else 0
    return d, float(mean.group(1)) if mean else -99, float(mx.group(1)) if mx else -99
manifest={}; credits=[]; problems=[]
for code,rows in cov.items():
    os.makedirs(f'audio/{code}',exist_ok=True); manifest[code]={}
    spk=collections.Counter(f.split('-')[2] for r in rows for f in r['commons'] if f.count('-')>=3)
    rank={s:i for i,(s,_) in enumerate(spk.most_common())}
    for r in rows:
        cands=sorted(r['commons'],key=lambda f: rank.get(f.split('-')[2] if f.count('-')>=3 else '',99))
        done=False
        for title in cands:
            try:
                url,lic,artist,page=info(title); raw=get(url,True)
            except Exception as e:
                problems.append((code,r['k'],title,'download failed')); continue
            open('/tmp/in.wav','wb').write(raw)
            fid=hashlib.sha1((code+'|'+r['k']).encode()).hexdigest()[:12]; out=f'audio/{code}/{fid}.mp3'
            # trim leading/trailing silence, keep 80 ms padding, normalise speech loudness, mono 24 kHz MP3
            af=('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,'
                'areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,'
                'loudnorm=I=-18:TP=-2:LRA=11,aresample=24000')
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/in.wav','-af',af,'-ac','1','-b:a','48k',out],check=True)
            d,mean,mx=probe(out)
            ok = 0.15<=d<=(6 if ' ' in r['k'] else 3.5) and mean>-40
            if not ok:
                problems.append((code,r['k'],title,f'rejected: duration {d:.2f}s, mean {mean} dB')); os.remove(out); continue
            manifest[code][r['k']]=out
            credits.append(f"| {code} | {r['k']} | [{title}]({page}) | {artist or title.split('-')[2]} | {lic} | {d:.2f}s |")
            done=True; break
        time.sleep(0.1)
json.dump(manifest,open('audio/manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
hdr=['# Audio credits','','Native-speaker recordings from **Lingua Libre / Wikimedia Commons**. Each recording keeps its original licence (mostly CC BY-SA 4.0).',
     'Files were trimmed of silence and loudness-normalised (MP3, mono). Changes are released under the same licence.','',
     '| lang | item | source file | speaker | licence | length |','|---|---|---|---|---|---|']
open('audio/CREDITS.md','w',encoding='utf-8').write('\n'.join(hdr+credits+['','## Rejected or failed candidates','']+[f'- {a} {b} {c}: {d}' for a,b,c,d in problems])+'\n')
for code in manifest: print(code,len(manifest[code]),'items with audio')
print(len(problems),'problems')
