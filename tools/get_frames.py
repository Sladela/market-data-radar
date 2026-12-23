import subprocess,json,os,time,datetime
NOW=datetime.date.today().year
os.makedirs('raw',exist_ok=True); os.chdir('raw')
T={'rev1':['us-gaap/RevenueFromContractWithCustomerExcludingAssessedTax'],'rev2':['us-gaap/Revenues'],'rev3':['us-gaap/SalesRevenueNet'],'rev4':['us-gaap/RevenueFromContractWithCustomerIncludingAssessedTax'],'rev5':['us-gaap/RevenuesNetOfInterestExpense'],'ni':['us-gaap/NetIncomeLoss'],'ni2':['us-gaap/ProfitLoss'],'opinc':['us-gaap/OperatingIncomeLoss'],'cfo':['us-gaap/NetCashProvidedByUsedInOperatingActivities'],'rd':['us-gaap/ResearchAndDevelopmentExpense'],'irev':['ifrs-full/Revenue'],'ini':['ifrs-full/ProfitLoss']}
P={'assets':'us-gaap/Assets','eq':'us-gaap/StockholdersEquity','iassets':'ifrs-full/Assets','ieq':'ifrs-full/Equity'}
def g(o,u):
    # old years do not change: only the last two years are downloaded again
    if os.path.exists(o) and int(o[-9:-5])<NOW-2: return
    t=o+'.new'; subprocess.run(['curl','-s','-m','90','-A','Market Data Radar open data project, contact on the issues page of Sladela market-data-radar','--compressed','-o',t,u]); time.sleep(.15)
    try: json.load(open(t)); os.replace(t,o)
    except Exception: os.path.exists(t) and os.remove(t); print('no',o)
os.makedirs('sec',exist_ok=True)
CU=['USD']
for y in range(NOW-7,NOW):
    for k,v in T.items(): g(f'sec/{k}_{y}.json',f'https://data.sec.gov/api/xbrl/frames/{v[0]}/USD/CY{y}.json')
    for k,v in P.items(): g(f'sec/{k}_{y}.json',f'https://data.sec.gov/api/xbrl/frames/{v}/USD/CY{y}Q4I.json')
