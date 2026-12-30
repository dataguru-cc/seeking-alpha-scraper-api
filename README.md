# Seeking Alpha Scraper API

Scrape Seeking Alpha with a JSON API. This repo has working Python examples for DataGuru's Seeking Alpha scraper APIs: Seeking Alpha Market News, Seeking Alpha Stock Ideas and Seeking Alpha Technical & Fundamental Analysis.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Seeking Alpha APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Seeking Alpha Market News](#seeking-alpha-market-news) | Scrape breaking market and stock news from Seeking Alpha including headline, tickers, publish timestamp, comments count, and URL. | $0.0008 | [https://dataguru.cc/apis/seekingalpha-market-news/](https://dataguru.cc/apis/seekingalpha-market-news/) |
| [Seeking Alpha Stock Ideas](#seeking-alpha-stock-ideas) | Scrape stock ideas and investment strategies from Seeking Alpha including title, author, ticker, stance, summary, date, and URL. | $0.0008 | [https://dataguru.cc/apis/seekingalpha-stock-ideas/](https://dataguru.cc/apis/seekingalpha-stock-ideas/) |
| [Seeking Alpha Technical & Fundamental Analysis](#seeking-alpha-technical-fundamental-analysis) | Scrape technical indicator summaries, author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels from Seeking Alpha. | $0.0011 | [https://dataguru.cc/apis/seekingalpha-analysis/](https://dataguru.cc/apis/seekingalpha-analysis/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/seeking-alpha-scraper-api.git
cd seeking-alpha-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py seekingalpha-market-news
```

## Examples

Every example covers all 3 Seeking Alpha APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O seeking-alpha.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Seeking Alpha Market News

Scrape breaking market and stock news from Seeking Alpha including headline, tickers, publish timestamp, comments count, and URL.

- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/market-news`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/seekingalpha-market-news/
- Documentation: https://dataguru.cc/documentation/seekingalpha-market-news/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | no | Market news directory, category slug (e.g. top-news, technology, energy, crypto), or news URL Default: `https://seekingalpha.com/market-news`. |

**Response fields:** `title`, `url`, `tickers`, `publication_date`, `comments_count`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/seekingalpha/market-news" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "market_news": [
    {
      "title": "CNH Industrial upgraded at BofA as farm equipment recovery takes shape",
      "url": "https://seekingalpha.com/news/4682517-cnh-industrial-upgraded-at-bofa-as-farm-equipment-recovery-takes-shape",
      "tickers": [
        "CNH"
      ],
      "publication_date": "2026-12-15T08:08:50-05:00",
      "comments_count": 0
    },
    {
      "title": "Goldman Sachs set to lead rivals in US equity capital markets in 2026 - report",
      "url": "https://seekingalpha.com/news/4682507-goldman-sachs-set-to-lead-rivals-in-us-equity-capital-markets-in-2026-report",
      "tickers": [
        "GS"
      ],
      "publication_date": "2026-12-15T08:08:04-05:00",
      "comments_count": 0
    },
    {
      "title": "eBay integrates Depop as it looks to reach younger consumers",
      "url": "https://seekingalpha.com/news/4682516-ebay-integrates-depop-as-it-looks-to-reach-younger-consumers",
      "tickers": [
        "EBAY"
      ],
      "publication_date": "2026-12-15T08:07:49-05:00",
      "comments_count": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Seeking Alpha Market News",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Seeking Alpha Stock Ideas

Scrape stock ideas and investment strategies from Seeking Alpha including title, author, ticker, stance, summary, date, and URL.

- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/stock-ideas`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/seekingalpha-stock-ideas/
- Documentation: https://dataguru.cc/documentation/seekingalpha-stock-ideas/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | no | Seeking Alpha stock ideas URL or ticker symbol Default: `https://seekingalpha.com/stock-ideas`. |

**Response fields:** `title`, `author`, `ticker`, `stance`, `summary`, `url`, `publication_date`, `comments_count`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/seekingalpha/stock-ideas" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "stock_ideas": [
    {
      "title": "Mosaic: A Brutal Downcycle Is Creating A Long-Term Buying Opportunity",
      "author": "IWA Research",
      "ticker": "MOS",
      "stance": "Bullish",
      "summary": "",
      "url": "https://seekingalpha.com/article/4977911-mosaic-a-brutal-downcycle-is-creating-a-long-term-buying-opportunity#source=section%3Aanalysis%7Csection_asset%3Aheadline%7Curl_first_level%3Astock-ideas",
      "publication_date": "2026-12-15T07:59:51-05:00",
      "comments_count": 0
    },
    {
      "title": "If I Could Only Own 5 Stocks, I'd Buy These",
      "author": "Leo Nelissen",
      "ticker": "TDG",
      "stance": "Bullish",
      "summary": "",
      "url": "https://seekingalpha.com/article/4977525-if-i-could-only-own-5-stocks-id-buy-these#source=section%3Aanalysis%7Csection_asset%3Aheadline%7Curl_first_level%3Astock-ideas",
      "publication_date": "2026-12-15T07:30:00-05:00",
      "comments_count": 0
    },
    {
      "title": "Rio Tinto Is Preparing For Life Beyond Iron Ore (Upgrade)",
      "author": "Kenio Fontes",
      "ticker": "RIO",
      "stance": "Bullish",
      "summary": "",
      "url": "https://seekingalpha.com/article/4977897-rio-tinto-is-preparing-for-life-beyond-iron-ore-upgrade#source=section%3Aanalysis%7Csection_asset%3Aheadline%7Curl_first_level%3Astock-ideas",
      "publication_date": "2026-12-15T07:30:00-05:00",
      "comments_count": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Seeking Alpha Stock Ideas",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Seeking Alpha Technical & Fundamental Analysis

Scrape technical indicator summaries, author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels from Seeking Alpha.

- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/analysis`
- Price: $0.0011 per successful request ($1.10 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/seekingalpha-analysis/
- Documentation: https://dataguru.cc/documentation/seekingalpha-analysis/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Seeking Alpha quote/analysis URL, e.g. AAPL |

**Response fields:** `technical_indicator_summaries`, `author_opinions`, `bull_vs_bear_arguments`, `earnings_call_transcripts`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/seekingalpha/analysis" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "AAPL"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "technical_and_fundamental_analysis": {
    "technical_indicator_summaries": {
      "rsi": "Neutral",
      "macd": "Buy",
      "moving_averages": "Buy"
    },
    "author_opinions": [
      {
        "author": "Tangerine Tan Capital",
        "stance": "Bullish",
        "summary": "Apple: Rented AI, Hidden Costs, And A Premium Valuation (Rating Downgrade)"
      },
      {
        "author": "Delta Analyst",
        "stance": "Bullish",
        "summary": "Apple: The $599 Million Test For Preserving Services Margins"
      }
    ],
    "bull_vs_bear_arguments": {
      "bull": [],
      "bear": []
    },
    "earnings_call_transcripts": []
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Seeking Alpha Technical & Fundamental Analysis",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
