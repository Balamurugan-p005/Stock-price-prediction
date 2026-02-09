from flask import Flask, render_template, request
from prediction import train_and_predict, get_stock_data
from realtime_price import get_live_price
from sentiment import analyze_sentiment
from news_fetcher import get_stock_news
import json

app = Flask(__name__)

# ----------------------------------------
# AI Recommendation Logic
# ----------------------------------------
def ai_stock_recommendation(predicted_price, live_price):
    predicted_price = float(predicted_price)
    live_price = float(live_price)

    growth = ((predicted_price - live_price) / live_price) * 100

    if growth >= 6:
        return "STRONG BUY", round(growth, 2)
    elif growth >= 3:
        return "BUY", round(growth, 2)
    elif growth >= 0:
        return "HOLD", round(growth, 2)
    else:
        return "AVOID", round(growth, 2)


# ----------------------------------------
# Routes
# ----------------------------------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    stock = request.form['stock']      # e.g. TCS.NS, AAPL
    company = stock.split('.')[0]

    # -----------------------------
    # Prediction (safe handling)
    # -----------------------------
    try:
        predicted_price, data = train_and_predict(stock)
    except Exception as e:
        return render_template(
            "result.html",
            stock=stock,
            live_price="N/A",
            predicted_price="N/A",
            sentiment="N/A",
            recommendation="NOT AVAILABLE",
            growth="N/A",
            news=[str(e)],
            dates=json.dumps([]),
            prices=json.dumps([])
        )

    # -----------------------------
    # Live price
    # -----------------------------
    try:
        live_price = get_live_price(stock)
    except:
        live_price = predicted_price

    # -----------------------------
    # News + Sentiment
    # -----------------------------
    news = get_stock_news(company)
    if not news:
        news = ["Market shows mixed response"]

    sentiment = analyze_sentiment(news)

    # -----------------------------
    # AI Recommendation
    # -----------------------------
    ai_reco, growth = ai_stock_recommendation(predicted_price, live_price)

    if sentiment == "Negative":
        final_recommendation = "SELL"
    else:
        final_recommendation = ai_reco

    # -----------------------------
    # Chart Data
    # -----------------------------
    stock_data = get_stock_data(stock)

    dates = stock_data.index.strftime('%Y-%m-%d').tolist()
    prices = stock_data['Close'].values.flatten().tolist()

    # -----------------------------
    # Render result
    # -----------------------------
    return render_template(
        "result.html",
        stock=stock,
        live_price=live_price,
        predicted_price=predicted_price,
        sentiment=sentiment,
        recommendation=final_recommendation,
        growth=growth,
        news=news,
        dates=json.dumps(dates),
        prices=json.dumps(prices)
    )

# ----------------------------------------
# Run App
# ----------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
