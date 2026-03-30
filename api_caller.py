import requests

LEARNING_API_URL = "http://YOUR_LEARNING_API_URL/generate-path"

def call_learning_api(query: str):
    try:
        response = requests.post(
            LEARNING_API_URL,
            json={"query": query}
        )
        return response.json()
    except:
        return "Error connecting to learning service"