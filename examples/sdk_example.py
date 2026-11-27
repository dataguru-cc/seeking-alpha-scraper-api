"""Seeking Alpha scraper API: DataGuru Python SDK example.

Runs DataGuru's Seeking Alpha APIs and prints the JSON they return:
  - Seeking Alpha Market News: $0.0012 per successful request ($1.20 per 1,000)
  - Seeking Alpha Stock Ideas: $0.0012 per successful request ($1.20 per 1,000)
  - Seeking Alpha Technical & Fundamental Analysis: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py seekingalpha-market-news
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def seekingalpha_market_news(dg):
    """Seeking Alpha Market News: Scrape breaking market and stock news from Seeking Alpha including headline, tickers, publish timestamp, comments count, and URL."""
    return dg.call("seekingalpha-market-news")


def seekingalpha_stock_ideas(dg):
    """Seeking Alpha Stock Ideas: Scrape stock ideas and investment strategies from Seeking Alpha including title, author, ticker, stance, summary, date, and URL."""
    return dg.call("seekingalpha-stock-ideas")


def seekingalpha_analysis(dg):
    """Seeking Alpha Technical & Fundamental Analysis: Scrape technical indicator summaries, author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels from Seeking Alpha."""
    return dg.call(
        "seekingalpha-analysis",
        target="AAPL",
    )


EXAMPLES = {
    "seekingalpha-market-news": seekingalpha_market_news,
    "seekingalpha-stock-ideas": seekingalpha_stock_ideas,
    "seekingalpha-analysis": seekingalpha_analysis,
}
DEFAULT = ['seekingalpha-market-news', 'seekingalpha-stock-ideas', 'seekingalpha-analysis']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
