"""Search the saved private directory locally."""
from build import data,flags,route
import argparse,json,re
def terms(s):return re.findall(r'[\w]+',s.casefold())
families=[
    'foot feet skate sliding locomotion walk gait ik stride skeleton skeletal pose rig', 'noise grain procedural texture material pbr surface',
    'speech dialogue voice tts narration phoneme audio', 'game gameplay ecs entity engine interactive',
    'film video shot cinematic animation cinema cut camera', 'mesh geometry triangles topology model solid',
    'agent skill capability skills workflow', 'schema validation validator constraints graph provenance',
    'physics simulation fluid particles rigid collision'
]
def search(text,rows):
    tokens=terms(text)
    out=[]
    for i,v in enumerate(rows):
        r=v['repo']
        match=' '.join([r['nameWithOwner'],r['language'] or '',v['section'],v['role'],v['use'],v['trial']]).casefold()
        keys=terms(match)
        scores=[]
        for t in tokens:
            synonyms={key for f in families if t in f.split() for key in f.split()}
            if t in keys:scores.append(6)
            elif any(x.startswith(t) for x in keys):scores.append(4)
            elif synonyms.intersection(keys):scores.append(1)
            else:break
        if len(scores)!=len(tokens):continue
        score=sum(scores)+(8 if text and text.casefold() in match else 0)
        out.append((-score,i,v))
    return [q[2] for q in sorted(out)]
def main():
    a=argparse.ArgumentParser()
    a.add_argument('query',nargs='?',default='')
    a.add_argument('--section');a.add_argument('--spdx');a.add_argument('--json',action='store_true')
    a.add_argument('--limit',type=int,default=12)
    args=a.parse_args()
    if args.limit<0:a.error('Use a nonnegative limit. Zero shows all matches.')
    rows=[v for v in data() if (not args.section or v['section'].casefold()==args.section.casefold())
       and (not args.spdx or v['repo']['spdx']==args.spdx)]
    matches=search(args.query,rows)
    shown=matches[:args.limit or None]
    if args.json:print(json.dumps(shown,ensure_ascii=False));return
    print(len(matches),'matches, showing',len(shown))
    for v in shown:
        r=v['repo'];print(v['section'],'·',v['role'],'·',route(r),'·',flags(r))
        print(' ',v['trial'])
if __name__=='__main__':main()
