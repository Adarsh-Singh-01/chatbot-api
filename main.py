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
def chat(req: ChatRequest):
    message = req.message

    # 1. Try FAQ first (fast + reliable)
    faq_answer = get_faq_answer(message)
    if faq_answer:
        return {"response": format_response(faq_answer)}

    # 2. Check intent
    intent = classify_intent(message)

    if intent == "learning_request":
        data = call_learning_api(message)
        return {"response": data}

    # 3. Default fallback
    return {
        "response": "I can help you create a learning roadmap or answer questions about this platform. What would you like?"
    }