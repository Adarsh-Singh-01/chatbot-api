def classify_intent(text: str):
    text = text.lower()

    learning_keywords = [
        "learn",
        "roadmap",
        "study plan",
        "path",
        "become",
        "career",
        "goal",
        "prepare",
        "start learning"
    ]

    if any(word in text for word in learning_keywords):
        return "learning_request"

    return "general"