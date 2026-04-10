from sentiment import analyze_sentiment, extract_entities
from intent_model import predict_intent

def chatbot_reply(message, history):
    # Predict response using ML intent model
    response = predict_intent(message)

    # Analyze sentiment of user message
    sentiment = analyze_sentiment(message)

    # Extract entities like names, places
    entities = extract_entities(message)

    return response, sentiment, entities