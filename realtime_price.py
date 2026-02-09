import yfinance as yf

def get_live_price(stock_symbol):
    data = yf.download(stock_symbol, period="1d", interval="1m")
    data.dropna(inplace=True)

    if data.empty:
        return "N/A"

    return float(data['Close'].iloc[-1])

