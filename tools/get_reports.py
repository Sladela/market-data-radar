"""Official numbers and dates for the page that explains the economic reports. If a source fails, the last good value stays."""
import json,re,subprocess,io,csv,zipfile,datetime as D,os,html
OUT='../data/reports.json'; UA='Mozilla/5.0 (compatible) Market Data Radar open data project'
try: old=json.load(open(OUT))
except Exception: old={}
now=D.datetime.now(D.timezone.utc); today=now.date().isoformat(); cut=(now+D.timedelta(hours=9)).date().isoformat()  # after 15:00 UTC the reports of the day are out
R=dict(old.get('v',{})); N=dict(old.get('next',{}))
def raw(u,*a):
    r=subprocess.run(['curl','-sL','--fail','-m','90','-A',UA,*a,u],capture_output=True)
    if r.returncode or not r.stdout: raise IOError(f'{u} {r.returncode}')
    return r.stdout
txt=lambda u,*a: raw(u,*a).decode('utf8','ignore')
def safe(f):
    try: f(); print('ok ',f.__name__)
    except Exception as e: print('KEPT the old value:',f.__name__,str(e)[:150])
def put(k,per,val,prev=None,**x): R[k]=dict(per=per,val=val,prev=prev,**x)
MN='January February March April May June July August September October November December'.split()
pm=lambda y,m:f'{MN[int(m)-1]} {y}'; pq=lambda s:f'{s[-2:]} {s[:4]}'
def bls():
    ids=dict(CUUR0000SA0='cpi',CUUR0000SA0L1E='core',CES0000000001='pay',LNS14000000='un',WPUFD4='ppi',JTS000000000000000JOL='jolts')
    j=json.loads(txt('https://api.bls.gov/publicAPI/v1/timeseries/data/','-H','Content-Type: application/json','-d',json.dumps(dict(seriesid=list(ids)))))
    if j['status']!='REQUEST_SUCCEEDED': raise IOError(j.get('message'))
    S={}
    for s in j['Results']['series']: S[ids[s['seriesID']]]={(int(x['year']),int(x['period'][1:])):float(x['value']) for x in s['data'] if x['period'][1:]!='13' and re.fullmatch(r'[\d.]+',x['value'])}
    def yoy(k):
        s=S[k]; L=[(t,(s[t]/s[t[0]-1,t[1]]-1)*100) for t in sorted(s) if (t[0]-1,t[1]) in s]; return L[-1],L[-2]
    a,b=yoy('cpi'); c,_=yoy('core'); put('cpi',pm(*a[0]),round(a[1],1),round(b[1],1),core=round(c[1],1))
    a,b=yoy('ppi'); put('ppi',pm(*a[0]),round(a[1],1),round(b[1],1))
    p=S['pay']; t=sorted(p); put('jobs',pm(*t[-1]),int(round(p[t[-1]]-p[t[-2]]))*1000,int(round(p[t[-2]]-p[t[-3]]))*1000,un=S['un'][max(S['un'])],unprev=S['un'][sorted(S['un'])[-2]])
    q=S['jolts']; t=sorted(q); put('jolts',pm(*t[-1]),round(q[t[-1]]/1000,1),round(q[t[-2]]/1000,1))
def bea_dates():
    j=json.loads(txt('https://apps.bea.gov/API/signup/release_dates.json'))
    for k,n in(('gdp','Gross Domestic Product'),('pce','Personal Income and Outlays')): N[k]=min(x[:10] for x in j[n]['release_dates'] if x[:10]>=cut)
def bea():
    z=zipfile.ZipFile(io.BytesIO(raw('https://apps.bea.gov/national/Release/TXT/FlatFiles.ZIP')))
    def get(f,s): return [(r[1],float(r[2].replace(',',''))) for r in csv.reader(io.TextIOWrapper(z.open(f),'utf8')) if r and r[0]==s]
    g=get('nipadataQ.txt','A191RL'); put('gdp',f'{g[-1][0][4:]} {g[-1][0][:4]}',g[-1][1],g[-2][1])
    y=lambda L,i:round((L[i][1]/L[i-12][1]-1)*100,1); a=get('nipadataM.txt','DPCERG'); c=get('nipadataM.txt','DPCCRG'); put('pce',pm(a[-1][0][:4],a[-1][0][5:]),y(a,-1),y(a,-2),core=y(c,-1))
def nowcast():
    x=json.loads(txt('https://www.clevelandfed.org/-/media/files/webcharts/inflationnowcasting/nowcast_year.json?sc_lang=en'))
    M=sorted(x,key=lambda e:tuple(map(int,e['chart']['subcaption'].split('-')))); F={}
    for e in M[-3:]:
        s={d['seriesname']:[p.get('value') for p in d['data'] if p.get('value') not in(None,'')] for d in e['dataset']}; y,m=e['chart']['subcaption'].split('-')
        for k,n in(('cpi','CPI Inflation'),('pce','PCE Inflation')):
            if s.get(n) and not s.get('Actual '+n): F.setdefault(k,[pm(y,m),round(float(s[n][-1]),1),e['chart']['_comment'][:10]])
    if not F: raise IOError('no forecast')
    R['nowcast']=F
def rates():
    r=json.loads(txt('https://markets.newyorkfed.org/api/rates/unsecured/effr/last/1.json'))['refRates'][0]; R['fed']=dict(lo=r['targetRateFrom'],hi=r['targetRateTo'],date=r['effectiveDate'])
def treasury():
    y=today[:4]
    for yy in(y,str(int(y)-1)):
        L=list(csv.DictReader(io.StringIO(txt(f'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{yy}/all?type=daily_treasury_yield_curve&field_tdr_date_value={yy}&page&_format=csv'))))
        if L: break
    m,d,y=L[0]['Date'].split('/'); R['us2y']=dict(v=float(L[0]['2 Yr']),date=f'{y}-{m}-{d}')
def ecb():
    f=lambda k:list(csv.DictReader(io.StringIO(txt(f'https://data-api.ecb.europa.eu/service/data/{k}?lastNObservations=1&format=csvdata'))))[-1]
    a=f('FM/D.U2.EUR.4F.KR.DFR.LEV'); b=f('YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_2Y'); R['ecb']=dict(v=float(a['OBS_VALUE'])); R['eu2y']=dict(v=round(float(b['OBS_VALUE']),2),date=b['TIME_PERIOD'])
def eurostat():
    def g(q,geo=''):
        j=json.loads(txt('https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/'+q)); ix={v:k for k,v in j['dimension']['time']['category']['index'].items()}; return sorted((ix[int(k)],v) for k,v in j['value'].items())
    P=lambda s:pm(*s.split('-')); a=g('prc_hicp_minr?geo=EA&coicop18=TOTAL&unit=RCH_A&lastTimePeriod=3'); put('hicp',P(a[-1][0]),a[-1][1],a[-2][1])
    a=g('une_rt_m?geo=EA21&s_adj=SA&age=TOTAL&unit=PC_ACT&sex=T&lastTimePeriod=4'); put('eun',P(a[-1][0]),a[-1][1],a[-2][1])
    a=g('namq_10_gdp?geo=EA20&s_adj=SCA&na_item=B1GQ&unit=CLV_PCH_PRE&lastTimePeriod=3'); put('egdp',pq(a[-1][0]),a[-1][1],a[-2][1])
def eurostat_dates():
    E=re.findall(r'BEGIN:VEVENT(.*?)END:VEVENT',txt('https://ec.europa.eu/eurostat/o/calendars/eventsIcal').replace('\r\n ',''),re.S); L=[]
    for e in E: s=re.search(r'DTSTART[^:]*:(\d{8})',e)[1]; L.append((f'{s[:4]}-{s[4:6]}-{s[6:]}',re.search(r'SUMMARY[^:]*:(.*)',e)[1].strip()))
    for k,p in(('hicp',r'^(Flash estimate inflation euro area|Inflation \(HICP\))'),('eun',r'^Unemployment$'),('egdp',r'GDP.*(EU and euro area|update)')): N[k]=min(d for d,t in L if d>=cut and re.search(p,t))
def meetings():
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',txt('https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm'))); L=[]
    for y,b in re.findall(r'(20\d\d) FOMC Meetings(.*?)(?=20\d\d FOMC Meetings|$)',t):
        for m,a,m2,z in re.findall(r'\b([A-Z][a-z]+)(?:/[A-Z][a-z]+)? (\d{1,2})-(?:([A-Z][a-z]+) )?(\d{1,2})\*?',b)[:8]:
            if m in MN or m[:3] in [x[:3] for x in MN]:
                k=[x[:3] for x in MN].index(m[:3])+1; k=k%12+1 if int(z)<int(a) else k; L.append(f'{y}-{k:02d}-{int(z):02d}')
    N['fed']=min(d for d in L if d>=cut)
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',txt('https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html')))
    N['ecb']=min(f'{y}-{m}-{d}' for d,m,y in re.findall(r'(\d\d)/(\d\d)/(\d{4}) Governing Council of the ECB: monetary policy meeting[^/]*?\(Day 2\)',t) if f'{y}-{m}-{d}'>=cut)
for f in(bls,bea_dates,bea,nowcast,rates,treasury,ecb,eurostat,eurostat_dates,meetings): safe(f)
N={k:v for k,v in N.items() if v>=today}
json.dump(dict(built=today,v=R,next=N),open(OUT,'w'),indent=1); print(json.dumps(R),json.dumps(N))
