import pandas as pd,json,numpy as np
iso='AUS AU AUT AT BEL BE BGR BG BRA BR CAN CA CHE CH CHL CL CHN CN COL CO CRI CR CZE CZ DEU DE DNK DK EA20 XM ESP ES EST EE FIN FI FRA FR GBR GB GRC GR HRV HR HUN HU IDN ID IND IN IRL IE ISL IS ISR IL ITA IT JPN JP KOR KR LTU LT LUX LU LVA LV MEX MX NLD NL NOR NO NZL NZ POL PL PRT PT ROU RO RUS RU SVK SK SVN SI SWE SE TUR TR USA US ZAF ZA'.split(); I=dict(zip(iso[::2],iso[1::2]))
NM={'China (People’s Republic of)':'China','Slovak Republic':'Slovakia','Euro area (20 countries)':'Euro area'}
d=pd.read_csv('raw/oecd.csv',low_memory=False); d['p']=pd.PeriodIndex(d.TIME_PERIOD,freq='M')
c=pd.read_csv('raw/cpi.csv',low_memory=False,keep_default_na=False); c['p']=pd.PeriodIndex(c.TIME_PERIOD,freq='M'); c['v']=pd.to_numeric(c.OBS_VALUE,errors='coerce')
x=pd.read_csv('raw/fx.csv',low_memory=False,keep_default_na=False); x['p']=pd.PeriodIndex(x.TIME_PERIOD,freq='M'); x['v']=pd.to_numeric(x.OBS_VALUE,errors='coerce')
O={}
r=lambda s,n=5:[None if pd.isna(v) else float(f'{v:.{n}g}') for v in s]
for k,g in d.groupby('REF_AREA'):
    s=g.set_index('p').OBS_VALUE.sort_index(); assert s.index.is_unique; s=s[s>=0.05]; s=s[s.index>=s.index[0]]; ix=pd.period_range(s.index[0],s.index[-1],freq='M'); gap=len(ix)-len(s.dropna()); s=s.reindex(ix)
    a=c[c.REF_AREA==I[k]].set_index('p').v.sort_index().dropna(); a=a[~a.index.duplicated()].reindex(pd.period_range(a.index[0],a.index[-1],freq='M')) if len(a) else a
    f=x[x.REF_AREA==I[k]]; cur=f.groupby('CURRENCY').size().to_dict(); f=f.sort_values('p').drop_duplicates('p',keep='last').set_index('p').v.dropna()
    qa=0
    if len(a): qa=a.isna().mean(); a=a.interpolate(limit=2)
    n=g['Reference area'].iloc[0]; n=NM.get(n,n)
    ch=s.pct_change(fill_method=None)
    print(k,n,s.index[0],s.index[-1],'gap',gap,'| cpi',(a.index[0],a.index[-1],round(qa,2)) if len(a) else None,'| fx',(f.index[0],f.index[-1],cur) if len(f) else None,'| min/max month',round(ch.min(),2),round(ch.max(),2),str(ch.idxmax()), 'last',round(s.iloc[-1],1))
    O[I[k]]=dict(n=n,s=str(ix[0]),i=r(s,5),c=r(a.reindex(ix),5) if len(a) else None,f=r(f.reindex(ix),5) if k!='USA' else None)
# ---- markets that the OECD does not have: World Bank, Global Economic Monitor
import collections
def gem(k):
    d=collections.defaultdict(dict)
    for q in range(1,5):
        try: j=json.load(open(f'raw/gem_{k}_{q}.json'))
        except Exception: continue
        for v in (j[1] if len(j)>1 and j[1] else []):
            if v['value'] is not None: d[v['country']['id']][v['date']]=v['value']
    return d
G,GC=gem('DSTKMKTXN'),gem('cpi')
A='BHR BH Bahrain|BIH BA Bosnia and Herzegovina|HKG HK Hong Kong|JOR JO Jordan|KAZ KZ Kazakhstan|KEN KE Kenya|MKD MK North Macedonia|MYS MY Malaysia|MLT MT Malta|NGA NG Nigeria|OMN OM Oman|PAK PK Pakistan|PER PE Peru|PHL PH Philippines|QAT QA Qatar|SAU SA Saudi Arabia|SGP SG Singapore|LKA LK Sri Lanka|TWN TW Taiwan|THA TH Thailand|TUN TN Tunisia|UGA UG Uganda|UKR UA Ukraine|ARE AE United Arab Emirates|VNM VN Vietnam'
P_=lambda d:pd.Series({pd.Period(a.replace('M','-'),freq='M'):v for a,v in d.items()}).sort_index()
for z in A.split('|'):
    a,b,n=z.split(' ',2); s=P_(G[a]); s=s[s>=0.05]; ix=pd.period_range(s.index[0],s.index[-1],freq='M'); gap=len(ix)-len(s); s=s.reindex(ix)
    q=c[c.REF_AREA==b].set_index('p').v.sort_index().dropna(); src='BIS'
    if not len(q) and GC.get(a): q=P_(GC[a]); src='WB'
    f=x[x.REF_AREA==b].sort_values('p').drop_duplicates('p',keep='last').set_index('p').v.dropna(); ch=s.pct_change(fill_method=None)
    print(b,n,s.index[0],s.index[-1],'gap',gap,'| cpi',src,(q.index[0],q.index[-1]) if len(q) else None,'| fx',(f.index[0],f.index[-1]) if len(f) else None,'|',round(ch.min(),2),str(ch.idxmin()),round(ch.max(),2),str(ch.idxmax()))
    O[b]=dict(n=n,s=str(ix[0]),i=r(s,5),c=r(q.reindex(ix),5) if len(q) else None,f=r(f.reindex(ix),5) if len(f) else None,g=1)
json.dump(O,open('markets.json','w'),separators=(',',':'),ensure_ascii=False)
