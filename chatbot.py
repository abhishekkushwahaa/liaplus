from sentiment_analyzer import SentimentAnalyzer
from intent_classifier import IntentClassifier
from dialogue_manager import DialogueManager

class Chatbot:
    def __init__(self):
        self.history = []
        self.user_messages = []
        self.analyzer = SentimentAnalyzer()
        self.intent_classifier = IntentClassifier()
        self.dialogue_manager = DialogueManager()

    def get_chatbot_response(self, intent, statement_sentiment, dialogue_action):

        if dialogue_action['action'] != "general_response":
            return dialogue_action['response']

        if intent == "greeting":
            return "Hello! I am your advanced support bot, ready to track your requests."
        elif intent == "farewell":
            return "Thank you for using our service. Goodbye!"
        else:
            if statement_sentiment == "Negative":
                return "I apologize if I missed your request. Could you please clarify what you need assistance with?"
            return "I am unable to fulfill that request right now. Is there anything else I can help with?"

    def generate_summary(self):
        if not self.user_messages:
            return "No conversation to summarize."

        if len(self.user_messages) == 1:
            return f"The user asked: '{self.user_messages[0]}'"

        first = self.user_messages[0]
        last = self.user_messages[-1]
        total = len(self.user_messages)

        return (
            f"The conversation started with: '{first}'. "
            f"The latest message was: '{last}'. "
            f"The conversation includes {total} user messages overall."
        )

    def process_message(self, user_input, final_call=False):
        if not final_call:
            user_intent = self.intent_classifier.predict_intent(user_input)
            statement_sentiment = self.analyzer.get_statement_sentiment(user_input)

            self.dialogue_manager.extract_and_update(user_input, user_intent)
            dialogue_action = self.dialogue_manager.get_next_action(statement_sentiment)

            bot_response = self.get_chatbot_response(user_intent, statement_sentiment, dialogue_action)

            # Update chat history
            self.history.append({
                "speaker": "User",
                "message": user_input,
                "sentiment": statement_sentiment,
                "intent": user_intent
            })

            self.history.append({
                "speaker": "Chatbot",
                "message": bot_response,
                "sentiment": None,
                "action": dialogue_action['action']
            })

            self.user_messages.append(user_input)

            return {
                "response": bot_response,
                "statement_sentiment": statement_sentiment,
                "intent": user_intent,
                "overall_sentiment": None,
                "action": dialogue_action['action'],
                "full_history": self.history
            }

        final_sentiment = self.analyzer.get_conversation_sentiment(self.user_messages)

        # Intent Distribution
        intent_counts = {}
        for h in self.history:
            if h["speaker"] == "User":
                intent_counts[h["intent"]] = intent_counts.get(h["intent"], 0) + 1

        # Sentiment Trend
        sentiment_trend = [
            {"text": h["message"], "sentiment": h["sentiment"]}
            for h in self.history if h["speaker"] == "User"
        ]

        summary = self.generate_summary()

        return {
            "full_history": self.history,
            "overall_sentiment": final_sentiment,
            "summary": summary,
            "intent_counts": intent_counts,
            "sentiment_trend": sentiment_trend
        }
