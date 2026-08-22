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
    initial_sidebar_state="expanded",
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 0;
    }

    .subtitle {
        text-align: center;
        color: #777;
        font-size: 18px;
        margin-bottom: 25px;
    }

    .score-card {
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        border: 1px solid #ddd;
        margin-bottom: 10px;
    }

    .score-number {
        font-size: 30px;
        font-weight: 700;
    }

    .footer {
        text-align: center;
        color: #777;
        font-size: 13px;
        padding: 25px 0 10px 0;
    }

    .skill-success {
        padding: 5px 0;
    }

    .skill-missing {
        padding: 5px 0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">📄 ResumeAI</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">AI Resume Analyzer & Job Matcher</div>',
    unsafe_allow_html=True,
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
        "ResumeAI compares skills, analyzes semantic "
        "similarity, checks resume evidence, and "
        "provides actionable recommendations."
    )

    st.divider()

    st.markdown(
        """
        <div style="text-align:center; color:#777; font-size:13px;">
            Designed & Developed by<br>
            <b>Rohit Prasad</b>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# INPUT SECTION
# ============================================================

col1, col2 = st.columns(2)


with col1:

    st.subheader("📄 Upload Resume")

    uploaded_resume = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_uploader",
    )


with col2:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=250,
        placeholder=(
            "Paste the complete job description here..."
        ),
        key="job_description_input",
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
            "Please paste a job description."
        )

        st.stop()


    # ========================================================
    # TEMPORARY RESUME FILE
    # ========================================================

    temp_resume_path = None
    temp_job_path = None

    try:

        # ----------------------------------------------------
        # Save uploaded resume temporarily
        # ----------------------------------------------------

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf",
        ) as temp_resume:

            temp_resume.write(
                uploaded_resume.getbuffer()
            )

            temp_resume_path = temp_resume.name


        # ----------------------------------------------------
        # Save job description temporarily
        # ----------------------------------------------------

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".txt",
            mode="w",
            encoding="utf-8",
        ) as temp_job:

            temp_job.write(
                job_description
            )

            temp_job_path = temp_job.name


        # ====================================================
        # RUN ANALYSIS
        # ====================================================

        with st.spinner(
            "🔍 Analyzing your resume..."
        ):

            result = analyze_resume_against_job(
                temp_resume_path,
                temp_job_path,
            )


        # ====================================================
        # SUCCESS MESSAGE
        # ====================================================

        st.success(
            "Resume analysis completed successfully!"
        )


        # ====================================================
        # SCORE SECTION
        # ====================================================

        st.markdown("## 🎯 Job Match Score")

        score = result.get(
            "score",
            {},
        )

        final_score = score.get(
            "final_score",
            0,
        )

        required_match = score.get(
            "required_match",
            0,
        )

        preferred_match = score.get(
            "preferred_match",
            0,
        )

        semantic_match = score.get(
            "semantic_match",
            0,
        )


        # ----------------------------------------------------
        # Score Cards
        # ----------------------------------------------------

        score_col1, score_col2, score_col3, score_col4 = st.columns(
            4
        )


        with score_col1:

            st.metric(
                "Overall Match",
                f"{final_score:.2f}%",
            )


        with score_col2:

            st.metric(
                "Required Skills",
                f"{required_match:.2f}%",
            )


        with score_col3:

            st.metric(
                "General / Preferred",
                f"{preferred_match:.2f}%",
            )


        with score_col4:

            st.metric(
                "Semantic Match",
                f"{semantic_match:.2f}%",
            )


        # ====================================================
        # REQUIRED SKILLS
        # ====================================================

        st.markdown("## 📌 Required Skills")

        required_col1, required_col2 = st.columns(2)


        with required_col1:

            st.markdown(
                "### ✅ Matched Required Skills"
            )

            matched_required = score.get(
                "required_matched",
                [],
            )

            if matched_required:

                for skill in matched_required:

                    st.markdown(
                        f"✓ **{skill.title()}**"
                    )

            else:

                st.info(
                    "No required skills were detected "
                    "in the job description."
                )


        with required_col2:

            st.markdown(
                "### ⚠️ Missing Required Skills"
            )

            missing_required = score.get(
                "required_missing",
                [],
            )

            if missing_required:

                for skill in missing_required:

                    st.markdown(
                        f"✗ **{skill.title()}**"
                    )

            else:

                st.info(
                    "No required skills are missing."
                )


        # ====================================================
        # PREFERRED SKILLS
        # ====================================================

        st.markdown("## ⭐ Preferred Skills")

        preferred_col1, preferred_col2 = st.columns(2)


        with preferred_col1:

            st.markdown(
                "### ✅ Matched Preferred Skills"
            )

            matched_preferred = score.get(
                "preferred_matched",
                [],
            )

            if matched_preferred:

                for skill in matched_preferred:

                    st.markdown(
                        f"✓ **{skill.title()}**"
                    )

            else:

                st.info(
                    "No preferred skills were detected "
                    "in the job description."
                )


        with preferred_col2:

            st.markdown(
                "### 💡 Missing Preferred Skills"
            )

            missing_preferred = score.get(
                "preferred_missing",
                [],
            )

            if missing_preferred:

                for skill in missing_preferred:

                    st.markdown(
                        f"✗ **{skill.title()}**"
                    )

            else:

                st.info(
                    "No preferred skills are missing."
                )


        # ====================================================
        # GENERAL JOB SKILLS
        # ====================================================

        general_job_skills = result.get(
            "general_job_skills",
            {},
        )

        if general_job_skills:

            st.markdown(
                "## 🔍 General Job Skills"
            )

            general_col1, general_col2 = st.columns(2)


            with general_col1:

                st.markdown(
                    "### ✅ Matched Skills"
                )

                general_matched = (
                    general_job_skills.get(
                        "matched",
                        [],
                    )
                )

                if general_matched:

                    for skill in general_matched:

                        st.markdown(
                            f"✓ **{skill}**"
                        )

                else:

                    st.info(
                        "No general skills matched."
                    )


            with general_col2:

                st.markdown(
                    "### ❌ Missing Skills"
                )

                general_missing = (
                    general_job_skills.get(
                        "missing",
                        [],
                    )
                )

                if general_missing:

                    for skill in general_missing:

                        st.markdown(
                            f"✗ **{skill}**"
                        )

                else:

                    st.info(
                        "No general skills missing."
                    )


        # ====================================================
        # EVIDENCE ANALYSIS
        # ====================================================

        evidence_analysis = result.get(
            "evidence_analysis",
            {},
        )

        if evidence_analysis:

            st.markdown(
                "## 🧾 Resume Evidence Analysis"
            )


            explicit = evidence_analysis.get(
                "explicit",
                [],
            )

            partial = evidence_analysis.get(
                "partial",
                [],
            )

            missing = evidence_analysis.get(
                "missing",
                [],
            )


            if explicit:

                st.markdown(
                    "### 💪 Strong Evidence"
                )

                for item in explicit:

                    skill = item.get(
                        "skill",
                        "Unknown",
                    )

                    evidence = item.get(
                        "evidence",
                        [],
                    )

                    st.markdown(
                        f"**{skill}** — Strong evidence"
                    )

                    if evidence:

                        with st.expander(
                            f"View evidence for {skill}"
                        ):

                            for line in evidence:

                                st.write(
                                    f"• {line}"
                                )


            if partial:

                st.markdown(
                    "### 🟡 Partial / Mentioned Evidence"
                )

                for item in partial:

                    skill = item.get(
                        "skill",
                        "Unknown",
                    )

                    st.markdown(
                        f"**{skill}** — Partial evidence"
                    )


            if missing:

                st.markdown(
                    "### ❌ Missing Skills"
                )

                for item in missing:

                    skill = item.get(
                        "skill",
                        "Unknown",
                    )

                    st.markdown(
                        f"**{skill}** — Not found in resume"
                    )


        # ====================================================
        # RESUME SKILLS
        # ====================================================

        resume_skills = result.get(
            "resume_skills",
            {},
        )

        if resume_skills:

            st.markdown(
                "## 🧠 Skills Detected in Your Resume"
            )

            for category, skills in resume_skills.items():

                if skills:

                    st.markdown(
                        f"**{category.title()}**"
                    )

                    st.write(
                        ", ".join(skills)
                    )


        # ====================================================
        # JOB DESCRIPTION SKILLS
        # ====================================================

        job_skills = result.get(
            "job_skills",
            {},
        )

        if job_skills:

            st.markdown(
                "## 💼 Skills Detected in Job Description"
            )

            for category, skills in job_skills.items():

                if skills:

                    st.markdown(
                        f"**{category.title()}**"
                    )

                    st.write(
                        ", ".join(skills)
                    )


        # ====================================================
        # RECOMMENDATIONS
        # ====================================================

        recommendations = result.get(
            "recommendations",
            {},
        )

        if recommendations:

            st.markdown(
                "## 💡 Recommendations"
            )


            overall = recommendations.get(
                "overall",
                [],
            )

            if overall:

                st.markdown(
                    "### 🎯 Overall Advice"
                )

                for item in overall:

                    st.write(
                        f"• {item}"
                    )


            improve = recommendations.get(
                "improve",
                [],
            )

            if improve:

                st.markdown(
                    "### 📈 Skills to Strengthen"
                )

                for item in improve:

                    skill = item.get(
                        "skill",
                        "Unknown",
                    )

                    action = item.get(
                        "action",
                        "",
                    )

                    st.markdown(
                        f"**{skill}**"
                    )

                    st.write(
                        action
                    )


            missing_recommendations = (
                recommendations.get(
                    "missing",
                    [],
                )
            )

            if missing_recommendations:

                st.markdown(
                    "### 🚀 Skills to Consider Learning"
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

                    st.markdown(
                        f"**{skill}**"
                    )

                    st.write(
                        action
                    )


        # ====================================================
        # FOOTER
        # ====================================================

        st.markdown(
            "---"
        )

        st.markdown(
            """
            <div class="footer">
                Designed & Developed by <b>Rohit Prasad</b><br>
                AI/ML Engineer • ResumeAI
            </div>
            """,
            unsafe_allow_html=True,
        )


    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except Exception as error:

        st.error(
            "Analysis failed. Please check your resume "
            "and job description and try again."
        )

        st.exception(error)


    # ========================================================
    # CLEANUP TEMPORARY FILES
    # ========================================================

    finally:

        if temp_resume_path and os.path.exists(
            temp_resume_path
        ):

            os.remove(
                temp_resume_path
            )


        if temp_job_path and os.path.exists(
            temp_job_path
        ):

            os.remove(
                temp_job_path
            )


# ============================================================
# DEFAULT FOOTER
# ============================================================

else:

    st.markdown(
        "---"
    )

    st.markdown(
        """
        <div class="footer">
            Designed & Developed by <b>Rohit Prasad</b><br>
            AI/ML Engineer • ResumeAI
        </div>
        """,
        unsafe_allow_html=True,
    )
