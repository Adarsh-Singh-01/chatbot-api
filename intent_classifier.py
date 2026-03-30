def classify_intent(text: str):
    text = text.lower()

    if any(word in text for word in ["learn", "roadmap", "study plan", "path"]):
        return "learning_request"

    return "general"