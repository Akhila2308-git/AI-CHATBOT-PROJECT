from textblob import TextBlob

def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "positive"
    elif polarity < 0:
        return "negative"
    else:
        return "neutral"


# Lightweight NER (no nltk heavy models)
def extract_entities(text):
    words = text.split()
    entities = []

    for word in words:
        if word.istitle():   # Words starting with capital letter
            entities.append(word)

    return entities