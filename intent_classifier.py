import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder

class IntentClassifier:
    def __init__(self):
        # Training examples for core intents
        self.training_data = [
            ("I need to know the status of my order.", "query_status"),
            ("Where is my package?", "query_status"),
            ("Please track order 9933.", "query_status"),
            ("I am unhappy with the service.", "make_complaint"),
            ("This is disappointing and frustrating.", "make_complaint"),
            ("Your agent was rude.", "make_complaint"),
            ("Hello, how are you?", "greeting"),
            ("Hi there.", "greeting"),
            ("Thank you, goodbye.", "farewell"),
            ("I am finished.", "farewell"),
        ]
        
        self.texts = [d[0] for d in self.training_data]
        self.labels = [d[1] for d in self.training_data]
        
        self.le = LabelEncoder()
        self.labels_encoded = self.le.fit_transform(self.labels)

        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(ngram_range=(1, 2))),
            ('clf', LinearSVC()),
        ])
        
        self.train()

    def train(self):
        """Trains the intent classification model."""
        print("Training Intent Classifier...")
        self.pipeline.fit(self.texts, self.labels_encoded)
        print("Training complete.")

    def predict_intent(self, text):
        """Predicts the intent label for a given text."""
        try:
            prediction = self.pipeline.predict([text])
            intent = self.le.inverse_transform(prediction)[0]
            return intent
        except Exception:
            return "general_inquiry"