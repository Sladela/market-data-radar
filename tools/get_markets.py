"""Download the market history. A source that fails keeps its old file."""
import subprocess,os,shutil,gzip
os.makedirs('raw',exist_ok=True); UA='Market Data Radar open data project, contact on the issues page of Sladela market-data-radar'
def get(o,u,least):
    t=f'raw/{o}.new'; subprocess.run(['curl','-sL','--compressed','--retry','3','-m','300','-A',UA,'-o',t,u])
    if os.path.exists(t) and os.path.getsize(t)>=least: os.replace(t,f'raw/{o}'); print('ok',o)
    else: print('KEPT OLD FILE',o)
get('oecd.csv','https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,4.0/.M.SHARE.IX._Z._Z._Z._Z.N?format=csvfilewithlabels',5e6)
get('cpi.csv','https://stats.bis.org/api/v2/data/dataflow/BIS/WS_LONG_CPI/1.0/M..628?format=csv',1e6)
get('fx.csv','https://stats.bis.org/api/v2/data/dataflow/BIS/WS_XRU/1.0/M...A?format=csv',1e7)
get('sp.csv','https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv',1e5)
# list of codes of US companies: a copy is kept here, because the SEC asks for a contact email to download it
shutil.copy('company_codes.json','raw/tick.json')
for i in('CM.MKT.LCAP.CD','CM.MKT.LDOM.NO','CM.MKT.LCAP.GD.ZS'): get(f'wb_{i}.json',f'https://api.worldbank.org/v2/country/all/indicator/{i}?format=json&per_page=20000',1e6)
for n,i in(('DSTKMKTXN','DSTKMKTXN'),('cpi','CPTOTSAXN')):
    for p in range(1,5): get(f'gem_{n}_{p}.json',f'https://api.worldbank.org/v2/country/all/indicator/{i}?source=15&format=json&per_page=32000&page={p}&date=1987M01:2030M12',1e3)
# reserve copies, for the days when the BIS does not answer
for o in('cpi.csv','fx.csv'):
    if not os.path.exists(f'raw/{o}'): open(f'raw/{o}','wb').write(gzip.open(f'seed/{o}.gz').read()); print('used the reserve copy of',o)
