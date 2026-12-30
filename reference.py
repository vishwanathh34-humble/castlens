"""Independent per-sector round-set recount of the intermediate TSV."""
from collections import defaultdict
from itertools import product
import sys
groups=defaultdict(dict)
for line in open(sys.argv[1],encoding='utf8'):
    sid,date,m,patch,team,side,agent,skill,r,events,missing,n=line.rstrip().split('\t')
    key=(team,m,side,agent,skill,sid,patch)
    assert int(r) not in groups[key]
    groups[key][int(r)]=([e for e in events.split(',') if e!='-'],int(missing))
for group,data in groups.items():
    for phase in ['P','L','*']:
        hits=defaultdict(set)
        totals=defaultdict(int)
        cast_count=0
        present=set()
        for r,(events,_) in data.items():
            for event in events:
                if phase in ('*',event[0]):
                    hits[event[1:]].add(r)
                    present.add(r)
                    cast_count+=1
                    totals[event[1:]]+=1
        counts=[]; pair=[]
        for y,x in product('123','ABC'):
            yes=hits[x+y]
            clean={r for r in data if data[r][1]==0}
            no=(present-yes)&clean
            origin=0
            if no:
                loc=next(e[1:] for e in data[min(no)][0] if phase in ('*',e[0]))
                origin=3*(int(loc[1])-1)+'ABC'.index(loc[0])+1
            counts.append(str(len(yes)))
            pair.append(f'{min(yes&clean,default=0)}/{min(no,default=0)}/{origin}')
        print(*group,phase,len(data),cast_count,len(present),sum(b for a,b in data.values()),','.join(counts),','.join(pair),','.join(str(totals[x+y]) for y,x in product('123','ABC')),sep='\t')
