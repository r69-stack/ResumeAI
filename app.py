import os
import tempfile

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
# HEADER
# ============================================================

st.title("📄 ResumeAI")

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

    st.header("⚙️ ResumeAI")

    st.write(
        "Analyze your resume against a specific "
        "job description."
    )

    st.divider()

    st.info(
        "ResumeAI compares your skills, analyzes "
        "semantic similarity, checks resume evidence, "
        "and provides actionable recommendations."
    )


# ============================================================
# INPUT SECTION
# ============================================================

col1, col2 = st.columns(2)


# ------------------------------------------------------------
# RESUME UPLOAD
# ------------------------------------------------------------

with col1:

    st.subheader("📄 Upload Resume")

    uploaded_resume = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_uploader",
    )


# ------------------------------------------------------------
# JOB DESCRIPTION
# ------------------------------------------------------------

with col2:

    st.subheader("💼 Job Description")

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
    # INPUT VALIDATION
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

    # ========================================================
    # TEMP FILE PATHS
    # ========================================================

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
        # RUN ANALYSIS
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
        # SCORE SECTION
        # ====================================================

        st.divider()

        st.header(
            "🎯 Job Match Score"
        )

        score = result.get(
            "score",
            {},
        )

        final_score = float(
            score.get(
                "final_score",
                0,
            )
        )

        required_match = float(
            score.get(
                "required_match",
                0,
            )
        )

        preferred_match = float(
            score.get(
                "preferred_match",
                0,
            )
        )

        general_match = float(
            score.get(
                "general_match",
                0,
            )
        )

        semantic_match = float(
            score.get(
                "semantic_match",
                0,
            )
        )

        # ----------------------------------------------------
        # Score cards
        # ----------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Overall Match",
                f"{final_score:.2f}%",
            )

        with col2:

            st.metric(
                "Required Skills",
                f"{required_match:.2f}%",
            )

        with col3:

            st.metric(
                "General Skills",
                f"{general_match:.2f}%",
            )

        with col4:

            st.metric(
                "Semantic Match",
                f"{semantic_match:.2f}%",
            )

        # ====================================================
        # REQUIRED SKILLS
        # ====================================================

        st.divider()

        st.header(
            "📌 Required Skills"
        )

        weighted = result.get(
            "weighted_skills",
            {},
        )

        required_matched = weighted.get(
            "required_matched",
            [],
        )

        required_missing = weighted.get(
            "required_missing",
            [],
        )

        if required_matched:

            st.subheader(
                "### ✅ Matched Required Skills"
            )

            for skill in required_matched:

                st.success(
                    f"✓ {skill.title()}"
                )

        else:

            st.info(
                "No required skills were detected "
                "in the job description."
            )

        if required_missing:

            st.subheader(
                "### ⚠️ Missing Required Skills"
            )

            for skill in required_missing:

                st.warning(
                    f"✗ {skill.title()}"
                )

        elif required_matched:

            st.success(
                "No required skills are missing!"
            )

        # ====================================================
        # PREFERRED SKILLS
        # ====================================================

        st.divider()

        st.header(
            "⭐ Preferred Skills"
        )

        preferred_matched = weighted.get(
            "preferred_matched",
            [],
        )

        preferred_missing = weighted.get(
            "preferred_missing",
            [],
        )

        if preferred_matched:

            st.subheader(
                "### ✅ Matched Preferred Skills"
            )

            for skill in preferred_matched:

                st.success(
                    f"✓ {skill.title()}"
                )

        else:

            st.info(
                "No preferred skills were detected "
                "in the job description."
            )

        if preferred_missing:

            st.subheader(
                "### ⚠️ Missing Preferred Skills"
            )

            for skill in preferred_missing:

                st.warning(
                    f"✗ {skill.title()}"
                )

        elif preferred_matched:

            st.success(
                "No preferred skills are missing!"
            )

        # ====================================================
        # GENERAL SKILLS
        # ====================================================

        st.divider()

        st.header(
            "🔍 General Job Skills"
        )

        general_matched = weighted.get(
            "general_matched",
            [],
        )

        general_missing = weighted.get(
            "general_missing",
            [],
        )

        col1, col2 = st.columns(2)

        # ----------------------------------------------------
        # GENERAL MATCHED
        # ----------------------------------------------------

        with col1:

            st.subheader(
                "### ✅ Matched Skills"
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

        # ----------------------------------------------------
        # GENERAL MISSING
        # ----------------------------------------------------

        with col2:

            st.subheader(
                "### ❌ Missing Skills"
            )

            if general_missing:

                for skill in general_missing:

                    st.error(
                        f"✗ {skill.title()}"
                    )

            else:

                st.success(
                    "No general skills are missing!"
                )

        # ====================================================
        # EVIDENCE ANALYSIS
        # ====================================================

        st.divider()

        st.header(
            "🔎 Resume Evidence Analysis"
        )

        st.write(
            "ResumeAI checks whether the skills requested "
            "by the job are actually supported by evidence "
            "in your resume."
        )

        evidence = result.get(
            "evidence_analysis",
            {},
        )

        strong = evidence.get(
            "strong",
            [],
        )

        mentioned = evidence.get(
            "mentioned",
            [],
        )

        missing = evidence.get(
            "missing",
            [],
        )

        # ----------------------------------------------------
        # STRONG EVIDENCE
        # ----------------------------------------------------

        st.subheader(
            "🟢 Strong Evidence"
        )

        if strong:

            for item in strong:

                skill = item.get(
                    "skill",
                    "Unknown",
                )

                evidence_lines = item.get(
                    "evidence",
                    [],
                )

                with st.expander(
                    f"🟢 {skill.title()} — Strong Evidence"
                ):

                    st.success(
                        "Concrete evidence of this skill "
                        "was found in your resume."
                    )

                    if evidence_lines:

                        st.write(
                            "Evidence found:"
                        )

                        for line in evidence_lines:

                            st.markdown(
                                f"📌 {line}"
                            )

        else:

            st.info(
                "No skills with strong evidence detected."
            )

        # ----------------------------------------------------
        # MENTIONED SKILLS
        # ----------------------------------------------------

        st.subheader(
            "🟡 Mentioned Skills"
        )

        if mentioned:

            for item in mentioned:

                skill = item.get(
                    "skill",
                    "Unknown",
                )

                evidence_lines = item.get(
                    "evidence",
                    [],
                )

                with st.expander(
                    f"🟡 {skill.title()} — Mentioned"
                ):

                    st.warning(
                        "This skill appears in your resume, "
                        "but strong practical evidence was "
                        "not detected."
                    )

                    if evidence_lines:

                        st.write(
                            "Evidence found:"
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
        # MISSING EVIDENCE
        # ----------------------------------------------------

        st.subheader(
            "🔴 Missing Evidence"
        )

        if missing:

            for item in missing:

                skill = item.get(
                    "skill",
                    "Unknown",
                )

                st.error(
                    f"❌ {skill.title()} — "
                    "No evidence found in resume"
                )

        else:

            st.success(
                "Every detected job skill has "
                "some evidence in the resume."
            )

        # ====================================================
        # RESUME IMPROVEMENT RECOMMENDATIONS
        # ====================================================

        st.divider()

        st.header(
            "💡 How to Improve Your Resume"
        )

        st.write(
            "ResumeAI identifies areas where your resume "
            "could better match the target job."
        )

        recommendations = result.get(
            "recommendations",
            {},
        )

        overall_recommendations = recommendations.get(
            "overall",
            [],
        )

        improve_recommendations = recommendations.get(
            "improve",
            [],
        )

        missing_recommendations = recommendations.get(
            "missing",
            [],
        )

        # ----------------------------------------------------
        # OVERALL RECOMMENDATIONS
        # ----------------------------------------------------

        if overall_recommendations:

            st.subheader(
                "🎯 Overall Recommendations"
            )

            for recommendation in overall_recommendations:

                st.info(
                    recommendation
                )

        # ----------------------------------------------------
        # STRENGTHEN EXISTING SKILLS
        # ----------------------------------------------------

        if improve_recommendations:

            st.subheader(
                "🟡 Strengthen Existing Skills"
            )

            for item in improve_recommendations:

                skill = item.get(
                    "skill",
                    "Unknown",
                )

                action = item.get(
                    "action",
                    "",
                )

                with st.expander(
                    f"🟡 {skill.title()}"
                ):

                    st.write(
                        action
                    )

        # ----------------------------------------------------
        # MISSING SKILLS
        # ----------------------------------------------------

        if missing_recommendations:

            st.subheader(
                "🔴 Missing Skills"
            )

            for item in missing_recommendations:

                skill = item.get(
                    "skill",
                    "Unknown",
                )

                action = item.get(
                    "action",
                    "",
                )

                with st.expander(
                    f"🔴 {skill.title()}"
                ):

                    st.write(
                        action
                    )

                    st.caption(
                        "⚠️ Only add this skill if you "
                        "genuinely have the required "
                        "experience."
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
            {},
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
                "No resume skills were detected."
            )

        # ====================================================
        # JOB DESCRIPTION SKILLS
        # ====================================================

        st.divider()

        st.header(
            "💼 Skills Detected in Job Description"
        )

        job_analysis = result.get(
            "job_analysis",
            {},
        )

        required_skills = job_analysis.get(
            "required",
            [],
        )

        preferred_skills = job_analysis.get(
            "preferred",
            [],
        )

        general_skills = job_analysis.get(
            "general",
            [],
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

        if not (
            required_skills
            or preferred_skills
            or general_skills
        ):

            st.info(
                "No skills were detected in the "
                "job description."
            )

        # ====================================================
        # SEMANTIC MATCH
        # ====================================================

        st.divider()

        st.header(
            "🧠 Semantic Resume–Job Similarity"
        )

        st.progress(
            min(
                max(
                    semantic_match / 100.0,
                    0.0,
                ),
                1.0,
            )
        )

        st.write(
            f"Semantic similarity: "
            f"**{semantic_match:.2f}%**"
        )

        st.caption(
            "This compares the meaning and context "
            "of the resume and job description rather "
            "than relying only on exact keywords."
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
                "reasonable alignment, but there are "
                "some areas to improve."
            )

        else:

            st.error(
                "🔴 Low Match — There are significant "
                "gaps between your resume and this role."
            )

        # ====================================================
        # ANALYSIS DATA
        # ====================================================

        with st.expander(
            "🔧 View Analysis Data"
        ):

            st.json(
                {
                    "score": result.get(
                        "score",
                        {},
                    ),

                    "job_analysis": result.get(
                        "job_analysis",
                        {},
                    ),

                    "weighted_skills": result.get(
                        "weighted_skills",
                        {},
                    ),

                    "evidence_analysis": result.get(
                        "evidence_analysis",
                        {},
                    ),

                    "recommendations": result.get(
                        "recommendations",
                        {},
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
    # CLEANUP TEMPORARY FILES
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