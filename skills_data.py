import json

# Load base skills from JSON
with open("skills.json", "r") as f:
    base_skills = json.load(f)


# Expand skills (Option A)
def expand_skills(skills):
    expanded = set()

    for skill in skills:
        expanded.add(skill)

        # variations
        expanded.add(skill.lower())
        expanded.add(skill.upper())
        expanded.add(skill.replace(" ", ""))     # machinelearning
        expanded.add(skill.replace(" ", "-"))    # machine-learning

    return list(expanded)


# Final skills database
SKILLS_DB = expand_skills(base_skills)