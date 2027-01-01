"""The 200 listed companies with the highest value in the world. The list began on 1 January 2027. A company that leaves the 200 stays in the table."""
import html,json,subprocess,csv,io,re,datetime as D
OUT='../data/rank.json'; today=str(D.datetime.now(D.timezone.utc).date()); TOP=200
def main():
    t=subprocess.run(['curl','-sL','--retry','2','-m','60','-A','Mozilla/5.0 (Market Data Radar, open data project)','https://companiesmarketcap.com/?download=csv'],capture_output=True,text=True).stdout
    R=[r for r in csv.reader(io.StringIO(t))][1:]; A=[dict(s=r[2],n=html.unescape(r[1]),c=r[5],v=int(float(r[3])),p=float(r[4] or 0)) for r in R if len(r)>=6 and r[3] and float(r[3])>0]
    try: o=json.load(open(OUT))
    except Exception: o=dict(start=today,l=[],w=[])
    if len(A)<5000 or not 5e11<A[0]['v']<3e13 or A[TOP-1]['v']<2e10: print('KEPT the old ranking',len(A)); return
    A.sort(key=lambda x:-x['v']); K={x['s']:x for x in o['l']}; now={x['s']:(i+1,x) for i,x in enumerate(A)}
    for s,(r,x) in now.items():
        if r>TOP and s not in K: continue
        k=K.setdefault(s,dict(s=s,r0=r,v0=x['v'],p0=x['p'],d0=today,b=r)); k.update(n=x['n'],c=x['c'],v=x['v'],p=x['p'],r=r,u=today); k['b']=min(k['b'],r)
        if r>TOP: k.setdefault('out',today)
        else: k.pop('out',None)
    o['l']=sorted(K.values(),key=lambda x:(x.get('u')!=today,x['r'])); wk=D.date.fromisoformat(today).strftime('%G-%V')
    if not o['w'] or o['w'][-1][0]!=wk: o['w'].append([wk,today,[x['s'] for x in o['l'] if x['u']==today and x['r']<=TOP]])
    o['w']=o['w'][-60:]; o['built']=today; C={}
    for x in A[:TOP]: C[x['c']]=C.get(x['c'],0)+1
    o['by']=sorted(C.items(),key=lambda z:-z[1]); json.dump(o,open(OUT,'w'),ensure_ascii=False,separators=(',',':')); print('ranking',len(o['l']),'first',o['l'][0]['n'],'last',A[TOP-1]['n'])
main()
