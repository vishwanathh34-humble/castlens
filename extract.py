"""Export private round-level inputs to the Kotlin summarizer, using authorized local GRID files only."""
import sys, json, csv, io
from datetime import datetime
from pathlib import Path
import zstandard as z
try:
    from orjson import loads
except ImportError:
    from json import loads
ABILITIES={'vyse':'shear','cypher':'trapwire','chamber':'trademark','deadlock':'sonic-sensor','killjoy':'alarmbot'}
def records(file, events=False):
    with z.open(file,'rb') as handle:
        for line in io.BufferedReader(handle):
            if not events or any(token in line for token in [b'game-started-round',b'player-used-ability',b'round-ended-freezetime',b'series-ended-game']):
                yield loads(line)
def sector(position,bounds):
    def axis(a):
        low, high = bounds['min'][a], bounds['max'][a]
        v=(position[a]-low)/(high-low)
        if not 0<=v<=1: raise ValueError('outside')
        return min(2,int(v*3))
    return 'ABC'[axis('x')]+str(3-axis('y'))
def extract(folder,sid):
    supplement={r['grid_event_id']:r for r in records(folder/(sid+'.jsonl.zst')) if r['in_grid'] and r['quality']=='ok'}
    active={}; rows=[];seen=set();finished=set();rounds={};rolled=0;expected={}
    for data in records(folder/f'events_{sid}_grid.jsonl.zst',True):
        stamp=data['occurredAt']
        for e in data['events']:
            if e['id'] in seen:continue
            seen.add(e['id'])
            a=e['actor']; what=e['type']
            if what=='series-ended-game':
                for final in e['seriesState']['games']:
                    if final['finished'] and 'segments' in final:
                        expected[final['id']]={int(r['id'][6:]) for r in final['segments'] if r['id'].startswith('round-') and r['finished']}
                finished.update(x['id'] for x in e['seriesState']['games'] if x['finished'])
            elif what=='game-started-round':
                games=e['seriesState']['games']
                g=next(g for g in games if g['id']==a['id'])
                # A restart can rewind within a game, even when the game ID is unchanged.
                rid=int(e['target']['id'][6:])
                previous=rounds.setdefault(g['id'],set())
                if previous and rid<=max(previous):
                    if rid not in previous: raise ValueError('Non-contiguous replay')
                    kept=[(game,row) for game,row in rows if game!=g['id'] or int(row[8])<rid]
                    rolled+=len(rows)-len(kept)
                    rows=kept
                    previous.difference_update({r for r in previous if r>=rid})
                previous.add(rid)
                bounds=g['map']['bounds'];active={};freeze=True
                for t in g['teams']:
                    for p in t['players']:
                        agent=p['character']['name']
                        if agent not in ABILITIES:continue
                        row=[sid,stamp[:10],g['map']['name'],g['titleVersion']['name'],t['name'],t['side'],agent,ABILITIES[agent],e['target']['id'][6:],[],0,0]
                        active[p['id']]=row;rows.append((g['id'],row))
            elif what=='round-ended-freezetime':freeze=False
            elif what=='player-used-ability' and a['id'] in active:
                row=active[a['id']]
                if row[7]!=e['target']['id']:continue
                assert a['state']['side']==row[5] and e['seriesState']['games'][-1]['id']==g['id']
                r=supplement.get(e['id'])
                if not r or (r['game_id'],r['player_id'],r['ability'],r['series_id'])!=(g['id'],a['id'],row[7],sid):
                    row[10]+=1;continue
                try:cell=sector(r['interpolated']['position'],bounds)
                except (KeyError, TypeError, ValueError):
                    row[10]+=1;continue
                row[9].append(('P' if freeze else 'L')+cell)
                row[11]+=1
    if not finished: raise ValueError('No completed games')
    for game,ids in expected.items():
        if ids!=rounds.get(game,set()):raise ValueError(f'{sid} round history disagrees with final state')
    print(sid,'rewound',rolled, len(finished),'completed games, excluded',sum(i not in finished for i,r in rows),'rows',file=sys.stderr)
    for gid,r in rows:
        if gid not in finished: continue
        r[9]=','.join(r[9]) or '-'
        yield r
if __name__=='__main__':
    folder=Path(sys.argv[1])
    writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    for file in sorted(folder.glob('events_*_grid.jsonl.zst')):
        writer.writerows(extract(folder,file.name.split('_')[1]))
