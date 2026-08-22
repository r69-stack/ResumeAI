from typing import Dict, List


def calculate_weighted_skill_match(
    resume_skills: List[str],
    required_skills: List[str],
    preferred_skills: List[str],
    general_skills: List[str],
) -> Dict:
    """
    Compare resume skills against job-description skills.

    Required, preferred, and general skills are scored separately.
    """

    resume_set = {
        skill.strip().lower()
        for skill in resume_skills
    }

    required_set = {
        skill.strip().lower()
        for skill in required_skills
    }

    preferred_set = {
        skill.strip().lower()
        for skill in preferred_skills
    }

    general_set = {
        skill.strip().lower()
        for skill in general_skills
    }

    # --------------------------------------------------
    # Required skills
    # --------------------------------------------------

    required_matched = resume_set.intersection(
        required_set
    )

    required_missing = required_set.difference(
        resume_set
    )

    if required_set:
        required_percentage = (
            len(required_matched)
            / len(required_set)
        ) * 100
    else:
        required_percentage = 0.0

    # --------------------------------------------------
    # Preferred skills
    # --------------------------------------------------

    preferred_matched = resume_set.intersection(
        preferred_set
    )

    preferred_missing = preferred_set.difference(
        resume_set
    )

    if preferred_set:
        preferred_percentage = (
            len(preferred_matched)
            / len(preferred_set)
        ) * 100
    else:
        preferred_percentage = 0.0

    # --------------------------------------------------
    # General skills
    # --------------------------------------------------

    general_matched = resume_set.intersection(
        general_set
    )

    general_missing = general_set.difference(
        resume_set
    )

    if general_set:
        general_percentage = (
            len(general_matched)
            / len(general_set)
        ) * 100
    else:
        general_percentage = 0.0

    return {
        "required_match": round(
            required_percentage, 2
        ),
        "preferred_match": round(
            preferred_percentage, 2
        ),
        "general_match": round(
            general_percentage, 2
        ),

        "required_matched": sorted(
            required_matched
        ),
        "required_missing": sorted(
            required_missing
        ),

        "preferred_matched": sorted(
            preferred_matched
        ),
        "preferred_missing": sorted(
            preferred_missing
        ),

        "general_matched": sorted(
            general_matched
        ),
        "general_missing": sorted(
            general_missing
        ),
    }


def calculate_final_score(
    required_match: float,
    preferred_match: float,
    general_match: float,
    semantic_similarity: float,
    has_required: bool,
    has_preferred: bool,
    has_general: bool,
) -> float:
    """
    Calculate the final ResumeAI score.

    If the JD contains explicit required/preferred sections,
    they receive appropriate weights.

    If a category does not exist, its weight is redistributed
    instead of automatically giving it 100%.
    """

    scores = []
    weights = []

    # --------------------------------------------------
    # Explicit required skills
    # --------------------------------------------------

    if has_required:
        scores.append(required_match)
        weights.append(0.50)

    # --------------------------------------------------
    # Explicit preferred skills
    # --------------------------------------------------

    if has_preferred:
        scores.append(preferred_match)
        weights.append(0.10)

    # --------------------------------------------------
    # General skills
    # --------------------------------------------------

    if has_general:
        scores.append(general_match)
        weights.append(0.20)

    # --------------------------------------------------
    # Semantic similarity
    # --------------------------------------------------

    scores.append(semantic_similarity)
    weights.append(0.20)

    # --------------------------------------------------
    # Redistribute unused skill weights
    # --------------------------------------------------

    total_weight = sum(weights)

    if total_weight <= 0:
        return round(semantic_similarity, 2)

    # Normalize weights so they always add up to 1.
    normalized_weights = [
        weight / total_weight
        for weight in weights
    ]

    final_score = sum(
        score * weight
        for score, weight in zip(
            scores,
            normalized_weights,
        )
    )

    return round(final_score, 2)