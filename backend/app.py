from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import chatbot_reply
import json
import os

app = Flask(__name__)
CORS(app)

CHAT_FILE = "chat_log.json"
chat_memory = {}

@app.route('/chat', methods=['POST'])
def chat():
    global chat_memory

    data = request.get_json()
    user_id = data.get('user_id', 'default')
    user_message = data.get('message', '')

    if user_id not in chat_memory:
        chat_memory[user_id] = []

    chat_memory[user_id].append(user_message)

    reply, sentiment, entities = chatbot_reply(user_message, chat_memory[user_id])

    chat_memory[user_id].append(reply)

    with open(CHAT_FILE, "w") as f:
        json.dump(chat_memory, f, indent=4)

    return jsonify({
        'reply': reply,
        'sentiment': sentiment,
        'entities': entities
    })


@app.route('/dashboard')
def dashboard():
    from dashboard import show_dashboard
    show_dashboard(chat_memory)
    return '<img src="/static/dashboard.png">'


if __name__ == '__main__':
    app.run(debug=False)