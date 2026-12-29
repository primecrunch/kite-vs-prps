"""Summarise the results: python3 table.py results"""
import json,sys,glob,os,collections
base=sys.argv[1]
for d in sorted(glob.glob(base+'/*.jsonl')):
    R={}
    for l in open(d):
        r=json.loads(l); R[r['id']]=r
    m=R.get('machine',{}); print('\n##',os.path.basename(d)[:-6],m.get('gpu'),'|',(m.get('cpu') or '').split(':')[-1].strip(),'|',m.get('proof_files'))
    fails=[i for i,r in R.items() if r.get('error') or r.get('ok') is False]
    print('failures:',fails)
    print('whole tests:',sum(r.get('tests',0) for r in R.values() if r['id'].startswith('whole') and r.get('ok')))
    g=collections.defaultdict(list)
    for r in R.values():
        if r.get('phase')=='final' and 'rate' in r: g[('sq/s',r['n'],'')] .append((r['prog'],r['count'],r['rate'],r.get('watts')))
        if r.get('phase')=='whole':
            tag='at8' if '/at8/' in r['id'] else 'noproof' if '/noproof/' in r['id'] else 'best'
            g[('tests/h',r['n'],tag)].append((r['prog'],r['count'],3600/r['seconds_a_test'],r.get('watts')))
    for k in sorted(g):
        o=[]; mean={}
        for p in('kite','prps'):
            v=[x for x in g[k] if x[0]==p]
            if v:
                mean[p]=sum(x[2] for x in v)/len(v)
                w=[x[3] for x in v if x[3]]
                o.append(f"{p}({v[0][1]}) {mean[p]:.5g} [{' '.join(f'{x[2]:.5g}' for x in v)}] {sum(w)/len(w) if w else 0:.0f}W")
        lead=''
        if len(mean)==2:
            a,b=mean['kite'],mean['prps']; lead=f"kite +{(a/b-1)*100:.1f}%" if a>=b else f"PRPS +{(b/a-1)*100:.1f}%"
        print(k,'|',' | '.join(o),'|',lead)
