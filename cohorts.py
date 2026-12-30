"""Read organizer index and the two folders of licensed files, with no upload."""
import csv,sys,concurrent.futures
from pathlib import Path
from extract import extract
def cohort(row):
    return 'NA' if row['event']=='Game Changers NA - Split 1 2026' else 'VCT' if 'VCT Americas' in row['event'] and 'Cloud9' in row['teams'] else 'DEV' if row['event']=='Game Changers NA - Split 2 2026' and 'Cloud9 GC' in row['teams'] else None
def job(entry):
    path,sid=entry
    return list(extract(path,sid))
if __name__=='__main__':
    from tempfile import TemporaryDirectory
    from shutil import copyfile
    root=Path(sys.argv[1]).resolve()
    out=Path(sys.argv[2]).resolve()
    out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory() as folder,concurrent.futures.ProcessPoolExecutor(3) as pool:
        work=[]
        for item in csv.DictReader(open(root/'val/series.csv',encoding='utf-8-sig')):
            if not cohort(item):continue
            for key in ['file','ability_supplement']:
                file=(root/item[key]).resolve()
                if not file.is_relative_to(root):raise ValueError('Invalid path')
                copyfile(file,Path(folder)/file.name)
            work.append((Path(folder),item['series_id']))
        with (out/'all.tsv').open('w',newline='') as h:
            writer=csv.writer(h,delimiter='\t',lineterminator='\n')
            for batch in pool.map(job,work):writer.writerows(batch)
