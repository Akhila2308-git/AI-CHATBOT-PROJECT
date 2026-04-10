import random
import json
import pickle

# Load trained ML model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Load intents data
with open("intents.json") as file:
    data = json.load(file)

def predict_intent(user_input):
    # Convert user message into vector form
    input_vec = vectorizer.transform([user_input])

    # Predict intent tag
    tag = model.predict(input_vec)[0]

    # Find response from intents.json
    for intent in data['intents']:
        if intent['tag'] == tag:
            return random.choice(intent['responses'])

    # If nothing matches
    return "Sorry, I did not understand that."