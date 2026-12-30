import unittest
from unittest.mock import patch
from extract import sector,extract
bounds={'min':{'x':0,'y':0},'max':{'x':90,'y':90}}
class InputTest(unittest.TestCase):
    def test_edges(self):
        for (x,y),expected in [((0,90),'A1'),((90,0),'C3'),((30,30),'B2'),((60,60),'C1')]:
            self.assertEqual(sector(dict(x=x,y=y),bounds),expected)
        with self.assertRaises(ValueError):sector(dict(x=92,y=8),bounds)
    def test_restart(self):
        def game(gid,done=False):
            return dict(id=gid,map=dict(bounds=bounds,name='synthetic'),titleVersion=dict(name='test'),finished=done,teams=[dict(name='Fixture',side='defender',players=[dict(id='p',character=dict(name='cypher'))])])
        def event(key,kind,gid):
            return dict(id=key,type=kind,actor=dict(id=gid),target=dict(id='round-1'),seriesState=dict(games=[game(gid,kind=='series-ended-game')]))
        cast=event('cast','player-used-ability','ok')
        cast.update(actor=dict(id='p',state=dict(side='defender')),target=dict(id='trapwire'))
        sup=dict(grid_event_id='cast',in_grid=True,quality='ok',game_id='ok',player_id='p',ability='trapwire',series_id='101',interpolated=dict(position=dict(x=10,y=40)))
        events=[event('start1','game-started-round','abandoned'),event('start2','game-started-round','ok'),cast,cast,event('end','series-ended-game','ok')]
        def run(rows):
            with patch('extract.records',side_effect=[rows,[dict(occurredAt='2026-01-01',events=events)]]):
                from pathlib import Path
                return list(extract(Path('.'),'101'))
        rows=run([sup])
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0][9:],['PA2',0,1])
        for change in [dict(quality='bad'),dict(game_id='wrong'),dict(player_id='other'),dict(ability='other'),dict(series_id='999')]:
            self.assertEqual(run([sup|change])[0][9:],['-',1,0])
        # An in-game rollback must drop both the prior round and its later successors.
        original=events[:]
        next_round=event("round2","game-started-round","ok")
        next_round["target"]["id"]="round-2"
        events[4:4]=[next_round,event("rollback","game-started-round","ok")]
        self.assertEqual([r[9:] for r in run([sup])],[["-",0,0]])
        events[-1]["seriesState"]["games"][0]["segments"]=[{"id":"round-2","finished":True}]
        with self.assertRaises(ValueError):run([sup])
if __name__=='__main__':unittest.main()
