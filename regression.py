"""Same-game comparison on the same corrected input, independent of the historical replay."""
import sys
from collections import Counter
totals=Counter()
for u,v in zip(open(sys.argv[1]),open(sys.argv[2]),strict=True):
    x,y=[z.strip().split('\t') for z in (u,v)]
    assert x[:13]==y[:13]
    if x[2]!='defender' or x[7]!='P':continue
    counts=list(map(int,x[12].split(',')))
    i=counts.index(max(counts))
    a,b=map(int,x[13].split(',')[i].split('/'))
    c,d,j=map(int,y[13].split(',')[i].split('/'))
    totals['groups']+=1
    if a and b:
        totals['old_pairs']+=1
        if not (c and d):totals['retired']+=1
    if c and d:totals['new_pairs']+=1
print(totals)
assert totals==dict(groups=343,old_pairs=325,new_pairs=291,retired=34)
