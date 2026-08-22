# 📄 ResumeAI

## AI Resume Analyzer & Job Matcher

ResumeAI is an AI-powered resume analysis application that evaluates how well a candidate's resume matches a specific job description.

Unlike a simple keyword-matching system, ResumeAI combines:

- Resume skill extraction
- Job description skill extraction
- Required vs preferred skill classification
- Exact skill matching
- Semantic similarity
- Resume evidence analysis
- Missing skill detection
- Resume improvement recommendations
- Downloadable analysis reports

---

## 🚀 Features

### 📄 Resume Parsing

Upload a PDF resume and automatically extract its text using PyMuPDF.

### 💼 Job Description Analysis

Paste a job description and ResumeAI identifies relevant technical skills.

### 🎯 Skill Matching

The system compares the skills found in the resume with the skills required by the job.

Skills are categorized into:

- Required
- Preferred
- General

### 🧠 Semantic Matching

ResumeAI uses the `all-MiniLM-L6-v2` Sentence Transformer model to calculate contextual similarity between the resume and job description.

This helps identify related concepts even when the exact wording differs.

Example:

```text
Natural Language Processing
NLP
