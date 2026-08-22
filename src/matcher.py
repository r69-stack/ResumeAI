from typing import Dict, List, Set


def flatten_skills(skills_by_category: Dict[str, List[str]]) -> Set[str]:
    """Convert categorized skills into one normalized skill set."""
    return {
        skill.strip().lower()
        for skills in skills_by_category.values()
        for skill in skills
    }


def compare_skills(
    resume_skills: Dict[str, List[str]],
    job_skills: Dict[str, List[str]],
) -> dict:
    """
    Compare skills found in a resume with skills required by a job.

    Returns:
        A dictionary containing matched skills, missing skills,
        and the percentage match.
    """

    resume_set = flatten_skills(resume_skills)
    job_set = flatten_skills(job_skills)

    if not job_set:
        return {
            "match_percentage": 0.0,
            "matched_skills": [],
            "missing_skills": [],
        }

    matched = resume_set.intersection(job_set)
    missing = job_set.difference(resume_set)

    match_percentage = (len(matched) / len(job_set)) * 100

    return {
        "match_percentage": round(match_percentage, 2),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
    }