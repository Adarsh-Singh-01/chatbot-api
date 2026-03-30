from fastapi import FastAPI
from pydantic import BaseModel

from intent_classifier import classify_intent
from faq_retriever import get_faq_answer
from api_caller import call_learning_api

app = FastAPI()

class ChatRequest(BaseModel):
    message: str


def format_response(answer: str):
    return f"{answer}\n\n👉 Want me to generate a learning roadmap for you?"


@app.post("/chat")
@app.post("/chat")
def chat(req: ChatRequest):

    # ✅ Step 1: Input validation
    if not req.message.strip():
        return {"response": "⚠️ Please enter a valid message."}

    print("User:", req.message)

    message = req.message

    # ✅ Step 2: Intent detection
    intent = classify_intent(message)
    print("Intent:", intent)

    # ✅ Step 3: Learning FIRST
    if intent == "learning_request":
        data = call_learning_api(message)
        return {
            "type": "learning",
            "response": data
        }

    # ✅ Step 4: FAQ SECOND
    faq_answer = get_faq_answer(message)
    if faq_answer:
        return {
            "type": "faq",
            "response": faq_answer
        }

    # ✅ Step 5: Fallback
    return {
        "response": "I didn’t fully understand your request.\n\n👉 You can:\n1️⃣ Ask about the platform\n2️⃣ Request a learning roadmap\n\nTry:\n- 'How does this platform work?'\n- 'Create roadmap for data science'"
    }