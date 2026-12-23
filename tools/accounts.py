import json,os,datetime as D,collections,re
from companies import C
T={t:(c,n,e) for c,n,t,e in json.load(open('raw/tick.json'))['data']}
F={'rev':['us-gaap/RevenueFromContractWithCustomerExcludingAssessedTax','us-gaap/Revenues','us-gaap/RevenuesNetOfInterestExpense','us-gaap/SalesRevenueNet','us-gaap/RevenueFromContractWithCustomerIncludingAssessedTax','ifrs-full/Revenue','ifrs-full/RevenueFromContractsWithCustomers','ifrs-full/RevenueFromSaleOfGoods','ifrs-full/RevenueFromSaleOfGoodsAndRenderingOfServices'],
 'ni':['us-gaap/NetIncomeLoss','ifrs-full/ProfitLossAttributableToOwnersOfParent','us-gaap/ProfitLoss','ifrs-full/ProfitLoss','us-gaap/NetIncomeLossAvailableToCommonStockholdersBasic'],
 'cfo':['us-gaap/NetCashProvidedByUsedInOperatingActivities','us-gaap/NetCashProvidedByUsedInOperatingActivitiesContinuingOperations','ifrs-full/CashFlowsFromUsedInOperatingActivities'],
 'rd':['us-gaap/ResearchAndDevelopmentExpense','ifrs-full/ResearchAndDevelopmentExpense'],
 'a':['us-gaap/Assets','ifrs-full/Assets'],'eq':['us-gaap/StockholdersEquity','ifrs-full/EquityAttributableToOwnersOfParent','us-gaap/StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest','ifrs-full/Equity']}
dd=lambda s:D.date.fromisoformat(s)
def series(f,k,cur=None):
    out={}
    for con in F[k]:
        tx,nm=con.split('/'); u=f.get(tx,{}).get(nm,{}).get('units',{})
        for c,L in u.items():
            if len(c)!=3 or (cur and c!=cur): continue
            for x in L:
                if x.get('form','')[:4] not in('10-K','20-F','40-F'): continue
                if 'start' in x and not 340<=(dd(x['end'])-dd(x['start'])).days<=385: continue
                y=x['end']; p=out.setdefault(c,{}).setdefault(con,{}).get(y)
                if p is None or x['filed']>=p[0]: out[c][con][y]=(x['filed'],x['val'])
    return out
OLD={'XOM':[34088],'BLK':[1364742],'DIS':[1001039]}
import subprocess
for v in OLD.values():
    for k in v:
        o=f'raw/facts/old_{k}.json'
        if not os.path.exists(o): subprocess.run(['curl','-s','--compressed','-m','60','-A','Market Data Radar open data project, contact on the issues page of Sladela market-data-radar','-o',o,f'https://data.sec.gov/api/xbrl/companyfacts/CIK{k:010d}.json'])
R={}
for i,c in enumerate(C):
    if not c['t'] or not os.path.exists(f"raw/facts/{c['t']}.json"): continue
    f=json.load(open(f"raw/facts/{c['t']}.json")).get('facts',{})
    for old in OLD.get(c['t'],[]):
        g=json.load(open(f'raw/facts/old_{old}.json')).get('facts',{})
        for tx,v in g.items():
            for nm,q in v.items():
                for u,L in q['units'].items(): f.setdefault(tx,{}).setdefault(nm,{}).setdefault('units',{}).setdefault(u,[]).extend(L)
    a=series(f,'a'); 
    if not a: print('no assets',c['n']); continue
    cur=max(a,key=lambda k:(max(max(v) for v in a[k].values()),sum(len(v) for v in a[k].values())))
    ends=sorted({y for v in a[cur].values() for y in v}|{y for v in series(f,'ni',cur).get(cur,{}).values() for y in v})
    # one fiscal year end per year: keep dates close to the last fiscal year end
    last=max(y for v in a[cur].values() for y in v); L=dd(last); ok=[y for y in ends if min(abs((dd(y)-D.date(yy,L.month,min(L.day,28))).days) for yy in (dd(y).year-1,dd(y).year,dd(y).year+1))<=10]
    o={'u':cur,'y':ok}
    for k in F:
        s=series(f,k,cur).get(cur,{}); v=[]
        for y in ok:
            z=None
            c_=[(con,s[con][y][1]) for con in F[k] if con in s and y in s[con]]
            if c_:
                if k=='rev':
                    if c['s']=='Finance': c_=[q for q in c_ if 'ifrs' not in q[0] or q[0]=='ifrs-full/Revenue']
                    z=max((q for _,q in c_),default=None)
                else: z=c_[0][1]
            v.append(z)
        o[k]=v
    # drop years without revenue and profit
    keep=[j for j,y in enumerate(ok) if o['ni'][j] is not None]; 
    for k in ['y']+list(F): o[k]=[o[k][j] for j in keep]
    R[i]=o
json.dump(R,open('acc.json','w'))
for i,o in R.items(): print(C[i]['n'],o['u'],o['y'][0][:4] if o['y'] else None,o['y'][-1] if o['y'] else None,len(o['y']),'rev',[round(x/1e9,1) if x else x for x in o['rev'][-3:]],'ni',[round(x/1e9,1) if x else x for x in o['ni'][-3:]])
