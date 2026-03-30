import requests
from nlp_parser import extract_info   # we will create this

LEARNING_API_URL = "https://adarsh-singh-01-cheminova-ai.hf.space/generate-path"


def call_learning_api(query: str):
    try:
        parsed = extract_info(query)

        payload = {
            "skills": parsed["skills"],
            "goal": parsed["goal"],
            "daily_study_hours": parsed["daily_study_hours"]
        }

        response = requests.post(
            LEARNING_API_URL,
            json=payload,
            timeout=30
        )

        if response.status_code == 200:
            return format_learning_response(response.json())

        return f"⚠️ API Error: {response.status_code}"

    except Exception as e:
        return f"❌ Error: {str(e)}"


def format_learning_response(data):
    try:
        goal = data.get("suggested_goal", "Your Goal")
        match = data.get("skill_match_percentage", 0)
        missing = data.get("missing_skills", [])
        path = data.get("learning_path", [])

        response = f"🚀 Career Path: {goal}\n\n"
        response += f"📊 Skill Match: {match}%\n\n"

        if missing:
            response += "📌 Skills to improve:\n"
            response += ", ".join(missing[:5]) + "\n\n"

        if path:
            response += "🛣️ Roadmap:\n"
            for phase in path:
                response += f"- {phase['title']}\n"

        return response

    except Exception as e:
        return str(data)