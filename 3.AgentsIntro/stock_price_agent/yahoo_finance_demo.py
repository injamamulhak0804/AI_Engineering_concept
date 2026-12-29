import yfinance as yf
import json

def get_stock_price(ticker_symbol: str) -> str:
    """Fetch the latest available stock price using a ticker symbol."""
    try:
        stock = yf.Ticker(ticker_symbol.upper())

        # CHANGED: Use stock.info instead of deprecated stock.fast_info
        info = stock.info

        # CHANGED: Use regularMarketPrice to get the latest available price
        price = info.get("regularMarketPrice")
        currency = info.get("currency")

        if price is None:
            raise ValueError("Stock price not available")

        return json.dumps({
            "ticker": ticker_symbol.upper(),
            "price": price,
            "currency": currency
        })

    except Exception as e:
        return json.dumps({
            "error": f"Failed to fetch stock price: {e}"
        })

if __name__ == "__main__":
    print(get_stock_price("AAPL"))
