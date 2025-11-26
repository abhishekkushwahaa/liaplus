from intent_classifier import IntentClassifier

def test_query_status():
    ic = IntentClassifier()
    assert ic.predict_intent("Where is my package?") == "query_status"

def test_complaint():
    ic = IntentClassifier()
    assert ic.predict_intent("This is disappointing") == "make_complaint"

def test_greeting():
    ic = IntentClassifier()
    assert ic.predict_intent("Hi there") == "greeting"

def test_unknown():
    ic = IntentClassifier()
    assert ic.predict_intent("Something strange") in [
        "general_inquiry",
        "query_status",
        "make_complaint",
        "greeting",
        "farewell"
    ]
