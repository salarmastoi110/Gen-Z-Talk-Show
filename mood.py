from textblob import TextBlob

# ---------------- MOOD DETECTION ---------------- #
def detect_mood(text):
    """
    Analyze the text sentiment and return a mood response
    Positive → Happy 😄
    Negative → Sad 😔
    Neutral → 😐
    """

    try:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity

        if polarity > 0.3:
            return "Lagta hai mood acha hai 😄 Keep it up!"
        elif polarity < -0.3:
            return "Thoda udaas lag rahe ho 😔 Relax karo, sab theek hoga"
        else:
            return "Mood neutral lag raha hai 😐 Continue your day"
    except:
        return "Mood analyze nahi ho paaya 😅"