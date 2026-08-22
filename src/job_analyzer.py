import re
from typing import Dict, List

from src.skills import load_skills


REQUIRED_KEYWORDS = [
    "required",
    "requirements",
    "must have",
    "must-have",
    "essential",
    "mandatory",
    "qualifications",
    "you will need",
]

PREFERRED_KEYWORDS = [
    "preferred",
    "nice to have",
    "nice-to-have",
    "bonus",
    "desired",
    "plus",
    "preferred qualifications",
]


def get_all_known_skills() -> List[str]:
    """Return every skill from the skills database."""

    skills_database = load_skills()

    return [
        skill
        for skills in skills_database.values()
        for skill in skills
    ]


def find_skills_in_text(text: str) -> List[str]:
    """Find known skills mentioned in a piece of text."""

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    found_skills = []

    for skill in get_all_known_skills():

        pattern = (
            r"(?<!\w)"
            + re.escape(skill.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, text.lower()):
            found_skills.append(skill)

    return found_skills


def classify_job_skills(text: str) -> Dict[str, List[str]]:
    """
    Classify skills mentioned in a job description.

    Skills are divided into:
        required
        preferred
        general

    Skills are only marked required or preferred when
    the surrounding text explicitly indicates that category.
    """

    if not isinstance(text, str):
        raise TypeError("Job description must be a string.")

    if not text.strip():
        raise ValueError("Job description cannot be empty.")

    required_skills = []
    preferred_skills = []
    general_skills = []

    current_section = "general"

    for line in text.splitlines():

        line_clean = line.strip()

        if not line_clean:
            continue

        line_lower = line_clean.lower()

        # Check for explicit section/category keywords.
        if any(
            keyword in line_lower
            for keyword in REQUIRED_KEYWORDS
        ):
            current_section = "required"

        elif any(
            keyword in line_lower
            for keyword in PREFERRED_KEYWORDS
        ):
            current_section = "preferred"

        skills_in_line = find_skills_in_text(line_clean)

        for skill in skills_in_line:

            if current_section == "required":

                if skill not in required_skills:
                    required_skills.append(skill)

            elif current_section == "preferred":

                if skill not in preferred_skills:
                    preferred_skills.append(skill)

            else:

                if skill not in general_skills:
                    general_skills.append(skill)

    # A skill already classified as required should not
    # also appear in the other categories.
    preferred_skills = [
        skill
        for skill in preferred_skills
        if skill not in required_skills
    ]

    general_skills = [
        skill
        for skill in general_skills
        if skill not in required_skills
        and skill not in preferred_skills
    ]

    return {
        "required": sorted(required_skills),
        "preferred": sorted(preferred_skills),
        "general": sorted(general_skills),
    }