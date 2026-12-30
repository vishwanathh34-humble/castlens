"""Independent, retrospective query validation. No game or player records written."""
from collections import defaultdict,Counter
from cohorts import cohort
import csv,sys,statistics,json
from pathlib import Path
cells='A1 B1 C1 A2 B2 C2 A3 B3 C3'.split()
def pick(hist):
    return max(cells,key=lambda c:sum(x['h'][c] for x in hist))
def eval_cohort(rows):
    pending=sorted(rows,key=lambda r:r['stamp'])
    totals=Counter();efforts=[]
    for x in pending:
        hist=[r for r in pending if r['stamp']<x['stamp'] and (r['m'],r['ability'])==(x['m'],x['ability'])]
        own=[r for r in hist if r['team']==x['team']]
        if not own:
            totals['cold']+=1
            continue
        peers=[r for r in hist if r['team']!=x['team']]
        leader=pick(own)
        for name,cell in [('history',leader),('latest',pick(own[-1:])),('center','B2'),('peers',pick(peers) if peers else 'B2')]:
            totals[name]+=x['h'][cell]
        totals['peerFallback']+=int(not peers)
        totals['ties']+=int(sum(sum(r['h'][c] for r in own)==sum(r['h'][leader] for r in own) for c in cells)>1)
        totals['samples']+=1
        rd=x['rounds'];totals['rounds']+=len(rd)
        pos,neg,where=x['pairs'][leader]
        ordered=sorted(rd)
        labels={i:(0 if lost or not origins else 1 if leader in origins else -1) for i,(origins,lost) in rd.items()}
        eligible={1,-1}.issubset(labels.values())
        assert eligible==bool(pos and neg),'wrong abstention'
        if not eligible:
            totals['abstained']+=1
            continue
        assert labels[pos]==1 and labels[neg]==-1 and cells[where-1] in rd[neg][0] and where>0
        totals['pairs']+=1
        totals['firstTwo']+=int(labels[ordered[0]]*labels[ordered[1]]==-1)
        totals['ends']+=int(labels[ordered[0]]*labels[ordered[-1]]==-1)
        effort=max(next(j for j,r in enumerate(ordered,1) if labels[r]==v) for v in [1,-1])
        efforts.append(effort)
        totals['sequential']+=effort
        totals['direct']+=2
        totals['equal']+=int(effort==2)
    return dict(totals,median=statistics.median(efforts) if efforts else 0)
def main(index,tsv,summary):
    ids={x['series_id']:(cohort(x),x['scheduled_start']) for x in csv.DictReader(open(index,encoding='utf-8-sig')) if cohort(x)}
    assert Counter(g for g,_ in ids.values())=={'NA':59,'VCT':19,'DEV':9}
    casts=defaultdict(dict);allrows=Counter();events=Counter();lostcounts=Counter()
    for line in open(tsv):
        sid,date,m,patch,team,side,agent,skill,r,ev,lost,n=line.rstrip().split('\t')
        g=ids[sid][0];allrows[g]+=1;events[g]+=int(n);lostcounts[g]+=int(lost)
        if side=='defender':
            k=sid,m,team,skill
            assert int(r) not in casts[k]
            casts[k][int(r)]=({e[1:] for e in ev.split(',') if e.startswith('P')},int(lost))
    groups=defaultdict(list);seen=set()
    for line in open(summary):
        team,m,side,ag,skill,sid,patch,ph,n,ev,loc,miss,counts,clips,raw=line.rstrip().split('\t')
        seen.add(sid)
        if side!='defender' or ph!='P':continue
        g,stamp=ids[sid]
        rd=casts.pop((sid,m,team,skill))
        assert len(rd)==int(n)
        hs=dict(zip(cells,map(int,counts.split(','))))
        pairs={c:tuple(map(int,x.split('/'))) for c,x in zip(cells,clips.split(','))}
        for c in cells:
            assert hs[c]==sum(c in origins for origins,_ in rd.values())
            a,b,o=pairs[c]
            if a:assert not rd[a][1] and c in rd[a][0]
            if b:assert not rd[b][1] and c not in rd[b][0] and o and cells[o-1] in rd[b][0]
        groups[g].append(dict(team=team,ability=skill,m=m,stamp=stamp,h=hs,pairs=pairs,rounds=rd))
    assert not casts and seen==set(ids)-{'2934571'},('Series missing',set(ids)-seen)
    scores={g:dict(eval_cohort(groups[g]),observations=allrows[g],located=events[g],lost=lostcounts[g]) for g in ['NA','VCT']}
    scores['combined']={k:sum(x.get(k,0) for x in scores.values()) for k in sorted(set().union(*scores.values())) if k!='median'}
    print(json.dumps(scores,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
