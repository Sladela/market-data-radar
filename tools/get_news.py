"""Read the GDELT news files of the last days and keep the headlines that name a company of the list."""
import sys,io,re,json,zipfile,html,subprocess,datetime as D,os
from multiprocessing import Pool
from companies import C
from relevance import macro
pat=[(i,re.compile(r"(?<![\w-])"+re.escape(w)+r"(?![\w-])"),amb) for i,c in enumerate(C) for w,amb in c['w']]
BAD=re.compile(r"for sale|\b(Doug|Harrison|Gerald|Betty|Rob|Tom|Jack|Christine|Trent|Henry|Michael|Mike|Tennessee Ernie|Tony|Willa|Faith|Ben|Dan|Sam|Jon|Paul) Ford|Ford (govt|government|Nation|family feud)|Premier Ford|amazon (rain ?forest|basin|jungle|river|deforestation|tribe)|santander (province|department|open)|Bayer Leverkusen|Bayern|Tim Apple|Apple (orchard|pie|cider|picking|valley|farm|tree)|Nick Ferrari|Hollyoaks|sexual|murder",re.I)
big=re.compile('|'.join(sorted({re.escape(w) for c in C for w,_ in c['w']},key=len,reverse=True)))
FIN=re.compile(r"\b(shares?|stocks?|inc|corp|ceo|cfo|profits?|earnings|revenue|quarter(ly)?|billion|million|investors?|dividend|buyback|deal|acqui\w+|merger|lawsuit|sues?|antitrust|recall\w*|layoffs?|cuts? jobs|chips?|ai|iphone|ipad|macbook|smart glasses|instagram|whatsapp|aws|prime day|warehouse|suv|truck|f-150|evs?|refinery|oil|lng|analysts?|rating|price target|nasdaq|nyse|market cap|data cent\w+|software|cloud|credit cards?|payments?|bank|drivers?|delivery|plant|factory|workers|union|strike|drug|engine|flights?|airline)\b",re.I)
TH=re.compile(rb'x')
def one(ts):
    o=f'raw/news_v2/{ts}.json'; e=f'raw/econ/{ts}.json'
    # the news about markets and the economy are kept for 15 days
    new=D.datetime.strptime(ts,'%Y%m%d%H%M%S')>D.datetime.now(D.timezone.utc).replace(tzinfo=None)-D.timedelta(days=15)
    if os.path.exists(o) and (os.path.exists(e) or not new): return 0
    r=subprocess.run(['curl','-sL','--retry','2','-m','90',f'https://data.gdeltproject.org/gdeltv2/{ts}.gkg.csv.zip'],capture_output=True).stdout; R=[]; Q=[]
    try: z=zipfile.ZipFile(io.BytesIO(r)); t=z.read(z.namelist()[0]).decode('utf8','ignore')
    except Exception: return -1
    n=0
    for l in t.split('\n'):
        c=l.split('\t')
        if len(c)<27: continue
        n+=1; m=re.search('<PAGE_TITLE>(.*?)</PAGE_TITLE>',c[26])
        if not m: continue
        T=html.unescape(html.unescape(m[1])).strip()
        if macro(T): Q.append([ts,T[:220],c[4],c[3],round(float(c[15].split(',')[0]),2)])
        if BAD.search(T) or not big.search(T): continue
        hit=set()
        for i,p,amb in pat:
            if i not in hit and p.search(T) and (not amb or FIN.search(T)): hit.add(i)
        if hit: R.append([ts,T[:220],c[4],c[3],round(float(c[15].split(',')[0]),2),sorted(hit)])
    json.dump([n,R],open(o,'w'),ensure_ascii=False)
    if new: json.dump(Q,open(e,'w'),ensure_ascii=False)
    return len(R)
if __name__=='__main__':
    days=int(sys.argv[1]); os.makedirs('raw/news_v2',exist_ok=True); os.makedirs('raw/econ',exist_ok=True); e=D.datetime.now(D.timezone.utc)-D.timedelta(minutes=30); e=e.replace(minute=e.minute//15*15,second=0,microsecond=0)
    L=[(e-D.timedelta(minutes=15*k)).strftime('%Y%m%d%H%M00') for k in range(days*96)]
    with Pool(4) as p: r=p.map(one,L,chunksize=4)
    print('files',len(r),'missing',r.count(-1),'headlines',sum(x for x in r if x>0))
