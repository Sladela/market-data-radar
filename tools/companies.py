# name | country | sector | TradingView symbol | SEC ticker or - | words in the headline (;) | * = the word is also a normal word
RAW='''Apple|United States|Technology|NASDAQ:AAPL|AAPL|Apple*
Microsoft|United States|Technology|NASDAQ:MSFT|MSFT|Microsoft
NVIDIA|United States|Technology|NASDAQ:NVDA|NVDA|Nvidia
Alphabet (Google)|United States|Technology|NASDAQ:GOOGL|GOOGL|Alphabet*;Google
Amazon|United States|Retail|NASDAQ:AMZN|AMZN|Amazon*
Meta Platforms|United States|Technology|NASDAQ:META|META|Meta*;Facebook
Tesla|United States|Vehicles|NASDAQ:TSLA|TSLA|Tesla
Broadcom|United States|Technology|NASDAQ:AVGO|AVGO|Broadcom
Berkshire Hathaway|United States|Finance|NYSE:BRK.B|BRK-B|Berkshire Hathaway
JPMorgan Chase|United States|Finance|NYSE:JPM|JPM|JPMorgan;JP Morgan
Eli Lilly|United States|Health|NYSE:LLY|LLY|Eli Lilly;Lilly*
Walmart|United States|Retail|NASDAQ:WMT|WMT|Walmart
Visa|United States|Finance|NYSE:V|V|Visa*
Mastercard|United States|Finance|NYSE:MA|MA|Mastercard
Exxon Mobil|United States|Energy|NYSE:XOM|XOM|Exxon;ExxonMobil
Chevron|United States|Energy|NYSE:CVX|CVX|Chevron
Costco|United States|Retail|NASDAQ:COST|COST|Costco
Netflix|United States|Media|NASDAQ:NFLX|NFLX|Netflix
Oracle|United States|Technology|NYSE:ORCL|ORCL|Oracle*
Johnson & Johnson|United States|Health|NYSE:JNJ|JNJ|Johnson & Johnson;J&J
Procter & Gamble|United States|Consumer goods|NYSE:PG|PG|Procter & Gamble;P&G
Coca-Cola|United States|Food and drink|NYSE:KO|KO|Coca-Cola
PepsiCo|United States|Food and drink|NASDAQ:PEP|PEP|PepsiCo
McDonald's|United States|Food and drink|NYSE:MCD|MCD|McDonald's;McDonald’s
Starbucks|United States|Food and drink|NASDAQ:SBUX|SBUX|Starbucks
Nike|United States|Consumer goods|NYSE:NKE|NKE|Nike
Disney|United States|Media|NYSE:DIS|DIS|Disney
Boeing|United States|Industry|NYSE:BA|BA|Boeing
Lockheed Martin|United States|Industry|NYSE:LMT|LMT|Lockheed Martin;Lockheed
General Motors|United States|Vehicles|NASDAQ:GM|GM|General Motors;GM*
Ford|United States|Vehicles|NYSE:F|F|Ford*
Caterpillar|United States|Industry|NYSE:CAT|CAT|Caterpillar*
Deere|United States|Industry|NYSE:DE|DE|John Deere;Deere
Cummins|United States|Industry|NYSE:CMI|CMI|Cummins*
PACCAR|United States|Vehicles|NASDAQ:PCAR|PCAR|Paccar
Intel|United States|Technology|NASDAQ:INTC|INTC|Intel*
AMD|United States|Technology|NASDAQ:AMD|AMD|AMD
Qualcomm|United States|Technology|NASDAQ:QCOM|QCOM|Qualcomm
Micron|United States|Technology|NASDAQ:MU|MU|Micron
IBM|United States|Technology|NYSE:IBM|IBM|IBM
Cisco|United States|Technology|NASDAQ:CSCO|CSCO|Cisco
Salesforce|United States|Technology|NYSE:CRM|CRM|Salesforce
Adobe|United States|Technology|NASDAQ:ADBE|ADBE|Adobe*
Palantir|United States|Technology|NASDAQ:PLTR|PLTR|Palantir
CoreWeave|United States|Technology|NASDAQ:CRWV|CRWV|CoreWeave
Uber|United States|Transport|NYSE:UBER|UBER|Uber
Airbnb|United States|Travel|NASDAQ:ABNB|ABNB|Airbnb
Booking Holdings|United States|Travel|NASDAQ:BKNG|BKNG|Booking Holdings;Booking.com
PayPal|United States|Finance|NASDAQ:PYPL|PYPL|PayPal
Coinbase|United States|Finance|NASDAQ:COIN|COIN|Coinbase
Goldman Sachs|United States|Finance|NYSE:GS|GS|Goldman Sachs;Goldman
Morgan Stanley|United States|Finance|NYSE:MS|MS|Morgan Stanley
Bank of America|United States|Finance|NYSE:BAC|BAC|Bank of America
Citigroup|United States|Finance|NYSE:C|C|Citigroup
Wells Fargo|United States|Finance|NYSE:WFC|WFC|Wells Fargo
BlackRock|United States|Finance|NYSE:BLK|BLK|BlackRock
Pfizer|United States|Health|NYSE:PFE|PFE|Pfizer
Moderna|United States|Health|NASDAQ:MRNA|MRNA|Moderna
Merck & Co.|United States|Health|NYSE:MRK|MRK|Merck
UnitedHealth|United States|Health|NYSE:UNH|UNH|UnitedHealth
CVS Health|United States|Health|NYSE:CVS|CVS|CVS
Home Depot|United States|Retail|NYSE:HD|HD|Home Depot
Target|United States|Retail|NYSE:TGT|TGT|Target Corp;Target stores;Target store
AT&T|United States|Telecom|NYSE:T|T|AT&T
Verizon|United States|Telecom|NYSE:VZ|VZ|Verizon
Comcast|United States|Media|NASDAQ:CMCSA|CMCSA|Comcast
Warner Bros. Discovery|United States|Media|NASDAQ:WBD|WBD|Warner Bros. Discovery;Warner Bros Discovery;Warner Bros
Delta Air Lines|United States|Transport|NYSE:DAL|DAL|Delta Air Lines;Delta Airlines
United Airlines|United States|Transport|NASDAQ:UAL|UAL|United Airlines
FedEx|United States|Transport|NYSE:FDX|FDX|FedEx
UPS|United States|Transport|NYSE:UPS|UPS|UPS*
General Electric (GE Aerospace)|United States|Industry|NYSE:GE|GE|GE Aerospace;General Electric
3M|United States|Industry|NYSE:MMM|MMM|3M
Honeywell|United States|Industry|NASDAQ:HON|HON|Honeywell
Rivian|United States|Vehicles|NASDAQ:RIVN|RIVN|Rivian
Nebius|Netherlands|Technology|NASDAQ:NBIS|NBIS|Nebius
ASML|Netherlands|Technology|NASDAQ:ASML|ASML|ASML
Shell|United Kingdom|Energy|NYSE:SHEL|SHEL|Shell*
BP|United Kingdom|Energy|NYSE:BP|BP|BP*
HSBC|United Kingdom|Finance|NYSE:HSBC|HSBC|HSBC
Barclays|United Kingdom|Finance|NYSE:BCS|BCS|Barclays
AstraZeneca|United Kingdom|Health|NYSE:AZN|AZN|AstraZeneca
GSK|United Kingdom|Health|NYSE:GSK|GSK|GSK
Unilever|United Kingdom|Consumer goods|NYSE:UL|UL|Unilever
Rio Tinto|United Kingdom|Materials|NYSE:RIO|RIO|Rio Tinto
Rolls-Royce|United Kingdom|Industry|OTC:RYCEY|-|Rolls-Royce;Rolls Royce
Vodafone|United Kingdom|Telecom|NASDAQ:VOD|VOD|Vodafone
Tesco|United Kingdom|Retail|OTC:TSCDY|-|Tesco
SAP|Germany|Technology|XETR:SAP|SAP|SAP*
Siemens|Germany|Industry|XETR:SIE|-|Siemens
Volkswagen|Germany|Vehicles|XETR:VOW3|-|Volkswagen;VW
Mercedes-Benz|Germany|Vehicles|XETR:MBG|-|Mercedes-Benz;Mercedes
BMW|Germany|Vehicles|XETR:BMW|-|BMW
Daimler Truck|Germany|Vehicles|XETR:DTG|-|Daimler Truck
Allianz|Germany|Finance|XETR:ALV|-|Allianz
Deutsche Bank|Germany|Finance|XETR:DBK|DB|Deutsche Bank
Bayer|Germany|Health|XETR:BAYN|-|Bayer*
BASF|Germany|Materials|XETR:BAS|-|BASF
Adidas|Germany|Consumer goods|XETR:ADS|-|Adidas
Continental|Germany|Vehicles|XETR:CON|-|Continental AG;Continental Tyres;Continental Tires
Lufthansa|Germany|Transport|XETR:LHA|-|Lufthansa
Rheinmetall|Germany|Industry|XETR:RHM|-|Rheinmetall
LVMH|France|Consumer goods|EURONEXT:MC|-|LVMH;Louis Vuitton
L'Oréal|France|Consumer goods|EURONEXT:OR|-|L'Oreal;L'Oréal;L’Oréal
TotalEnergies|France|Energy|EURONEXT:TTE|TTE|TotalEnergies
Airbus|France|Industry|EURONEXT:AIR|-|Airbus
Sanofi|France|Health|EURONEXT:SAN|SNY|Sanofi
BNP Paribas|France|Finance|EURONEXT:BNP|-|BNP Paribas
Renault|France|Vehicles|EURONEXT:RNO|-|Renault
Stellantis|Netherlands|Vehicles|MIL:STLAM|STLA|Stellantis
Ferrari|Italy|Vehicles|MIL:RACE|RACE|Ferrari
Eni|Italy|Energy|MIL:ENI|E|Eni*
Enel|Italy|Energy|MIL:ENEL|-|Enel
UniCredit|Italy|Finance|MIL:UCG|-|UniCredit
Inditex (Zara)|Spain|Retail|BME:ITX|-|Inditex;Zara*
Banco Santander|Spain|Finance|BME:SAN|SAN|Santander*
BBVA|Spain|Finance|BME:BBVA|BBVA|BBVA
CaixaBank|Spain|Finance|BME:CABK|-|CaixaBank
Iberdrola|Spain|Energy|BME:IBE|-|Iberdrola
Telefónica|Spain|Telecom|BME:TEF|TEF|Telefonica;Telefónica
Repsol|Spain|Energy|BME:REP|-|Repsol
IAG (Iberia, British Airways)|Spain|Transport|BME:IAG|-|British Airways;Iberia*
Nestlé|Switzerland|Food and drink|SIX:NESN|-|Nestle;Nestlé
Novartis|Switzerland|Health|SIX:NOVN|NVS|Novartis
Roche|Switzerland|Health|SIX:ROP|-|Roche
UBS|Switzerland|Finance|SIX:UBSG|UBS|UBS
Novo Nordisk|Denmark|Health|OMXCOP:NOVO_B|NVO|Novo Nordisk
Maersk|Denmark|Transport|OMXCOP:MAERSK_B|-|Maersk
Volvo|Sweden|Vehicles|OMXSTO:VOLV_B|-|Volvo
Ericsson|Sweden|Technology|OMXSTO:ERIC_B|ERIC|Ericsson
Spotify|Sweden|Media|NYSE:SPOT|SPOT|Spotify
Nokia|Finland|Technology|OMXHEX:NOKIA|NOK|Nokia
Equinor|Norway|Energy|OSL:EQNR|EQNR|Equinor
ING|Netherlands|Finance|EURONEXT:INGA|ING|ING Group;ING Bank
Philips|Netherlands|Health|EURONEXT:PHIA|PHG|Philips
Ryanair|Ireland|Transport|NASDAQ:RYAAY|RYAAY|Ryanair
Toyota|Japan|Vehicles|NYSE:TM|TM|Toyota
Honda|Japan|Vehicles|NYSE:HMC|HMC|Honda
Nissan|Japan|Vehicles|OTC:NSANY|-|Nissan
Sony|Japan|Technology|NYSE:SONY|SONY|Sony
Nintendo|Japan|Media|OTC:NTDOY|-|Nintendo
SoftBank|Japan|Finance|OTC:SFTBY|-|SoftBank
Mitsubishi UFJ|Japan|Finance|NYSE:MUFG|MUFG|Mitsubishi UFJ;MUFG
Samsung Electronics|Korea|Technology|FWB:SSUN|-|Samsung
SK Hynix|Korea|Technology|FWB:HY9H|-|SK Hynix
Hyundai Motor|Korea|Vehicles|OTC:HYMTF|-|Hyundai
TSMC|Taiwan|Technology|NYSE:TSM|TSM|TSMC;Taiwan Semiconductor
Foxconn (Hon Hai)|Taiwan|Technology|OTC:HNHPF|-|Foxconn;Hon Hai
Alibaba|China|Retail|NYSE:BABA|BABA|Alibaba
Tencent|China|Technology|OTC:TCEHY|-|Tencent
BYD|China|Vehicles|OTC:BYDDY|-|BYD
Xiaomi|China|Technology|OTC:XIACY|-|Xiaomi
Baidu|China|Technology|NASDAQ:BIDU|BIDU|Baidu
JD.com|China|Retail|NASDAQ:JD|JD|JD.com
PDD (Temu)|China|Retail|NASDAQ:PDD|PDD|PDD Holdings;Temu
NIO|China|Vehicles|NYSE:NIO|NIO|NIO
Reliance Industries|India|Energy|BSE:RELIANCE|-|Reliance Industries;Reliance Jio;Reliance Retail
Tata Consultancy Services|India|Technology|BSE:TCS|-|TCS;Tata Consultancy
Infosys|India|Technology|NYSE:INFY|INFY|Infosys
HDFC Bank|India|Finance|NYSE:HDB|HDB|HDFC Bank
Tata Motors|India|Vehicles|BSE:TMPV|-|Tata Motors
Adani Enterprises|India|Industry|BSE:ADANIENT|-|Adani
Saudi Aramco|Saudi Arabia|Energy|TADAWUL:2222|-|Aramco
BHP|Australia|Materials|ASX:BHP|BHP|BHP
Commonwealth Bank|Australia|Finance|ASX:CBA|-|Commonwealth Bank
Qantas|Australia|Transport|ASX:QAN|-|Qantas
Woolworths|Australia|Retail|ASX:WOW|-|Woolworths
Shopify|Canada|Technology|TSX:SHOP|SHOP|Shopify
Royal Bank of Canada|Canada|Finance|TSX:RY|RY|Royal Bank of Canada;RBC*
Air Canada|Canada|Transport|TSX:AC|-|Air Canada
Petrobras|Brazil|Energy|NYSE:PBR|PBR|Petrobras
Vale|Brazil|Materials|NYSE:VALE|VALE|Vale SA;Vale S.A
Nu Holdings (Nubank)|Brazil|Finance|NYSE:NU|NU|Nubank;Nu Holdings
MercadoLibre|Argentina|Retail|NASDAQ:MELI|MELI|MercadoLibre;Mercado Libre
América Móvil|Mexico|Telecom|NYSE:AMX|AMX|America Movil;América Móvil
Naspers|South Africa|Technology|OTC:NPSNY|-|Naspers
MTN Group|South Africa|Telecom|OTC:MTNOY|-|MTN
Turkish Airlines|Türkiye|Transport|BIST:THYAO|-|Turkish Airlines
Koç Holding|Türkiye|Industry|BIST:KCHOL|-|Koc Holding;Koç Holding
AbbVie|United States|Health|NYSE:ABBV|ABBV|AbbVie
Thermo Fisher Scientific|United States|Health|NYSE:TMO|TMO|Thermo Fisher
Philip Morris International|United States|Consumer goods|NYSE:PM|PM|Philip Morris
American Express|United States|Finance|NYSE:AXP|AXP|American Express;Amex*
T-Mobile US|United States|Telecom|NASDAQ:TMUS|TMUS|T-Mobile
RTX (Raytheon)|United States|Industry|NYSE:RTX|RTX|RTX Corp;Raytheon;Pratt & Whitney
GE Vernova|United States|Energy|NYSE:GEV|GEV|GE Vernova
Applied Materials|United States|Technology|NASDAQ:AMAT|AMAT|Applied Materials
ServiceNow|United States|Technology|NYSE:NOW|NOW|ServiceNow
Union Pacific|United States|Transport|NYSE:UNP|UNP|Union Pacific
ICBC|China|Finance|OTC:IDCBY|-|Industrial and Commercial Bank of China;China's ICBC
China Construction Bank|China|Finance|OTC:CICHY|-|China Construction Bank
Hermès|France|Consumer goods|OTC:HESAY|-|Hermès;Hermes International
Schneider Electric|France|Industry|OTC:SBGSY|-|Schneider Electric
Air Liquide|France|Materials|OTC:AIQUY|-|Air Liquide
Deutsche Telekom|Germany|Telecom|OTC:DTEGY|-|Deutsche Telekom
ABB|Switzerland|Industry|OTC:ABBNY|-|ABB
Sumitomo Mitsui|Japan|Finance|NYSE:SMFG|SMFG|Sumitomo Mitsui;SMBC
Hitachi|Japan|Industry|OTC:HTHIY|-|Hitachi
AB InBev|Belgium|Food and drink|NYSE:BUD|BUD|AB InBev;Anheuser-Busch
ICICI Bank|India|Finance|NYSE:IBN|-|ICICI Bank
Toronto-Dominion Bank|Canada|Finance|TSX:TD|TD|Toronto-Dominion;TD Bank
'''
C=[]
for l in RAW.strip().split('\n'):
    n,c,s,tv,t,w=l.split('|'); C.append(dict(n=n,c=c,s=s,tv=tv,t=None if t=='-' else t,w=[(x.rstrip('*'),x.endswith('*')) for x in w.split(';')]))
