"""Build and test the dated catalogue. No network, external package or model required."""
from pathlib import Path
import argparse, csv, io, json, re, collections, datetime, hashlib
BASE=Path(__file__).resolve().parents[1]
SOURCE=BASE/'data'/'registry.jsonl'
NAME=re.compile(r'[a-z0-9][a-z0-9-]{0,38}/[\w.-]{1,100}',re.I|re.ASCII)
PIN=re.compile(r'[0-9a-f]{40}')
def require(ok,message):
    if not ok:raise ValueError(message)
def slugs(x):
    return re.sub('[^a-z0-9]+','-',x.casefold()).strip('-')
def data():
    rows=[json.loads(x) for x in SOURCE.read_text().splitlines()]
    seen=set();names=set()
    for v in rows:
        r=v['repo'];name=r['nameWithOwner'];key=r['databaseId']
        require(NAME.fullmatch(name) and PIN.fullmatch(r['head']),name)
        require(key not in seen and name.casefold() not in names,'duplicate '+name)
        seen.add(key);names.add(name.casefold())
        require(isinstance(key,int) and key>0,'numeric id')
        require(datetime.datetime.fromisoformat(r['checked']).tzinfo,'missing time zone')
        require(isinstance(r['isArchived'],bool) and isinstance(r['isFork'],bool),name)
        require(all(v[k].strip() and not any(x in v[k] for x in ['|','\t','\n','<','>']) for k in ['section','use','role','trial']),name)
        if 'readme' in v:
            require(v['readme'].lower().startswith('https://github.com/'+name.lower()+'/blob/'),name)
            require(PIN.fullmatch(v['readmeObject']) and v['leads']>0,name)
    return rows
def route(r):
    return 'https://github.com/'+r['nameWithOwner']
def flags(r):
    return ' · '.join(y for y in (('ARCHIVED' if r['isArchived'] else ''),'fork' if r['isFork'] else '',
        r['spdx'] if r['spdx'] and r['spdx']!='NOASSERTION' else 'review terms') if y)
def safe(cell):
    cell=str(cell or '')
    return "'"+cell if cell.lstrip().startswith(('=','+','@','-')) else cell
def assets(rows):
    pages={};out=io.StringIO()
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow('section role project url idea trial licenceTag language archived fork parent id checked pushedAt head permalink'.split())
    groups=collections.defaultdict(list)
    for v in rows:
        r=v['repo'];url=route(r)
        groups[v['section']].append(v)
        writer.writerow(map(safe,[v['section'],v['role'],r['nameWithOwner'],url,v['use'],v['trial'],r['spdx'],r['language'],
              int(r['isArchived']),int(r['isFork']),r['parent'],r['databaseId'],r['checked'],r['pushedAt'],r['head'],url+'/tree/'+r['head']]))
    pages['data/projects.csv']=out.getvalue()
    contents=['# Browse by job','','Use [the reading guide](../README.md) to interpret the evidence.','','| Section | Projects |','|---|---:|']
    for title,items in groups.items():
        stem=slugs(title)
        contents.append(f'| [{title}]({stem}.md) | {len(items)} |')
        links=['[All sections](index.md)','[Workflows](../workflows.md)','[CSV](../data/projects.csv)']
        text=[f'# {title}','',' · '.join(links),'',
           'Each link opens the project. **Pin** opens the default branch at the checked revision. The exercises are proposals. Archived projects can still serve as references. Review terms for code, media and model files separately.','']
        for v in items:
            r=v['repo'];name=r['nameWithOwner'];url=route(r);head=r['head']
            text+=['## '+v['role']+' · '+name.split('/')[1],'',
                   f'[{name}]({url}) · [Pin {head[:8]}]({url}/tree/{head}) · {flags(r)}','']
            if r['isFork'] and r.get('parent'):
                parent=r['parent'];text+=[f'Fork of [{parent}](https://github.com/{parent}). Compare histories before choosing a dependency.','']
            if 'readme' in v:
                text+=[f"[Directory]({v['readme']}) · {v['leads']} GitHub references in the sampled README. The list can change.",'']
            text+=[v['use']+' '+v['trial'],'']
        key='browse/'+stem+'.md'
        require(key not in pages,'section collision')
        pages[key]='\n'.join(text).rstrip()+'\n'
    pages['browse/index.md']='\n'.join(contents)+'\n'
    return pages
def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('--check',action='store_true')
    a=cli.parse_args()
    rows=data();outputs=assets(rows)
    for rel,body in outputs.items():
        p=BASE/rel
        if a.check:require(p.read_bytes()==body.encode('utf-8'),'stale '+rel)
        else:
            p.parent.mkdir(exist_ok=True);p.write_bytes(body.encode('utf-8'))
    require(set((BASE/'browse').glob('*.md'))=={BASE/file for file in outputs if file.endswith('.md')},'Extra section page')
    ids=collections.Counter(v['repo']['spdx'] for v in rows)
    print(len(rows),'projects',len(outputs)-2,'sections',len([v for v in rows if v['repo']['isArchived']]),'archived',ids[None]+ids['NOASSERTION'],'without a classified licence')
    print('Source SHA-256',hashlib.sha256(SOURCE.read_bytes()).hexdigest())
if __name__=='__main__':main()
