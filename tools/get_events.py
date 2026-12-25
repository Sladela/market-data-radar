"""Company calendar: official notices of US companies (SEC), when the next results may come, days when the exchanges close, and economic reports."""
import json,subprocess,time,os,datetime as D
from companies import C
UA='Market Data Radar open data project, contact on the issues page of Sladela market-data-radar'
T={t:c for c,n,t,e in json.load(open('company_codes.json'))['data']}; NOW=D.datetime.now(D.timezone.utc).date(); day=D.date.fromisoformat; os.makedirs('raw/sub',exist_ok=True)
SKIP={'NASDAQ:WBD'}
# official codes of a notice, the most important first: code, kind, words for the page
IT=[('1.03','risk','Asks a court for protection from its debts'),('4.02','risk','Says that some old accounts are wrong'),('1.05','risk','Reports a computer attack'),('2.02','results','Published its results'),('2.01','deal','Bought or sold a business'),('5.01','deal','Has a new controlling owner'),('5.02','people','Change of a boss or a director'),('2.05','risk','Will close or cut a part of the business'),('2.06','risk','Something it owns lost a lot of value'),('3.01','risk','Notice about its place on the stock exchange'),('1.01','deal','Signed an important contract'),('1.02','deal','Ended an important contract'),('4.01','people','Changed the firm that checks its accounts'),('5.07','people','The owners voted'),('2.03','money','Took on new debt'),('3.02','money','Sold new shares'),('3.03','money','Changed the rights of its shares'),('5.03','other','Changed its internal rules'),('8.01','other','Other news for investors'),('7.01','other','Information for investors')]
def results(r,ix):
    q=sorted({day(r['filingDate'][k]) for k in ix if '2.02' in r['items'][k]}); per=sorted({day(r['filingDate'][k]) for k in range(len(r['form'])) if r['form'][k] in('10-Q','10-K')}); o=set()
    for p in per:  # a company can publish more than once: keep the notice that comes with the quarterly accounts
        c=[x for x in q if 0<=(p-x).days<=35]
        if c: b=[x for x in c if x<p]; o.add(max(b) if b else max(c))
    if q and (not o or (q[-1]-max(o)).days>50): o.add(q[-1])
    return sorted(o)
def expect(q):
    """Same week as one year ago; if we do not have last year, three months after the last results. Tested: 96 of 100 fall within a week."""
    last=q[-1]; c=[y+D.timedelta(364) for y in q if D.timedelta(50)<y+D.timedelta(364)-last<=D.timedelta(135)]; return min(c) if c else last+D.timedelta(91)
def build():
    try: old=json.load(open('../data/events.json'))
    except Exception: old=None
    E=[]; ok=0; us=0
    for i,c in enumerate(C):
        if not c['t'] or c['t'] not in T or c['tv'] in SKIP: continue
        k=T[c['t']]; o=f"raw/sub/{c['t']}.json"; subprocess.run(['curl','-s','--compressed','--retry','2','-m','60','-A',UA,'-o',o+'.new',f'https://data.sec.gov/submissions/CIK{k:010d}.json']); time.sleep(.13)
        try: json.load(open(o+'.new'))['filings']; os.replace(o+'.new',o)
        except Exception: print('kept old file',c['n'])
        try: r=json.load(open(o))['filings']['recent']
        except Exception: continue
        ok+=1; ix=[j for j in range(len(r['form'])) if r['form'][j]=='8-K']
        if not ix or (NOW-day(r['filingDate'][ix[0]])).days>200: continue
        us+=1; seen=set()
        for j in ix:
            f=day(r['filingDate'][j])
            if (NOW-f).days>120: break
            it=set(r['items'][j].split(',')); L=[x for x in IT if x[0] in it]
            if not L: continue
            a=L[0]; b=next((x for x in L[1:] if x[1]!='other' and x[1]!=a[1]),None); key=(f,a[2])
            if key in seen: continue
            seen.add(key); E.append(dict(d=str(f),k=a[1],i=i,x=a[2]+('. '+b[2] if b else ''),u=f"https://www.sec.gov/Archives/edgar/data/{k}/{r['accessionNumber'][j].replace('-','')}/{r['primaryDocument'][j]}"))
        q=results(r,ix)
        if q:
            n=expect(q)
            while n.weekday()>4: n+=D.timedelta(1)
            if n>=NOW-D.timedelta(10): E.append(dict(d=str(max(n,NOW)),k='next',i=i,l=str(q[-1])))
    if ok<100:
        print('KEPT the old events: only',ok,'answers'); return
    E+=[dict(d=d,k='closed',x=x,m=m,**({'t':t} if t else {})) for m,d,x,t in HOL if NOW-D.timedelta(120)<=day(d)<=NOW+D.timedelta(200)]
    json.dump(dict(built=str(NOW),us=us,e=sorted(E,key=lambda e:(e['d'],e['k'],e.get('i',-1)))),open('../data/events.json','w'),ensure_ascii=False,separators=(',',':')); print('events',len(E),'companies',us,'of',ok)
# published by the exchanges: https://www.nyse.com/trade/hours-calendars and https://live.euronext.com/en/resources/trading-hours-holidays ; t = closing time in UTC on a short day
Y,U='Paris stock exchange (Euronext)','US stock exchanges'
HOL=[(U,d,x,None) for d,x in (('2026-09-07','Labor Day'),('2026-11-26','Thanksgiving'),('2026-12-25','Christmas Day'),('2027-01-01','New Year’s Day'),('2027-01-18','Martin Luther King Jr. Day'),('2027-02-15','Washington’s Birthday'),('2027-03-26','Good Friday'),('2027-05-31','Memorial Day'),('2027-06-18','Juneteenth'),('2027-07-05','Independence Day'),('2027-09-06','Labor Day'),('2027-11-25','Thanksgiving'),('2027-12-24','Christmas Day'),('2028-01-17','Martin Luther King Jr. Day'),('2028-02-21','Washington’s Birthday'),('2028-04-14','Good Friday'),('2028-05-29','Memorial Day'),('2028-06-19','Juneteenth'),('2028-07-04','Independence Day'),('2028-09-04','Labor Day'),('2028-11-23','Thanksgiving'),('2028-12-25','Christmas Day'))]
HOL+=[(U,d,x,t) for d,x,t in (('2026-11-27','Day after Thanksgiving','18:00'),('2026-12-24','Christmas Eve','18:00'),('2027-11-26','Day after Thanksgiving','18:00'),('2028-07-03','Day before Independence Day','17:00'),('2028-11-24','Day after Thanksgiving','18:00'))]
HOL+=[(Y,d,x,t) for d,x,t in (('2026-12-24','Christmas Eve','13:05'),('2026-12-25','Christmas Day',None),('2026-12-31','New Year’s Eve','13:05'),('2027-01-01','New Year’s Day',None),('2027-03-26','Good Friday',None),('2027-03-29','Easter Monday',None),('2027-12-24','Christmas Eve','13:05'),('2027-12-31','New Year’s Eve','13:05'))]
if __name__=='__main__': build()
