import re
from typing import Dict, List


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(text: str) -> str:
    """
    Normalize text for reliable matching.
    """

    text = text.lower()

    # Normalize common separators.
    text = text.replace("-", " ")
    text = text.replace("/", " ")

    # Remove extra whitespace.
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ============================================================
# SENTENCE EXTRACTION
# ============================================================

def split_into_sentences(text: str) -> List[str]:
    """
    Split resume text into readable evidence lines.
    """

    # PDF extraction often contains line breaks
    # instead of normal sentences, so we support both.
    parts = re.split(
        r"(?<=[.!?])\s+|\n+",
        text,
    )

    sentences = []

    for part in parts:

        cleaned = re.sub(
            r"\s+",
            " ",
            part,
        ).strip()

        if cleaned:
            sentences.append(cleaned)

    return sentences


# ============================================================
# SKILL ALIASES
# ============================================================

SKILL_ALIASES = {

    "natural language processing": [
        "nlp",
    ],

    "nlp": [
        "natural language processing",
    ],

    "large language models": [
        "llm",
        "llms",
    ],

    "llm": [
        "large language models",
        "llms",
    ],

    "retrieval augmented generation": [
        "rag",
        "retrieval-augmented generation",
    ],

    "rag": [
        "retrieval augmented generation",
        "retrieval-augmented generation",
    ],

    "hugging face": [
        "huggingface",
        "transformers",
    ],

    "huggingface": [
        "hugging face",
        "transformers",
    ],

    "node.js": [
        "nodejs",
        "node js",
    ],

    "nodejs": [
        "node.js",
        "node js",
    ],

    "scikit-learn": [
        "sklearn",
        "scikit learn",
    ],

    "numpy": [
        "np",
    ],
}


# ============================================================
# EXPERIENCE INDICATORS
# ============================================================

EXPERIENCE_WORDS = [
    "developed",
    "built",
    "implemented",
    "created",
    "designed",
    "engineered",
    "deployed",
    "trained",
    "integrated",
    "used",
    "utilized",
    "worked with",
    "applied",
    "automated",
    "configured",
    "developed an",
    "built an",
    "implemented an",
    "project",
    "system",
    "application",
    "model",
]


# ============================================================
# SKILL MATCHING
# ============================================================

def skill_appears_in_text(
    text: str,
    skill: str,
) -> bool:
    """
    Check whether a skill or its alias appears
    in normalized text.
    """

    normalized_text = normalize_text(
        text
    )

    normalized_skill = normalize_text(
        skill
    )

    # Direct match.
    if normalized_skill in normalized_text:
        return True

    # Alias match.
    aliases = SKILL_ALIASES.get(
        normalized_skill,
        [],
    )

    for alias in aliases:

        if normalize_text(alias) in normalized_text:
            return True

    return False


def get_matching_sentences(
    resume_text: str,
    skill: str,
) -> List[str]:
    """
    Return resume lines containing the skill
    or one of its aliases.
    """

    sentences = split_into_sentences(
        resume_text
    )

    normalized_skill = normalize_text(
        skill
    )

    aliases = SKILL_ALIASES.get(
        normalized_skill,
        [],
    )

    search_terms = [
        normalized_skill
    ]

    search_terms.extend(
        normalize_text(alias)
        for alias in aliases
    )

    matches = []

    for sentence in sentences:

        normalized_sentence = normalize_text(
            sentence
        )

        for term in search_terms:

            if term in normalized_sentence:

                if sentence not in matches:
                    matches.append(sentence)

                break

    return matches[:5]


# ============================================================
# EVIDENCE STRENGTH
# ============================================================

def calculate_evidence_strength(
    evidence_lines: List[str],
) -> str:
    """
    Determine whether the resume provides:

    strong
        Concrete evidence of using the skill.

    mentioned
        Skill appears but there is limited evidence
        of actual usage.

    missing
        No evidence.
    """

    if not evidence_lines:
        return "missing"

    strong_score = 0

    for line in evidence_lines:

        normalized_line = normalize_text(
            line
        )

        # Check for experience/action language.
        for word in EXPERIENCE_WORDS:

            if word in normalized_line:
                strong_score += 1
                break

        # Project indicators provide stronger evidence.
        project_words = [
            "project",
            "system",
            "application",
            "model",
            "pipeline",
            "workflow",
            "chatbot",
            "prediction",
            "detection",
            "segmentation",
        ]

        for word in project_words:

            if word in normalized_line:
                strong_score += 1
                break

    if strong_score >= 2:
        return "strong"

    return "mentioned"


# ============================================================
# SINGLE SKILL ANALYSIS
# ============================================================

def find_skill_evidence(
    resume_text: str,
    skill: str,
) -> Dict:
    """
    Analyze one skill against the resume.

    Possible statuses:

        strong
        mentioned
        missing
    """

    evidence_lines = get_matching_sentences(
        resume_text,
        skill,
    )

    strength = calculate_evidence_strength(
        evidence_lines
    )

    if strength == "strong":

        status = "strong"

    elif strength == "mentioned":

        status = "mentioned"

    else:

        status = "missing"

    return {
        "skill": skill,
        "status": status,
        "strength": strength,
        "evidence": evidence_lines,
    }


# ============================================================
# COMPLETE RESUME EVIDENCE ANALYSIS
# ============================================================

def analyze_resume_evidence(
    resume_text: str,
    job_skills: List[str],
) -> Dict:
    """
    Analyze every job skill against the resume.
    """

    results = []

    # Remove duplicates while preserving order.
    unique_skills = list(
        dict.fromkeys(
            skill.strip()
            for skill in job_skills
            if skill and skill.strip()
        )
    )

    for skill in unique_skills:

        result = find_skill_evidence(
            resume_text,
            skill,
        )

        results.append(result)

    strong = [
        result
        for result in results
        if result["status"] == "strong"
    ]

    mentioned = [
        result
        for result in results
        if result["status"] == "mentioned"
    ]

    missing = [
        result
        for result in results
        if result["status"] == "missing"
    ]

    return {
        "results": results,
        "strong": strong,
        "mentioned": mentioned,
        "missing": missing,

        # Keep these aliases so older UI code
        # doesn't immediately break.
        "explicit": strong + mentioned,
        "partial": mentioned,
    }