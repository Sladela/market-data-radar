"""The economy of each country (World Bank), interest rates and their changes (BIS), and the days of the next decisions of central banks."""
import json,subprocess,csv,io,zipfile,os,datetime as D
UA='Mozilla/5.0 (Market Data Radar, open data project)'; OUT='../data/world.json'; M=json.load(open('../data/markets.json')); today=str(D.datetime.now(D.timezone.utc).date())
get=lambda u,m=90:subprocess.run(['curl','-sL','--retry','2','-m',str(m),'-A',UA,u],capture_output=True).stdout
try: old=json.load(open(OUT))
except Exception: old=dict(c={},rates=[])
WB={'pop':'SP.POP.TOTL','gdp':'NY.GDP.MKTP.CD','gr':'NY.GDP.MKTP.KD.ZG','pc':'NY.GDP.PCAP.CD','inf':'FP.CPI.TOTL.ZG','un':'SL.UEM.TOTL.ZS','ca':'BN.CAB.XOKA.GD.ZS','ex':'NE.EXP.GNFS.ZS','debt':'GC.DOD.TOTL.GD.ZS','life':'SP.DYN.LE00.IN','city':'SP.URB.TOTL.IN.ZS'}
C={k:dict(old['c'].get(k,{})) for k in M}; y=int(today[:4]); ids=';'.join({'XM':'XC'}.get(k,k) for k in M if k!='TW')
for k,i in WB.items():
    try:
        j=json.loads(get(f'https://api.worldbank.org/v2/country/{ids}/indicator/{i}?format=json&date={y-8}:{y}&per_page=2000'))[1]; B={}
        for r in j:
            if r['value'] is not None: B.setdefault(r['country']['id'],[]).append((int(r['date']),r['value']))
        if len(B)<(25 if k=='debt' else 55): raise ValueError(len(B))
        for c,v in B.items():
            c={'XC':'XM'}.get(c,c); v.sort()
            if c in C: C[c][k]=[v[-1][0],round(v[-1][1],2)]+([round(v[-2][1],2)] if len(v)>1 else [])
    except Exception as e: print('kept',k,repr(e)[:80])
# interest rates of central banks, every day, in one file of the BIS
rates=old['rates']
try:
    z=zipfile.ZipFile(io.BytesIO(get('https://data.bis.org/static/bulk/WS_CBPOL_csv_flat.zip',240))); R={}; cut=f'{y-2}{today[4:]}'
    for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]),'utf8')):
        if r[3].startswith('D') and r[5]>=cut and r[6] not in('','NaN'): R.setdefault(r[4],[]).append((r[5],float(r[6])))
    N=[]
    for a,v in R.items():
        c,n=a.split(': ',1); v.sort()
        if (D.date.fromisoformat(today)-D.date.fromisoformat(v[-1][0])).days>200: continue
        ch=[(d1,x1,x0) for (d0,x0),(d1,x1) in zip(v,v[1:]) if x1!=x0]; L=ch[-1] if ch else None
        if c in C: C[c]['rate']=[round(v[-1][1],3),L[0] if L else None,round(L[2],3) if L else None,v[-1][0]]
        N+=[[d,c,n,round(x1,3),round(x0,3)] for d,x1,x0 in ch if d>=f'{y-1}{today[4:]}']
    if len(R)<25: raise ValueError(len(R))
    rates=sorted(N,reverse=True)
except Exception as e: print('kept the interest rates',repr(e)[:90])
# published by each central bank; the United States and the euro area come with the economic reports
MT={'GB':('Bank of England','2027-02-04 2027-03-18 2027-04-29 2027-06-17 2027-07-29 2027-09-16 2027-11-04 2027-12-16'),'JP':('Bank of Japan','2027-01-22 2027-03-18 2027-04-28 2027-06-11 2027-07-22 2027-09-22 2027-10-29 2027-12-17'),'AU':('Reserve Bank of Australia','2027-02-09 2027-03-23 2027-05-04 2027-06-22 2027-08-10 2027-09-28 2027-11-02 2027-12-14'),'CH':('Swiss National Bank','2027-03-18 2027-06-24 2027-09-23'),'CA':('Bank of Canada','2027-01-27 2027-03-03 2027-04-28 2027-06-02 2027-07-21 2027-09-08 2027-10-27 2027-12-08'),'ZA':('South African Reserve Bank','2027-01-28 2027-03-18 2027-05-27 2027-07-22 2027-09-29 2027-11-25')}
meet=sorted([d,c,n] for c,(n,s) in MT.items() for d in s.split() if d>=today)
json.dump(dict(built=today,c=C,rates=rates,meet=meet),open(OUT,'w'),ensure_ascii=False,separators=(',',':')); print('world',len(C),'rates',sum('rate' in v for v in C.values()),'changes',len(rates),'meetings',len(meet))
