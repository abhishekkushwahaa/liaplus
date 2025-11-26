from chatbot import Chatbot

def test_message():
    bot = Chatbot()
    output = bot.process_message("Hello", final_call=False)

    assert "response" in output
    assert len(output["full_history"]) == 2


def test_output():
    bot = Chatbot()

    bot.process_message("Hi", False)
    bot.process_message("Track order 5566", False)
    bot.process_message("I am unhappy", False)

    final = bot.process_message("now analyze", True)

    assert "summary" in final
    assert "intent_counts" in final
    assert "sentiment_trend" in final
    assert "overall_sentiment" in final


def test_summary():
    bot = Chatbot()
    bot.process_message("Hello", False)
    bot.process_message("Track order 9999", False)

    final = bot.process_message("analysis", True)
    assert "started with" in final["summary"] or "The conversation started" in final["summary"]
