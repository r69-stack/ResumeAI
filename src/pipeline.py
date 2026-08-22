from pathlib import Path

from src.pdf_parser import extract_text_from_pdf
from src.skills import extract_skills
from src.job_analyzer import classify_job_skills
from src.semantic_matcher import SemanticMatcher
from src.evidence_analyzer import analyze_resume_evidence
from src.recommendations import build_recommendations
from src.scorer import (
    calculate_weighted_skill_match,
    calculate_final_score,
)


# ============================================================
# HELPER: FLATTEN RESUME SKILLS
# ============================================================

def flatten_detected_skills(
    skills_by_category: dict,
) -> list:
    """
    Convert categorized resume skills into one flat list.
    """

    skills = []

    for category_skills in skills_by_category.values():

        if category_skills:
            skills.extend(category_skills)

    return skills


# ============================================================
# MAIN ANALYSIS PIPELINE
# ============================================================

def analyze_resume_against_job(
    resume_path: str,
    job_description_path: str,
) -> dict:
    """
    Complete ResumeAI analysis pipeline.

    Steps:

    1. Validate files
    2. Extract resume text
    3. Read job description
    4. Extract resume skills
    5. Analyze job skills
    6. Match skills
    7. Analyze resume evidence
    8. Generate recommendations
    9. Calculate semantic similarity
    10. Calculate final score
    11. Return complete analysis
    """

    # ========================================================
    # 1. VALIDATE FILES
    # ========================================================

    resume_file = Path(resume_path)
    job_file = Path(job_description_path)

    if not resume_file.exists():

        raise FileNotFoundError(
            f"Resume file not found: {resume_path}"
        )

    if not job_file.exists():

        raise FileNotFoundError(
            f"Job description not found: {job_description_path}"
        )

    # ========================================================
    # 2. EXTRACT RESUME TEXT
    # ========================================================

    resume_text = extract_text_from_pdf(
        str(resume_file)
    )

    if not resume_text.strip():

        raise ValueError(
            "No text could be extracted from the resume."
        )

    # ========================================================
    # 3. READ JOB DESCRIPTION
    # ========================================================

    job_text = job_file.read_text(
        encoding="utf-8"
    ).strip()

    if not job_text:

        raise ValueError(
            "Job description is empty."
        )

    # ========================================================
    # 4. EXTRACT RESUME SKILLS
    # ========================================================

    resume_skills = extract_skills(
        resume_text
    )

    resume_skill_list = flatten_detected_skills(
        resume_skills
    )

    # ========================================================
    # 5. ANALYZE JOB DESCRIPTION
    # ========================================================

    job_analysis = classify_job_skills(
        job_text
    )

    required_skills = job_analysis.get(
        "required",
        []
    )

    preferred_skills = job_analysis.get(
        "preferred",
        []
    )

    general_skills = job_analysis.get(
        "general",
        []
    )

    # ========================================================
    # 6. COMBINE JOB SKILLS
    # ========================================================

    all_job_skills = []

    all_job_skills.extend(
        required_skills
    )

    all_job_skills.extend(
        preferred_skills
    )

    all_job_skills.extend(
        general_skills
    )

    # Remove duplicates while preserving order.

    unique_job_skills = list(
        dict.fromkeys(
            skill.strip()
            for skill in all_job_skills
            if skill and skill.strip()
        )
    )

    # ========================================================
    # 7. WEIGHTED SKILL MATCHING
    # ========================================================

    weighted_skills = calculate_weighted_skill_match(
        resume_skills=resume_skill_list,
        required_skills=required_skills,
        preferred_skills=preferred_skills,
        general_skills=general_skills,
    )

    # ========================================================
    # 8. RESUME EVIDENCE ANALYSIS
    # ========================================================

    evidence_analysis = analyze_resume_evidence(
        resume_text=resume_text,
        job_skills=unique_job_skills,
    )

    # ========================================================
    # 9. RESUME RECOMMENDATIONS
    # ========================================================

    recommendations = build_recommendations(
        evidence_analysis=evidence_analysis,
        resume_skills=resume_skills,
    )

    # ========================================================
    # 10. SEMANTIC SIMILARITY
    # ========================================================

    semantic_matcher = SemanticMatcher()

    semantic_similarity = semantic_matcher.similarity(
        resume_text,
        job_text,
    )

    # Make sure score stays between 0 and 100.

    semantic_similarity = max(
        0.0,
        min(
            100.0,
            float(semantic_similarity)
        )
    )

    # ========================================================
    # 11. FINAL SCORE
    # ========================================================

    final_score = calculate_final_score(
        required_match=weighted_skills[
            "required_match"
        ],

        preferred_match=weighted_skills[
            "preferred_match"
        ],

        general_match=weighted_skills[
            "general_match"
        ],

        semantic_similarity=semantic_similarity,

        has_required=bool(
            required_skills
        ),

        has_preferred=bool(
            preferred_skills
        ),

        has_general=bool(
            general_skills
        ),
    )

    # ========================================================
    # 12. RETURN COMPLETE RESULT
    # ========================================================

    return {

        # ----------------------------------------------------
        # RAW TEXT
        # ----------------------------------------------------

        "resume_text": resume_text,

        "job_text": job_text,

        # ----------------------------------------------------
        # RESUME SKILLS
        # ----------------------------------------------------

        "resume_skills": resume_skills,

        # ----------------------------------------------------
        # JOB ANALYSIS
        # ----------------------------------------------------

        "job_analysis": {

            "required": required_skills,

            "preferred": preferred_skills,

            "general": general_skills,

        },

        # ----------------------------------------------------
        # WEIGHTED SKILL MATCH
        # ----------------------------------------------------

        "weighted_skills": weighted_skills,

        # ----------------------------------------------------
        # EVIDENCE ANALYSIS
        # ----------------------------------------------------

        "evidence_analysis": evidence_analysis,

        # ----------------------------------------------------
        # RECOMMENDATIONS
        # ----------------------------------------------------

        "recommendations": recommendations,

        # ----------------------------------------------------
        # SEMANTIC SIMILARITY
        # ----------------------------------------------------

        "semantic_similarity": semantic_similarity,

        # ----------------------------------------------------
        # SCORE SUMMARY
        # ----------------------------------------------------

        "score": {

            "final_score": final_score,

            "required_match": weighted_skills[
                "required_match"
            ],

            "preferred_match": weighted_skills[
                "preferred_match"
            ],

            "general_match": weighted_skills[
                "general_match"
            ],

            "semantic_match": semantic_similarity,

        },
    }