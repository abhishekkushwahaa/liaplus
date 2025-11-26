import re 

class DialogueManager:
    def __init__(self):
        self.state = {
            "current_intent": None,
            "order_number": None,
            "status": "initial" 
        }

    def reset_state(self):
        self.state = {
            "current_intent": None,
            "order_number": None,
            "status": "initial"
        }

    def extract_and_update(self, user_input, predicted_intent):
        """Extracts entities and updates the dialogue state."""
        
        # 1. Update Current Intent
        if predicted_intent not in ["greeting", "farewell"]:
            self.state["current_intent"] = predicted_intent

        # 2. Simple Entity Extraction 
        order_match = re.search(r'\d{4,10}', user_input)
        if order_match:
            self.state["order_number"] = order_match.group(0)
            print(f"DEBUG: Extracted Order Number: {self.state['order_number']}")

        # 3. Update Status
        if self.state["current_intent"] == "query_status":
            if self.state["order_number"]:
                self.state["status"] = "complete"
            else:
                self.state["status"] = "pending_slot"
        else:
            self.state["status"] = "initial"

        return self.state

    def get_next_action(self, emotion):
        """Uses state and emotion to decide the next action/response."""
        
        if emotion in ["Anger", "Frustration"] and self.state["current_intent"] == "query_status":
            return {
                "response": "I see you are highly distressed. I will bypass the system and connect you to a live specialist for this issue immediately.",
                "action": "escalate"
            }

        if self.state["status"] == "pending_slot":
            return {
                "response": "I need the order number to check the status. Can you please provide it?",
                "action": "prompt_slot"
            }
        elif self.state["status"] == "complete":
            order_num = self.state["order_number"]
            self.reset_state() 
            return {
                "response": f"Checking status for order **{order_num}**. It looks like it will arrive tomorrow.",
                "action": "fulfill_intent"
            }

        return {"response": None, "action": "general_response"}