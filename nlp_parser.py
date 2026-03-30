import re
from skills_data import SKILLS_DB


def extract_info(text: str):
    text_lower = text.lower()

    # --- GOAL DETECTION ---
    goal = detect_goal(text_lower)

    # --- HOURS DETECTION ---
    hours = extract_hours(text_lower)

    # --- SKILL EXTRACTION ---
    skills = extract_skills(text_lower)

    return {
        "skills": skills,
        "goal": goal,
        "daily_study_hours": hours
    }


# -------------------------
# GOAL DETECTION
# -------------------------
def detect_goal(text):
    goals_map = {
        "data scientist": "Data Scientist",
        "data science": "Data Scientist",

        "data analyst": "Data Analyst",
        "analyst": "Data Analyst",

        "machine learning": "Machine Learning Engineer",
        "ml engineer": "Machine Learning Engineer",

        "full stack": "Full Stack Developer",
        "frontend": "Frontend Developer",
        "backend": "Backend Developer",

        "ai engineer": "AI Engineer"
    }

    for key in goals_map:
        if key in text:
            return goals_map[key]

    return "General Developer"


# -------------------------
# HOURS DETECTION
# -------------------------
def extract_hours(text):
    match = re.search(r'(\d+)\s*(hour|hr)', text)
    if match:
        return int(match.group(1))
    return 2


# -------------------------
# SKILL EXTRACTION (IMPORTANT)
# -------------------------
from rapidfuzz import fuzz
from skills_data import SKILLS_DB


def normalize(text):
    return text.lower().replace(".", "").replace("-", " ").strip()


def extract_skills(text):
    text = normalize(text)
    words = text.split()

    detected = {}

    for skill in SKILLS_DB:
        skill_norm = normalize(skill)

        # 1. Direct match
        if skill_norm in text:
            detected[skill] = 3
            continue

        # 2. Fuzzy match (handles variations like "reactjs", "machin learning")
        score = fuzz.partial_ratio(skill_norm, text)

        if score > 85:
            detected[skill] = 3

    if not detected:
        return default_skills()

    base = default_skills()
    base.update(detected)

    return base


def default_skills():
    return {
        "HTML": 1,
        "CSS": 1,
        "JavaScript": 1,
        "Python": 1,
        "Database Management": 1
    }


def default_skills():
    return {
        "HTML": 1,
        "CSS": 1,
        "JavaScript": 1,
        "Python": 1,
        "Database Management": 1
    }