from transformers import pipeline


sentiment_pipeline = pipeline("sentiment-analysis")

def analyze_mood(text):
    result = sentiment_pipeline(text)[0]

    label = result['label']
    score = result['score']

    return {
        "label": label,
        "score": score
    }