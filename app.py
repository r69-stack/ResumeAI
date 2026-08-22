import os
import tempfile
from datetime import datetime

import streamlit as st

from src.pipeline import analyze_resume_against_job


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ResumeAI",
    page_icon="📄",
    layout="wide",
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def safe_percentage(value):
    """Convert a score to a safe percentage between 0 and 100."""
    try:
        value = float(value)
    except (TypeError, ValueError):
        value = 0.0

    return min(max(value, 0.0), 100.0)


def create_analysis_report(
    result,
    resume_name,
):
    """Create a downloadable text report."""

    score = result.get("score", {})

    final_score = safe_percentage(
        score.get("final_score", 0)
    )

    required_match = safe_percentage(
        score.get("required_match", 0)
    )

    preferred_match = safe_percentage(
        score.get("preferred_match", 0)
    )

    general_match = safe_percentage(
        score.get("general_match", 0)
    )

    semantic_match = safe_percentage(
        score.get("semantic_match", 0)
    )

    evidence = result.get(
        "evidence_analysis",
        {}
    )

    strong = evidence.get(
        "strong",
        []
    )

    mentioned = evidence.get(
        "mentioned",
        []
    )

    missing = evidence.get(
        "missing",
        []
    )

    weighted = result.get(
        "weighted_skills",
        {}
    )

    required_matched = weighted.get(
        "required_matched",
        []
    )

    required_missing = weighted.get(
        "required_missing",
        []
    )

    preferred_matched = weighted.get(
        "preferred_matched",
        []
    )

    preferred_missing = weighted.get(
        "preferred_missing",
        []
    )

    general_matched = weighted.get(
        "general_matched",
        []
    )

    general_missing = weighted.get(
        "general_missing",
        []
    )

    recommendations = result.get(
        "recommendations",
        {}
    )

    overall_recommendations = recommendations.get(
        "overall",
        []
    )

    improve_recommendations = recommendations.get(
        "improve",
        []
    )

    missing_recommendations = recommendations.get(
        "missing",
        []
    )

    report_lines = []

    report_lines.append(
        "=" * 70
    )

    report_lines.append(
        "RESUMEAI - AI RESUME ANALYSIS REPORT"
    )

    report_lines.append(
        "=" * 70
    )

    report_lines.append("")

    report_lines.append(
        f"Resume: {resume_name}"
    )

    report_lines.append(
        "Generated: "
        + datetime.now().strftime(
            "%d %B %Y, %I:%M %p"
        )
    )

    report_lines.append("")

    # ========================================================
    # OVERALL SCORE
    # ========================================================

    report_lines.append(
        "1. OVERALL MATCH"
    )

    report_lines.append(
        "-" * 70
    )

    report_lines.append(
        f"Overall Match: {final_score:.2f}%"
    )

    report_lines.append(
        f"Required Skills: {required_match:.2f}%"
    )

    report_lines.append(
        f"Preferred Skills: {preferred_match:.2f}%"
    )

    report_lines.append(
        f"General Skills: {general_match:.2f}%"
    )

    report_lines.append(
        f"Semantic Match: {semantic_match:.2f}%"
    )

    report_lines.append("")

    if final_score >= 80:

        report_lines.append(
            "Assessment: STRONG MATCH"
        )

    elif final_score >= 60:

        report_lines.append(
            "Assessment: MODERATE MATCH"
        )

    else:

        report_lines.append(
            "Assessment: LOW MATCH"
        )

    report_lines.append("")

    # ========================================================
    # REQUIRED SKILLS
    # ========================================================

    report_lines.append(
        "2. REQUIRED SKILLS"
    )

    report_lines.append(
        "-" * 70
    )

    report_lines.append(
        "Matched Required Skills:"
    )

    if required_matched:

        for skill in required_matched:

            report_lines.append(
                f"  [MATCHED] {skill}"
            )

    else:

        report_lines.append(
            "  None detected."
        )

    report_lines.append("")

    report_lines.append(
        "Missing Required Skills:"
    )

    if required_missing:

        for skill in required_missing:

            report_lines.append(
                f"  [MISSING] {skill}"
            )

    else:

        report_lines.append(
            "  None."
        )

    report_lines.append("")

    # ========================================================
    # PREFERRED SKILLS
    # ========================================================

    report_lines.append(
        "3. PREFERRED SKILLS"
    )

    report_lines.append(
        "-" * 70
    )

    report_lines.append(
        "Matched Preferred Skills:"
    )

    if preferred_matched:

        for skill in preferred_matched:

            report_lines.append(
                f"  [MATCHED] {skill}"
            )

    else:

        report_lines.append(
            "  None detected."
        )

    report_lines.append("")

    report_lines.append(
        "Missing Preferred Skills:"
    )

    if preferred_missing:

        for skill in preferred_missing:

            report_lines.append(
                f"  [MISSING] {skill}"
            )

    else:

        report_lines.append(
            "  None."
        )

    report_lines.append("")

    # ========================================================
    # GENERAL SKILLS
    # ========================================================

    report_lines.append(
        "4. GENERAL JOB SKILLS"
    )

    report_lines.append(
        "-" * 70
    )

    report_lines.append(
        "Matched Skills:"
    )

    if general_matched:

        for skill in general_matched:

            report_lines.append(
                f"  [MATCHED] {skill}"
            )

    else:

        report_lines.append(
            "  None."
        )

    report_lines.append("")

    report_lines.append(
        "Missing Skills:"
    )

    if general_missing:

        for skill in general_missing:

            report_lines.append(
                f"  [MISSING] {skill}"
            )

    else:

        report_lines.append(
            "  None."
        )

    report_lines.append("")

    # ========================================================
    # EVIDENCE
    # ========================================================

    report_lines.append(
        "5. RESUME EVIDENCE"
    )

    report_lines.append(
        "-" * 70
    )

    report_lines.append(
        f"Strong Evidence: {len(strong)}"
    )

    report_lines.append(
        f"Mentioned Skills: {len(mentioned)}"
    )

    report_lines.append(
        f"Missing Evidence: {len(missing)}"
    )

    report_lines.append("")

    if strong:

        report_lines.append(
            "STRONG EVIDENCE:"
        )

        for item in strong:

            skill = item.get(
                "skill",
                "Unknown"
            )

            report_lines.append(
                f"\n  {skill}"
            )

            evidence_lines = item.get(
                "evidence",
                []
            )

            for evidence_line in evidence_lines:

                report_lines.append(
                    f"    - {evidence_line}"
                )

    report_lines.append("")

    if mentioned:

        report_lines.append(
            "MENTIONED SKILLS:"
        )

        for item in mentioned:

            skill = item.get(
                "skill",
                "Unknown"
            )

            report_lines.append(
                f"\n  {skill}"
            )

            evidence_lines = item.get(
                "evidence",
                []
            )

            for evidence_line in evidence_lines:

                report_lines.append(
                    f"    - {evidence_line}"
                )

    report_lines.append("")

    if missing:

        report_lines.append(
            "MISSING EVIDENCE:"
        )

        for item in missing:

            skill = item.get(
                "skill",
                "Unknown"
            )

            report_lines.append(
                f"  - {skill}"
            )

    report_lines.append("")

    # ========================================================
    # RECOMMENDATIONS
    # ========================================================

    report_lines.append(
        "6. RECOMMENDATIONS"
    )

    report_lines.append(
        "-" * 70
    )

    if overall_recommendations:

        report_lines.append(
            "OVERALL:"
        )

        for recommendation in overall_recommendations:

            report_lines.append(
                f"  - {recommendation}"
            )

        report_lines.append("")

    if improve_recommendations:

        report_lines.append(
            "SKILLS TO STRENGTHEN:"
        )

        for item in improve_recommendations:

            skill = item.get(
                "skill",
                "Unknown"
            )

            action = item.get(
                "action",
                ""
            )

            report_lines.append(
                f"  - {skill}: {action}"
            )

        report_lines.append("")

    if missing_recommendations:

        report_lines.append(
            "MISSING SKILLS:"
        )

        for item in missing_recommendations:

            skill = item.get(
                "skill",
                "Unknown"
            )

            action = item.get(
                "action",
                ""
            )

            report_lines.append(
                f"  - {skill}: {action}"
            )

    report_lines.append("")

    report_lines.append(
        "=" * 70
    )

    report_lines.append(
        "Generated by ResumeAI"
    )

    report_lines.append(
        "=" * 70
    )

    return "\n".join(
        report_lines
    )


# ============================================================
# HEADER
# ============================================================

st.title(
    "📄 ResumeAI"
)

st.subheader(
    "AI Resume Analyzer & Job Matcher"
)

st.write(
    "Upload your resume and paste a job description "
    "to analyze your compatibility with the role."
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header(
        "⚙️ ResumeAI"
    )

    st.write(
        "Analyze your resume against a specific "
        "job description."
    )

    st.divider()

    st.info(
        "ResumeAI compares skills, analyzes semantic "
        "similarity, checks resume evidence, and "
        "provides actionable recommendations."
    )


# ============================================================
# INPUT SECTION
# ============================================================

col1, col2 = st.columns(2)


with col1:

    st.subheader(
        "📄 Upload Resume"
    )

    uploaded_resume = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_uploader",
    )


with col2:

    st.subheader(
        "💼 Job Description"
    )

    job_description = st.text_area(
        "Paste the job description here",
        height=250,
        placeholder=(
            "Paste the complete job description here..."
        ),
    )


# ============================================================
# ANALYZE BUTTON
# ============================================================

analyze_button = st.button(
    "🚀 Analyze Resume",
    type="primary",
    use_container_width=True,
)


# ============================================================
# ANALYSIS
# ============================================================

if analyze_button:

    # ========================================================
    # VALIDATION
    # ========================================================

    if uploaded_resume is None:

        st.error(
            "Please upload a PDF resume."
        )

        st.stop()

    if not job_description.strip():

        st.error(
            "Please enter a job description."
        )

        st.stop()

    temp_resume_path = None
    temp_job_path = None

    try:

        # ====================================================
        # SAVE RESUME TEMPORARILY
        # ====================================================

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf",
        ) as resume_file:

            resume_file.write(
                uploaded_resume.getbuffer()
            )

            temp_resume_path = resume_file.name

        # ====================================================
        # SAVE JOB DESCRIPTION TEMPORARILY
        # ====================================================

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".txt",
            mode="w",
            encoding="utf-8",
        ) as job_file:

            job_file.write(
                job_description
            )

            temp_job_path = job_file.name

        # ====================================================
        # ANALYZE
        # ====================================================

        with st.spinner(
            "🔎 Analyzing resume..."
        ):

            result = analyze_resume_against_job(
                temp_resume_path,
                temp_job_path,
            )

        st.success(
            "Resume analysis completed successfully!"
        )

        # ====================================================
        # SCORE
        # ====================================================

        score = result.get(
            "score",
            {}
        )

        final_score = safe_percentage(
            score.get(
                "final_score",
                0
            )
        )

        required_match = safe_percentage(
            score.get(
                "required_match",
                0
            )
        )

        preferred_match = safe_percentage(
            score.get(
                "preferred_match",
                0
            )
        )

        general_match = safe_percentage(
            score.get(
                "general_match",
                0
            )
        )

        semantic_match = safe_percentage(
            score.get(
                "semantic_match",
                0
            )
        )

        # ====================================================
        # EVIDENCE
        # ====================================================

        evidence = result.get(
            "evidence_analysis",
            {}
        )

        strong = evidence.get(
            "strong",
            []
        )

        mentioned = evidence.get(
            "mentioned",
            []
        )

        missing = evidence.get(
            "missing",
            []
        )

        # ====================================================
        # WEIGHTED SKILLS
        # ====================================================

        weighted = result.get(
            "weighted_skills",
            {}
        )

        required_matched = weighted.get(
            "required_matched",
            []
        )

        required_missing = weighted.get(
            "required_missing",
            []
        )

        preferred_matched = weighted.get(
            "preferred_matched",
            []
        )

        preferred_missing = weighted.get(
            "preferred_missing",
            []
        )

        general_matched = weighted.get(
            "general_matched",
            []
        )

        general_missing = weighted.get(
            "general_missing",
            []
        )

        # ====================================================
        # DASHBOARD
        # ====================================================

        st.divider()

        st.header(
            "🎯 Job Match Score"
        )

        st.metric(
            "Overall Match",
            f"{final_score:.2f}%"
        )

        st.progress(
            final_score / 100
        )

        if final_score >= 80:

            st.success(
                "🟢 Strong Match"
            )

        elif final_score >= 60:

            st.warning(
                "🟡 Moderate Match"
            )

        else:

            st.error(
                "🔴 Low Match"
            )

        # ====================================================
        # SCORE BREAKDOWN
        # ====================================================

        st.subheader(
            "📊 Score Breakdown"
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Required Skills",
                f"{required_match:.2f}%"
            )

            st.progress(
                required_match / 100
            )

        with col2:

            st.metric(
                "Preferred Skills",
                f"{preferred_match:.2f}%"
            )

            st.progress(
                preferred_match / 100
            )

        with col3:

            st.metric(
                "General Skills",
                f"{general_match:.2f}%"
            )

            st.progress(
                general_match / 100
            )

        with col4:

            st.metric(
                "Semantic Match",
                f"{semantic_match:.2f}%"
            )

            st.progress(
                semantic_match / 100
            )

        # ====================================================
        # EVIDENCE SUMMARY
        # ====================================================

        st.subheader(
            "🔎 Resume Evidence Summary"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "🟢 Strong Evidence",
                len(strong)
            )

        with col2:

            st.metric(
                "🟡 Mentioned",
                len(mentioned)
            )

        with col3:

            st.metric(
                "🔴 Missing",
                len(missing)
            )

        # ====================================================
        # REQUIRED SKILLS
        # ====================================================

        st.divider()

        st.header(
            "📌 Required Skills"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader(
                "✅ Matched Required Skills"
            )

            if required_matched:

                for skill in required_matched:

                    st.success(
                        f"✓ {skill.title()}"
                    )

            else:

                st.info(
                    "No required skills matched."
                )

        with col2:

            st.subheader(
                "⚠️ Missing Required Skills"
            )

            if required_missing:

                for skill in required_missing:

                    st.warning(
                        f"✗ {skill.title()}"
                    )

            else:

                st.success(
                    "No required skills missing."
                )

        # ====================================================
        # PREFERRED SKILLS
        # ====================================================

        st.divider()

        st.header(
            "⭐ Preferred Skills"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader(
                "✅ Matched Preferred Skills"
            )

            if preferred_matched:

                for skill in preferred_matched:

                    st.success(
                        f"✓ {skill.title()}"
                    )

            else:

                st.info(
                    "No preferred skills matched."
                )

        with col2:

            st.subheader(
                "⚠️ Missing Preferred Skills"
            )

            if preferred_missing:

                for skill in preferred_missing:

                    st.warning(
                        f"✗ {skill.title()}"
                    )

            else:

                st.success(
                    "No preferred skills missing."
                )

        # ====================================================
        # GENERAL SKILLS
        # ====================================================

        st.divider()

        st.header(
            "🔍 General Job Skills"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader(
                "✅ Matched Skills"
            )

            if general_matched:

                for skill in general_matched:

                    st.success(
                        f"✓ {skill.title()}"
                    )

            else:

                st.info(
                    "No general skills matched."
                )

        with col2:

            st.subheader(
                "❌ Missing Skills"
            )

            if general_missing:

                for skill in general_missing:

                    st.error(
                        f"✗ {skill.title()}"
                    )

            else:

                st.success(
                    "No general skills missing."
                )

        # ====================================================
        # EVIDENCE ANALYSIS
        # ====================================================

        st.divider()

        st.header(
            "🔎 Resume Evidence Analysis"
        )

        # ----------------------------------------------------
        # STRONG
        # ----------------------------------------------------

        st.subheader(
            "🟢 Strong Evidence"
        )

        if strong:

            for item in strong:

                skill = item.get(
                    "skill",
                    "Unknown"
                )

                evidence_lines = item.get(
                    "evidence",
                    []
                )

                with st.expander(
                    f"🟢 {skill.title()}"
                ):

                    st.success(
                        "Strong practical evidence "
                        "was detected."
                    )

                    for line in evidence_lines:

                        st.markdown(
                            f"📌 {line}"
                        )

        else:

            st.info(
                "No strong evidence detected."
            )

        # ----------------------------------------------------
        # MENTIONED
        # ----------------------------------------------------

        st.subheader(
            "🟡 Mentioned Skills"
        )

        if mentioned:

            for item in mentioned:

                skill = item.get(
                    "skill",
                    "Unknown"
                )

                evidence_lines = item.get(
                    "evidence",
                    []
                )

                with st.expander(
                    f"🟡 {skill.title()}"
                ):

                    st.warning(
                        "The skill is mentioned, "
                        "but stronger practical evidence "
                        "could improve the resume."
                    )

                    for line in evidence_lines:

                        st.markdown(
                            f"📌 {line}"
                        )

        else:

            st.info(
                "No merely-mentioned skills detected."
            )

        # ----------------------------------------------------
        # MISSING
        # ----------------------------------------------------

        st.subheader(
            "🔴 Missing Evidence"
        )

        if missing:

            for item in missing:

                skill = item.get(
                    "skill",
                    "Unknown"
                )

                st.error(
                    f"❌ {skill.title()} — "
                    "No evidence found in resume."
                )

        else:

            st.success(
                "No missing evidence detected."
            )

        # ====================================================
        # RECOMMENDATIONS
        # ====================================================

        st.divider()

        st.header(
            "💡 How to Improve Your Resume"
        )

        recommendations = result.get(
            "recommendations",
            {}
        )

        overall_recommendations = recommendations.get(
            "overall",
            []
        )

        improve_recommendations = recommendations.get(
            "improve",
            []
        )

        missing_recommendations = recommendations.get(
            "missing",
            []
        )

        if overall_recommendations:

            st.subheader(
                "🎯 Overall Recommendations"
            )

            for recommendation in overall_recommendations:

                st.info(
                    recommendation
                )

        if improve_recommendations:

            st.subheader(
                "🟡 Skills to Strengthen"
            )

            for item in improve_recommendations:

                skill = item.get(
                    "skill",
                    "Unknown"
                )

                action = item.get(
                    "action",
                    ""
                )

                with st.expander(
                    f"🟡 {skill.title()}"
                ):

                    st.write(
                        action
                    )

        if missing_recommendations:

            st.subheader(
                "🔴 Missing Skills"
            )

            for item in missing_recommendations:

                skill = item.get(
                    "skill",
                    "Unknown"
                )

                action = item.get(
                    "action",
                    ""
                )

                with st.expander(
                    f"🔴 {skill.title()}"
                ):

                    st.write(
                        action
                    )

                    st.caption(
                        "Only add this skill if you "
                        "genuinely have experience with it."
                    )

        # ====================================================
        # RESUME SKILLS
        # ====================================================

        st.divider()

        st.header(
            "🧠 Skills Detected in Your Resume"
        )

        resume_skills = result.get(
            "resume_skills",
            {}
        )

        if resume_skills:

            for category, skills in resume_skills.items():

                if not skills:
                    continue

                category_name = (
                    category
                    .replace("_", " ")
                    .title()
                )

                st.subheader(
                    category_name
                )

                st.write(
                    ", ".join(skills)
                )

        else:

            st.info(
                "No resume skills detected."
            )

        # ====================================================
        # JOB SKILLS
        # ====================================================

        st.divider()

        st.header(
            "💼 Skills Detected in Job Description"
        )

        job_analysis = result.get(
            "job_analysis",
            {}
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

        if required_skills:

            st.subheader(
                "🔴 Required"
            )

            st.write(
                ", ".join(required_skills)
            )

        if preferred_skills:

            st.subheader(
                "⭐ Preferred"
            )

            st.write(
                ", ".join(preferred_skills)
            )

        if general_skills:

            st.subheader(
                "🔍 General"
            )

            st.write(
                ", ".join(general_skills)
            )

        # ====================================================
        # SEMANTIC MATCH
        # ====================================================

        st.divider()

        st.header(
            "🧠 Semantic Resume–Job Similarity"
        )

        st.progress(
            semantic_match / 100
        )

        st.write(
            f"Semantic similarity: "
            f"**{semantic_match:.2f}%**"
        )

        st.caption(
            "Semantic matching evaluates the contextual "
            "similarity between the resume and job "
            "description rather than relying only on "
            "exact keywords."
        )

        # ====================================================
        # APPLICATION ASSESSMENT
        # ====================================================

        st.divider()

        st.header(
            "📊 Application Assessment"
        )

        if final_score >= 80:

            st.success(
                "🟢 Strong Match — Your resume aligns "
                "well with this role."
            )

        elif final_score >= 60:

            st.warning(
                "🟡 Moderate Match — Your resume has "
                "reasonable alignment, but some areas "
                "could be improved."
            )

        else:

            st.error(
                "🔴 Low Match — There are significant "
                "gaps between your resume and this role."
            )

        # ====================================================
        # DOWNLOADABLE REPORT
        # ====================================================

        st.divider()

        st.header(
            "📥 Download Analysis Report"
        )

        report = create_analysis_report(
            result,
            uploaded_resume.name,
        )

        st.download_button(
            label="⬇️ Download ResumeAI Report",
            data=report,
            file_name="ResumeAI_Analysis_Report.txt",
            mime="text/plain",
            use_container_width=True,
        )

        st.caption(
            "The report contains your match score, "
            "skill analysis, evidence, missing skills, "
            "and recommendations."
        )

        # ====================================================
        # RAW DATA
        # ====================================================

        with st.expander(
            "🔧 View Analysis Data"
        ):

            st.json(
                {
                    "score": result.get(
                        "score",
                        {}
                    ),
                    "job_analysis": result.get(
                        "job_analysis",
                        {}
                    ),
                    "weighted_skills": result.get(
                        "weighted_skills",
                        {}
                    ),
                    "evidence_analysis": result.get(
                        "evidence_analysis",
                        {}
                    ),
                    "recommendations": result.get(
                        "recommendations",
                        {}
                    ),
                }
            )

    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except Exception as error:

        st.error(
            "❌ Analysis failed."
        )

        st.exception(
            error
        )

    # ========================================================
    # CLEANUP
    # ========================================================

    finally:

        if temp_resume_path:

            try:

                os.remove(
                    temp_resume_path
                )

            except OSError:

                pass

        if temp_job_path:

            try:

                os.remove(
                    temp_job_path
                )

            except OSError:

                pass