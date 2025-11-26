from dialogue_manager import DialogueManager

def test_extract():
    dm = DialogueManager()
    dm.extract_and_update("Track 556677", "query_status")
    assert dm.state["order_number"] == "556677"

def test_pending():
    dm = DialogueManager()
    dm.extract_and_update("Track order", "query_status")
    assert dm.state["status"] == "pending_slot"

def test_complete():
    dm = DialogueManager()
    dm.extract_and_update("Track order 1122", "query_status")
    assert dm.state["status"] == "complete"

def test_anger():
    dm = DialogueManager()
    dm.extract_and_update("Track order 9090", "query_status")
    action = dm.get_next_action("Anger")
    assert action["action"] == "escalate"
