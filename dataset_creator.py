import yfinance as yf

stock = input("enter the stock symbol:")
data = yf.download(stock, period="5y")
data = data.dropna()
data.to_csv("dataset.csv")

print("Dataset created successfully")
