import sys
import json,subprocess,os,time
from companies import C
T={t:c for c,n,t,e in json.load(open('raw/tick.json'))['data']}
os.makedirs('raw/facts',exist_ok=True); miss=[]
for c in C:
    if not c['t']: continue
    k=T.get(c['t']); 
    if not k: miss.append((c['n'],c['t'])); continue
    o=f'raw/facts/{c["t"]}.json'
    if 'new' in sys.argv and os.path.exists(o): continue
    subprocess.run(['curl','-s','--compressed','-m','60','-A','Market Data Radar open data project, contact on the issues page of Sladela market-data-radar','-o',o+'.new',f'https://data.sec.gov/api/xbrl/companyfacts/CIK{k:010d}.json']); time.sleep(.12)
    try: assert json.load(open(o+'.new'))['facts']; os.replace(o+'.new',o)
    except Exception: print('kept old file',c['n'])
    try:
        j=json.load(open(o))['facts']; 
        if 'us-gaap' not in j and 'ifrs-full' not in j: print('no accounts',c['n'],list(j))
    except Exception as e: print('bad',c['n'],e)
print('no ticker',miss)
