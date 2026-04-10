import matplotlib.pyplot as plt
import json
import os

def show_dashboard(chat_memory):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "chat_log.json")

    with open(file_path, "r") as f:
        data = json.load(f)

    users = len(data.keys())
    messages = sum(len(v) for v in data.values())

    labels = ['Users', 'Messages']
    values = [users, messages]

    img_path = os.path.join(base_dir, "static", "dashboard.png")

    plt.figure()
    plt.bar(labels, values)
    plt.title("Chatbot Analytics Dashboard")
    plt.xlabel("Metrics")
    plt.ylabel("Count")
    plt.savefig(img_path)
    plt.close()