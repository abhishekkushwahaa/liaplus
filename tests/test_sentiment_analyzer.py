from sentiment_analyzer import SentimentAnalyzer

def test_sentiment_positive():
    analyzer = SentimentAnalyzer()
    assert analyzer.get_statement_sentiment("I love this!") == "Positive"

def test_sentiment_negative():
    analyzer = SentimentAnalyzer()
    assert analyzer.get_statement_sentiment("I hate this so much") == "Negative"

def test_sentiment_neutral():
    analyzer = SentimentAnalyzer()
    assert analyzer.get_statement_sentiment("This is a product.") == "Neutral"


def test_sentiment():
    analyzer = SentimentAnalyzer()
    msgs = ["I love it!", "This is great"]
    score = analyzer.get_conversation_sentiment(msgs)
    assert "Positive" in score
