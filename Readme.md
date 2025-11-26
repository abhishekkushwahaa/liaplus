# **LiaPlus Sentiment Analyzer**

LiaPlus is a modern chatbot that understands **sentiment**, **intent**, and **conversation flow** just like a human support agent.
It analyzes your messages, reacts to emotions, and even gives a detailed analysis of the entire chat.

This document explains everything in a simple way:

- How to run the project
- Technologies used
- How sentiment works
- Tier-2 logic status
- Test instructions
- Innovations & enhancements

## How to Run the Project

### **1. Install dependencies**

```sh
pip install flask flask-cors nltk scikit-learn pytest pytest-cov
```

Download NLTK VADER sentiment model:

```sh
python -c "import nltk; nltk.download('vader_lexicon')"
```

### **2. Start the backend**

```sh
python app.py
```

Backend runs at:

```
http://127.0.0.1:5000
```

### **3. Start the frontend**

Open:

```
index.html
```

Your chatbot is ready.

## Technologies Used

- **Python + Flask** → backend API
- **JavaScript (Vanilla)** → frontend logic
- **NLTK VADER** → sentiment detection
- **Scikit-learn SVM + TF-IDF** → intent classification
- **Custom Dialogue Manager** → advanced conversation intelligence
- **LocalStorage** → chat history saved automatically
- **Pytest** → testing

## How Sentiment Works

### **1. Message Sentiment (Tier 1)**

Every message is analyzed as you type:

- Positive
- Negative
- Neutral

The message bubble changes color based on emotion.

### **2. Overall Conversation Sentiment (Tier 2)**

At the end, the bot calculates average emotion from the entire conversation.

Results look like:

- **Positive – the user is satisfied**
- **Negative – user unhappy overall**
- **Neutral – mixed or unclear**

## How Intent Works

A mini machine-learning model identifies what the user wants:

- Order tracking
- Complaints
- Greetings
- Farewell
- Normal questions

The SVM model predicts intent based on training sentences.

## Tier-2 Dialogue Manager (Advanced Feature)

The Dialogue Manager adds intelligence on top of regular chatbots.

It can:

- Detect order numbers (4–10 digits)
- Ask for missing information
- Complete the order-status task
- Combine sentiment + intent + context to decide actions

Example:

**User:** “I’m very frustrated, where is order 8899?”
→ System detects anger
→ Sorts out intent (order tracking)
→ Extracts order number
→ Gives priority response + faster escalation

## Full Chat Analysis

When you click the **analysis icon**:

You get:

- Final sentiment
- Summary
- Intent distribution
- Sentiment trend
- Entire processed history

Super helpful for understanding conversations.

## How to Run Tests

Run all tests:

```sh
python -m pytest -v
```

Run with coverage:

```sh
python -m pytest --cov=. -v
```

Run a specific test:

```sh
python -m pytest tests/test_app.py -v
```

## Highlights, Innovations & Enhancements

Below are the standout features that make this project unique and impressive.

### 1. Real-Time Sentiment Coloring

Every user message changes color (green/red/yellow) based on emotional tone.
This makes the UI feel alive and emotionally aware.

### 2. Tier-2 Dialogue Intelligence

The bot doesn’t only reply — it _understands what stage_ of a task the user is in:

- Missing information? → Asks for slot
- All information provided? → Completes task
- User angry? → Escalates
- User confused? → Responds softly

This is a big step above normal bots.

### 3. Automatic Order Number Extraction

The system detects **4–10 digit numbers** anywhere in the message.
No strict format needed.
Smarter, more flexible, more human-like.

### 4. Full Chat Analytics Modal

Shows:

- Summary
- Intent counts
- Sentiment trend
- Final sentiment
- History dataset

Useful for customer-support dashboards.

### 5. Active Chat Sessions with Rename/Delete

The chatbot keeps multiple conversations like ChatGPT itself.
You can:

- Create
- Rename
- Delete
- Switch between

All stored in LocalStorage.

### 6. Typing Simulation

Bot replies with a short “typing…” animation for realism.

### 7. Easy to Extend Architecture

Each module is separate:

- Sentiment
- Intent
- Dialogue manager
- Chat engine
- Flask API

You can upgrade or swap modules easily.

### 8. Clean & Modern UI

Centered message box, smooth scroll, rounded bubbles, animations —
all built with simple HTML/CSS/JS.
