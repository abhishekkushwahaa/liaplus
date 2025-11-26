# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import Chatbot 

app = Flask(__name__)
CORS(app) 

# Initialize the chat engine globally
current_chat = Chatbot() 

@app.route('/chat', methods=['POST'])
def handle_chat():
    data = request.json
    user_input = data.get('message', '')
    final_call = data.get('final_call', False)

    if not user_input:
        return jsonify({"error": "No message provided"}), 400

    try:
        result = current_chat.process_message(user_input, final_call)
        return jsonify(result)
    except Exception as e:
        print(f"Error processing message: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/reset', methods=['POST'])
def reset_chat():
    """Endpoint to reset the conversation state."""
    global current_chat
    current_chat = Chatbot()
    return jsonify({"status": "Chat state reset successfully."})

if __name__ == '__main__':
    print("Starting Advanced Chatbot Server on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)