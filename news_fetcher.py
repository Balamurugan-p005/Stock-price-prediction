import requests

API_KEY = "a92160a616174187aabf104e6021e03b"

def get_stock_news(company):
    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={company}&language=en&sortBy=publishedAt&apiKey={API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    articles = data.get("articles", [])
    news = [article["title"] for article in articles[:10]]

    return news
