import yfinance as yf
import numpy as np
from sklearn.linear_model import LinearRegression


def get_stock_data(stock_symbol, period="1y"):
    data = yf.download(stock_symbol, period=period)
    data = data[['Close']]
    data.dropna(inplace=True)
    return data


def train_and_predict(stock_symbol):
    data = get_stock_data(stock_symbol)

    # ❌ No data downloaded
    if data.empty or len(data) < 2:
        raise ValueError("Not enough stock data to make prediction")

    # Create target
    data['Prediction'] = data['Close'].shift(-1)
    data.dropna(inplace=True)

    # ❌ After shift data vanished
    if data.empty:
        raise ValueError("Stock data too small after processing")

    X = data[['Close']].values
    y = data['Prediction'].values

    model = LinearRegression()
    model.fit(X, y)

    last_price = np.array(data['Close'].iloc[-1]).reshape(1, -1)
    predicted_price = model.predict(last_price)

    return round(predicted_price[0], 2), data
