from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def analyze_sentiment(news_list):
    analyzer = SentimentIntensityAnalyzer()
    score = 0

    for news in news_list:
        score += analyzer.polarity_scores(news)['compound']

    avg = score / len(news_list)

    if avg > 0.05:
        return "Positive"
    elif avg < -0.05:
        return "Negative"
    else:
        return "Neutral"
