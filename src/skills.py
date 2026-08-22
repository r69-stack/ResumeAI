import json
import re
from pathlib import Path


def load_skills() -> dict:
    """Load the skill database from data/skills.json."""
    skills_path = Path(__file__).parent.parent / "data" / "skills.json"

    with skills_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def extract_skills(text: str) -> dict:
    """
    Extract known skills from resume text.

    Returns a dictionary grouped by skill category.
    """
    if not isinstance(text, str):
        raise TypeError("Resume text must be a string.")

    skills_database = load_skills()
    text_lower = text.lower()

    detected_skills = {}

    for category, skills in skills_database.items():
        found = []

        for skill in skills:
            # Escape the skill so special characters don't break the regex.
            pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

            if re.search(pattern, text_lower):
                found.append(skill)

        if found:
            detected_skills[category] = found

    return detected_skills