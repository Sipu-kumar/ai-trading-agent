import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


def search_stock_symbol(query):
    """Search Yahoo Finance for a stock symbol by company name using yfinance."""
    try:
        results = yf.Search(query, max_results=5)
        quotes = results.quotes

        if not quotes:
            return None

        # Show found matches
        print(f"\n  🔍 Search results for '{query}':")
        for i, q in enumerate(quotes[:5]):
            symbol = q.get("symbol", "")
            name = q.get("shortname") or q.get("longname", "")
            exchange = q.get("exchDisp", "")
            print(f"     {i+1}. {symbol} — {name} ({exchange})")

        # Auto-pick the first result
        best = quotes[0]
        symbol = best.get("symbol", "")
        name = best.get("shortname") or best.get("longname", "")
        print(f"\n  ✅ Using: {symbol} ({name})")
        return symbol

    except Exception as e:
        print(f"  ⚠️ Search failed: {e}")
        return None


def resolve_stock_symbol(stock):
    """Resolve user input to a valid Yahoo Finance symbol."""
    stock = stock.strip()

    # If it looks like a ticker already (e.g., TCS.NS, AAPL), use directly
    if "." in stock and " " not in stock:
        return stock.upper()

    # If it's a single word with no spaces, try as ticker first
    if " " not in stock:
        symbol = stock.upper()
        try:
            test = yf.download(symbol, period="5d", progress=False)
            if not test.empty:
                print(f"  ✅ Found: {symbol}")
                return symbol
        except Exception:
            pass

        # Try with .NS suffix (Indian stocks)
        symbol_ns = symbol + ".NS"
        try:
            test = yf.download(symbol_ns, period="5d", progress=False)
            if not test.empty:
                print(f"  ✅ Found: {symbol_ns}")
                return symbol_ns
        except Exception:
            pass

    # For multi-word input or failed single-word, search Yahoo Finance
    print(f"  🔎 Searching for '{stock}'...")
    found = search_stock_symbol(stock)
    if found:
        return found

    # Last resort fallback
    return stock.upper().replace(" ", "") + ".NS"


def trading_decision(stock, start_date, end_date):
    try:
        # Auto-resolve stock symbol
        symbol = resolve_stock_symbol(stock)

        # Fetch stock data
        print(f"  📥 Fetching data for {symbol}...")
        data = yf.download(symbol, start=start_date, end=end_date, progress=False)

        if data.empty:
            return f"❌ No data found for '{symbol}'. Try using the exact ticker symbol."

        # Get close prices — handle multi-level columns from yfinance
        close = data['Close']
        if isinstance(close, pd.DataFrame):
            close = close.iloc[:, 0]  # Flatten to Series

        # Drop NaN values (weekends/holidays)
        close = close.dropna()

        if close.empty:
            return f"❌ No valid trading data found for '{symbol}' in this date range."

        # Calculate average price
        avg_price = float(close.mean())

        # Current price (last value)
        current_price = float(close.iloc[-1])

        # Decision logic
        if current_price > avg_price:
            decision = "📈 BUY"
        elif current_price < avg_price:
            decision = "📉 SELL"
        else:
            decision = "⏸️ HOLD"

        # Plot graph
        plt.figure(figsize=(10, 5))
        plt.plot(close, label="Close Price")
        plt.axhline(avg_price, color='red', linestyle='--', label="Average Price")
        plt.title(f"{symbol} Price Chart")
        plt.legend()
        plt.show()

        result = f"""
  Stock: {symbol}
  Current Price: {round(current_price, 2)}
  Average Price: {round(avg_price, 2)}

  Decision: {decision}
"""

        return result

    except Exception as e:
        return f"Error: {str(e)}"
