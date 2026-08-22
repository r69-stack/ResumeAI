from typing import Dict, List


def build_recommendations(
    evidence_analysis: Dict,
    resume_skills: Dict,
) -> Dict:
    """
    Generate actionable resume recommendations.

    Recommendations are based on evidence detected
    in the resume. The system never recommends
    falsely claiming a skill.
    """

    strong = evidence_analysis.get(
        "strong",
        [],
    )

    mentioned = evidence_analysis.get(
        "mentioned",
        [],
    )

    missing = evidence_analysis.get(
        "missing",
        [],
    )

    # --------------------------------------------------------
    # Resume skill set
    # --------------------------------------------------------

    resume_skill_set = set()

    for skills in resume_skills.values():

        for skill in skills:

            resume_skill_set.add(
                skill.lower().strip()
            )

    # --------------------------------------------------------
    # Strong evidence recommendations
    # --------------------------------------------------------

    strengthen = []

    for item in strong:

        skill = item.get(
            "skill",
            "",
        )

        if not skill:
            continue

        strengthen.append(
            {
                "skill": skill,
                "action": (
                    f"Keep {skill} visible in your "
                    "Skills section and connect it "
                    "to a specific project or achievement."
                ),
            }
        )

    # --------------------------------------------------------
    # Mentioned skills
    # --------------------------------------------------------

    improve = []

    for item in mentioned:

        skill = item.get(
            "skill",
            "",
        )

        if not skill:
            continue

        improve.append(
            {
                "skill": skill,
                "action": (
                    f"{skill} is mentioned, but the "
                    "resume could provide stronger "
                    "evidence such as a project, "
                    "implementation, result, or measurable "
                    "achievement."
                ),
            }
        )

    # --------------------------------------------------------
    # Missing skills
    # --------------------------------------------------------

    missing_recommendations = []

    for item in missing:

        skill = item.get(
            "skill",
            "",
        )

        if not skill:
            continue

        missing_recommendations.append(
            {
                "skill": skill,
                "action": (
                    f"{skill} was not found in your resume. "
                    "Only add it if you genuinely have "
                    "experience with this technology. "
                    "Otherwise, consider learning it "
                    "before targeting roles that require it."
                ),
            }
        )

    # --------------------------------------------------------
    # Overall recommendations
    # --------------------------------------------------------

    overall = []

    if missing:

        overall.append(
            "Focus on the missing skills that repeatedly "
            "appear in the job descriptions you are targeting."
        )

    if mentioned:

        overall.append(
            "Convert merely mentioned skills into stronger "
            "evidence by connecting them to projects, "
            "internships, coursework, or measurable outcomes."
        )

    if strong:

        overall.append(
            "Keep your strongest demonstrated skills "
            "prominent in your resume."
        )

    if not overall:

        overall.append(
            "Your resume currently provides evidence "
            "for the detected job skills."
        )

    return {
        "strengthen": strengthen,
        "improve": improve,
        "missing": missing_recommendations,
        "overall": overall,
    }