# Market Data Radar

**Market news, events, the economy of 72 countries, the 200 largest companies of the world and the ways to invest.** Free, open data in one place.

**[Open the website](https://sladela.github.io/market-data-radar/)**

![Page of one country: people, economy, results and companies](preview.png)

## What you can do

- Read the news of the day by topic.
- See what comes next: central banks, economic reports, results and closed days. After the day, the result stays.
- Search a country and see everything about it: people, economy, interest rate, results, events, companies, news and stock market.
- Follow the 200 largest companies in order of value since 1 January 2027. The ones that leave the list stay at the end.
- Compare 17 ways to invest by risk, and find the official register of your country.
- See the share prices of each country month by month, some since the 1950s. Choose own currency, after inflation, or US dollars.
- Compare up to five markets.
- Open 200 large companies: price now, sales and profit, headlines and the tone of the news.
- See a company calendar: official notices, when the next results may come, and days when the exchanges close.
- See ten companies with the best accounts, why they are there and what can go wrong. It is not advice.
- Read every word explained with an example.
- Filter more than 3,000 companies on the US stock exchanges by growth and profit.
- Look at the US market since 1871.
- Read what 17 economic reports mean in simple words, what is expected and what often happens to prices.

![Page of one company](preview-company.png)

## Sources

| Data | Source |
|---|---|
| Share prices by country | [OECD](https://data-explorer.oecd.org/) and [World Bank, Global Economic Monitor](https://datacatalog.worldbank.org/search/dataset/0037798), both CC BY 4.0 |
| Inflation and exchange rates | [Bank for International Settlements](https://data.bis.org/) and World Bank |
| Size of the markets | [World Bank](https://data.worldbank.org/), CC BY 4.0 |
| US market since 1871 | Robert Shiller, through [DataHub](https://github.com/datasets/s-and-p-500) |
| Company accounts | [US Securities and Exchange Commission](https://www.sec.gov/edgar) |
| Company calendar | [SEC](https://www.sec.gov/edgar) notices. Expected dates calculated here. Exchange days: [NYSE](https://www.nyse.com/trade/hours-calendars) and [Euronext](https://live.euronext.com/en/resources/trading-hours-holidays) |
| People, economy and interest rates | [World Bank](https://data.worldbank.org/), CC BY 4.0, and [BIS](https://data.bis.org/topics/CBPOL) |
| The 200 largest companies | Values from [CompaniesMarketCap](https://companiesmarketcap.com/) |
| News | [The GDELT Project](https://www.gdeltproject.org/): headline and link only |
| Economic reports, last numbers and dates | BLS, BEA, Federal Reserve, US Treasury, Eurostat and ECB. Inflation forecasts: [Federal Reserve Bank of Cleveland](https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting) |
| Prices now | [TradingView](https://www.tradingview.com/) charts |

## How it updates

A program runs every hour on GitHub. It reads the news, and on Mondays also the market history and the company accounts. It updates the economic reports twice a day, the 200 largest companies every day, and the Top 10 every week. If the new data looks wrong, the site keeps the old data. The code is in [`tools`](tools).

## Good to know

- This is information, not investment advice.
- Prices do not include dividends, except on the page "Since 1871".
- A computer measures the tone of the news, so it can be wrong.

Found a mistake? [Open an issue](https://github.com/Sladela/market-data-radar/issues).

## License

The code is [MIT](LICENSE). The data keeps the license of each source.
