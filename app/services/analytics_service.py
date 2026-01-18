def analyze_text(text: str):
    sentiment = "Positive" if "resolved" in text else "Neutral"
    summary = "Customer faced an issue, agent provided resolution."
    return sentiment, summary
