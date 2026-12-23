import json,glob,re,collections,datetime as D,statistics as S,csv,shutil,os
from companies import C
NOLIVE={'TADAWUL:2222','BIST:THYAO','BIST:KCHOL'}; SKIP={i for i,c in enumerate(C) if c['tv']=='NASDAQ:WBD'}
W=lambda n,o:json.dump(o,open(f'../data/{n}.json','w'),separators=(',',':'),ensure_ascii=False)
# ---- news
TOP=[('Results',r'earnings|revenue|quarter|profits?|results|guidance|forecast|sales (rise|fall|jump|drop)|dividend|buyback'),('Share price',r'shares?|stocks?|price target|analysts?|rating|upgrade|downgrade|nasdaq|market cap|rall(y|ies)|bull|bear\b'),('Deals',r'acqui\w+|merger|merge|takeover|buyout|stake|joint venture|partner(s|ship)?|invests?|investment|deal\b|ipo\b'),('Courts and rules',r'lawsuit|sues?\b|sued|court|judge|antitrust|fine[sd]?\b|regulat\w+|ftc|probe|investigat\w+|settle\w*|ban(s|ned)?\b|tariffs?|curbs|senate|commission'),('Jobs',r'layoffs?|job cuts?|cuts? (\w+ )?jobs|hiring|hires?|strike|union|workers|staff|employees'),('Products',r'launch\w*|unveil\w*|new model|release[sd]?|debut\w*|feature|update'),('Safety',r'recall\w*|crash\w*|fire|defect|outage|breach|hack\w*|security flaw|deaths?|killed|safety'),('AI',r'\bai\b|artificial intelligence|chips?\b|data cent\w+|chatbot|agents?\b'),('Bosses',r'\bceo\b|\bcfo\b|chief executive|chairman|founder|steps down|resign\w*|appoint\w*|names .* (as|to)')]
TOP=[(n,re.compile(r'\b('+p+')',re.I)) for n,p in TOP]
fs=sorted(glob.glob('raw/news_v2/*.json')); last=D.datetime.strptime(os.path.basename(fs[-1])[:14],'%Y%m%d%H%M%S'); N=90; end=last.date(); day=lambda ts:(end-D.date(int(ts[:4]),int(ts[4:6]),int(ts[6:8]))).days
st={}; tot=[0]*N; raw=0
for f in fs:
    n,R=json.load(open(f)); ts=os.path.basename(f)[:14]; k=day(ts)
    if k>=N: continue
    tot[N-1-k]+=n
    for ts,t,u,dm,tone,hit in R:
        hit=[h for h in hit if h not in SKIP]
        if not hit: continue
        raw+=1; t=re.sub(r'\s+',' ',t); base=re.split(r'\s+[|–—-]\s+(?=[^|–—-]{2,45}$)',t)[0] if len(t)>45 else t
        key=re.sub(r'[^a-z0-9]','',base.lower())[:70]
        if len(key)<12: continue
        x=st.get(key)
        if x is None: st[key]=[ts,base,u,dm,[tone],set(hit),{dm}]
        else: x[4].append(tone); x[5]|=set(hit); x[6].add(dm)
print('headlines',raw,'different stories',len(st),'from',end-D.timedelta(days=N-1),'to',end)
by=collections.defaultdict(list)
for x in st.values():
    for h in x[5]: by[h].append(x)
news={}; summ=[]
for i,c in enumerate(C):
    if i in SKIP: continue
    L=by.get(i,[]); n=[0]*N; ts=[0]*N
    for x in L: k=N-1-day(x[0]); n[k]+=1; ts[k]+=sum(x[4])/len(x[4])
    tone=[round(a/b,2) if b else None for a,b in zip(ts,n)]
    T=[sum(x[4])/len(x[4]) for x in L]; tp=[sum(bool(p.search(x[1])) for x in L) for _,p in TOP]
    w=sum(n[-7:])/7; b=n[:-7]; m=sum(b)/len(b); sd=max(S.pstdev([sum(b[j:j+7])/7 for j in range(0,len(b)-6)]),.15); w30=[x for x in L if day(x[0])<30]; w7=[x for x in L if day(x[0])<7]
    tn=lambda q:round(sum(sum(x[4])/len(x[4]) for x in q)/len(q),2) if q else None
    summ.append(dict(i=i,n=len(L),n7=len(w7),n30=len(w30),t7=tn(w7) if len(w7)>=5 else None,t30=tn(w30) if len(w30)>=5 else None,t90=tn(L) if len(L)>=5 else None,x=round(w/m,1) if m>=.3 else None,z=round((w-m)/sd,1),pos=round(sum(t>1.5 for t in T)/len(T),3) if T else None,neg=round(sum(t<-1.5 for t in T)/len(T),3) if T else None,tp=tp))
    rec=sorted([x for x in L if day(x[0])<14],key=lambda x:(-len(x[6]),x[0]))[:12]; new=sorted(L,key=lambda x:x[0],reverse=True)[:14]; seen=set(); H=[]
    for x in rec+new:
        if id(x) in seen: continue
        seen.add(id(x)); H.append([x[0][:8],x[1],x[2],x[3],round(sum(x[4])/len(x[4]),1),len(x[6])])
    news[i]=dict(n=n,t=tone,h=sorted(H,key=lambda h:h[0],reverse=True))
W('news',news)
# sector tone by week
sec=collections.defaultdict(lambda:[[0,0] for _ in range(13)])
for x in st.values():
    k=day(x[0])//7
    if k<13:
        for s in {C[h]['s'] for h in x[5]}: q=sec[s][12-k]; q[0]+=1; q[1]+=sum(x[4])/len(x[4])
# ---- company list and accounts
A={int(k):v for k,v in json.load(open('acc.json')).items()}
def sig(x,n=5): return None if x is None else float(f'{x:.{n}g}')
W('companies',dict(topics=[n for n,_ in TOP],from_=str(end-D.timedelta(days=N-1)),to=str(end),stories=len(st),articles=sum(tot),sectors={k:[[a,round(b/a,2) if a else None] for a,b in v] for k,v in sec.items()},list=[dict(i=i,n=c['n'],c=c['c'],s=c['s'],tv=c['tv'],live=0 if c['tv'] in NOLIVE else 1,t=c['t']) for i,c in enumerate(C) if i not in SKIP],news=summ))
W('accounts',{i:{**{k:[sig(x) for x in v] if k not in('u','y') else v for k,v in o.items()}} for i,o in A.items()})
# ---- US screener
T={}
for c,n,t,e in json.load(open('raw/tick.json'))['data']:
    if c not in T: T[c]=(n,t,e)
def fr(k,y):
    try: return {x['cik']:x['val'] for x in json.load(open(f'raw/sec/{k}_{y}.json'))['data']}
    except Exception: return {}
Y={}
for y in range(D.date.today().year-7,D.date.today().year):
    q=[fr(f'rev{j}',y) for j in(1,2,3,4,5)]; rev={}
    for z in q:
        for c,v in z.items(): rev[c]=max(rev.get(c,0),v)
    ni=fr('ni2',y); ni.update(fr('ni',y)); Y[y]=dict(rev=rev,ni=ni,a=fr('assets',y),eq=fr('eq',y),rd=fr('rd',y),cfo=fr('cfo',y),op=fr('opinc',y))
R=[]
for c,(n,t,e) in T.items():
    if e not in('Nasdaq','NYSE','CBOE'): continue
    L_=max(Y); y=L_ if c in Y[L_]['rev'] else L_-1 if c in Y[L_-1]['rev'] else None
    if not y: continue
    g=lambda k,yy=None:Y[yy or y][k].get(c); rv=g('rev'); 
    if not rv or rv<5e6 or g('ni') is None: continue
    p1=g('rev',y-1); p5=g('rev',y-5); eq=g('eq')
    pc=lambda a,b:round(a/b,3) if a is not None and b else None
    R.append([t,n.title() if n.isupper() else n,e,y,sig(rv,4),pc(rv,p1) and round(rv/p1-1,3) if p1 and p1>1e6 else None,round((rv/p5)**.2-1,3) if p5 and p5>1e6 else None,sig(g('ni'),4),pc(g('ni'),rv),round(g('ni')/eq,3) if eq and eq>0 else None,pc(g('rd'),rv),sig(g('cfo'),4)])
R.sort(key=lambda r:-r[4]); W('screener',R); print('screener',len(R)); [print(r) for r in R[:12]]
# ---- long view of the US and market size
L=[r for r in csv.DictReader(open('raw/sp.csv'))]; W('us1871',dict(s=L[0]['Date'][:7],p=[sig(float(r['SP500'] or 0)) for r in L],d=[sig(float(r['Dividend']),4) if r['Dividend'] else None for r in L],e=[sig(float(r['Earnings']),4) if r['Earnings'] else None for r in L],c=[sig(float(r['Consumer Price Index']),5) if r['Consumer Price Index'] else None for r in L],k=[sig(float(r['PE10']),4) if r['PE10'] else None for r in L]))
print('us',L[0]['Date'],L[-1]['Date'],[max((r['Date'] for r in L if r[k]),default=None) for k in('Dividend','Earnings','PE10')])
M=json.load(open('markets.json')); Z={}
for k,ind in(('cap','CM.MKT.LCAP.CD'),('num','CM.MKT.LDOM.NO'),('gdp','CM.MKT.LCAP.GD.ZS')):
    for r in json.load(open(f'raw/wb_{ind}.json'))[1]:
        if r['value'] is not None: Z.setdefault(r['country']['id'],{}).setdefault(k,{})[r['date']]=sig(r['value'],4)
    
for k,m in M.items(): m['w']={a:sorted(b.items()) for a,b in Z.get(k,{}).items()}
W('markets',M); print({k:(m['w'].get('cap') or [None])[-1] for k,m in M.items()})
top=sorted(summ,key=lambda s:-s['n7'])[:12]; print([(C[s['i']]['n'],s['n7'],s['t7'],s['x']) for s in top]); print('unusual',[(C[s['i']]['n'],s['n7'],s['x'],s['z']) for s in sorted(summ,key=lambda s:-s['z'])[:12]])
W('meta',dict(built=str(D.date.today()),markets=len(M)-1))
