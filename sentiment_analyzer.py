import nltk
try:
    from nltk.sentiment.vader import SentimentIntensityAnalyzer
except LookupError:
    nltk.download('vader_lexicon')
    from nltk.sentiment.vader import SentimentIntensityAnalyzer

class SentimentAnalyzer:
    def __init__(self):
        self.sid = SentimentIntensityAnalyzer()

    def get_statement_sentiment(self, text):
        """Analyzes sentiment for a single piece of text."""
        scores = self.sid.polarity_scores(text)
        if scores['compound'] >= 0.05:
            return "Positive"
        elif scores['compound'] <= -0.05:
            return "Negative"
        else:
            return "Neutral"

    def get_conversation_sentiment(self, user_messages):
        """Analyzes sentiment for the entire conversation."""
        if not user_messages:
            return "Neutral – No input received"
            
        total_compound_score = sum(self.sid.polarity_scores(msg)['compound'] for msg in user_messages)
        avg_compound_score = total_compound_score / len(user_messages)

        if avg_compound_score >= 0.2:
            return f"Positive – general satisfaction (Score: {avg_compound_score:.2f})"
        elif avg_compound_score <= -0.2:
            return f"Negative – general dissatisfaction (Score: {avg_compound_score:.2f})"
        else:
            return f"Neutral – inconclusive or balanced (Score: {avg_compound_score:.2f})"