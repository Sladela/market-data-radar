"""Keeps every number of the economic reports after it comes out, so it can be read at any time. Run after get_reports.py. With "seed" it reads the old versions of the file."""
import json,subprocess,sys,datetime as D
OUT='../data/numbers.json'; today=str(D.datetime.now(D.timezone.utc).date())
try: L=json.load(open(OUT))['l']
except Exception: L=[]
KEY=lambda k,x:x.get('per') or (x.get('date') if k in() else None)
def add(R,day):
    for k,x in R['v'].items():
        if k in('nowcast','us2y','eu2y'): continue
        v=x.get('val',x.get('v',x.get('hi'))); per=x.get('per',''); last=next((z for z in reversed(L) if z['k']==k),None)
        if last and last['per']==per and last['v']==v: continue
        e=dict(d=day,k=k,per=per,v=v,p=x.get('prev',last['v'] if last else None)); 
        for a in('core','un','unprev','lo'): 
            if x.get(a) is not None: e[a]=x[a]
        if last and last['per']==per and per: last.update(v=v,r=last.get('r',last['v'])); continue   # the same month, corrected by its source
        if not last: e['first']=1
        L.append(e)
if len(sys.argv)>1:
    for h in reversed(subprocess.run(['git','log','--format=%h %cs','--','../data/reports.json'],capture_output=True,text=True).stdout.split('\n')):
        if h: a,d=h.split(); add(json.loads(subprocess.run(['git','show',a+':data/reports.json'],capture_output=True,text=True).stdout),d)
R=json.load(open('../data/reports.json')); add(R,today); L.sort(key=lambda z:z['d']); json.dump(dict(built=today,l=L[-600:]),open(OUT,'w'),separators=(',',':')); print('numbers',len(L))
