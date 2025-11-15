# app.py
import streamlit as st
from pathlib import Path
import tempfile

from src.extractor import extract_text
from src.matcher import score_resume_against_jd, missing_skills
from src.suggester import suggest_bullets
from src.parser import extract_jd_skills

# Prepare a cross-platform temp folder
TEMP_DIR = Path(tempfile.gettempdir()) / "ats_uploads"
TEMP_DIR.mkdir(parents=True, exist_ok=True)

st.title("ATS Scanner — Resume Score & Fixes")

uploaded = st.file_uploader("Upload resume (PDF/DOCX/PNG/JPG)", type=['pdf', 'docx', 'png', 'jpg'])
jd_text = st.text_area("Paste Job Description (JD) here")

custom_skills_input = st.text_input(
    "Add any skills manually (comma separated):",
    placeholder="Example: python, fastapi, machine learning"
)
custom_skills = [s.strip().lower() for s in custom_skills_input.split(",") if s.strip()]

if st.button("Analyze"):
    if not uploaded:
        st.warning("Please upload a resume file first.")
    elif not jd_text or not jd_text.strip():
        st.warning("Please paste the job description.")
    else:
        file_path = TEMP_DIR / uploaded.name
        with open(file_path, "wb") as f:
            f.write(uploaded.getbuffer())

        resume_text = extract_text(str(file_path)) or ""

        # overall similarity score
        score = score_resume_against_jd(resume_text, jd_text)

        # extract JD keywords (top 20) and allow user-added skills to be included
        jd_keywords = extract_jd_skills(jd_text, top_k=20)
        final_jd_skills = list(dict.fromkeys(jd_keywords + custom_skills))  # dedupe preserve order

        st.subheader("Keywords extracted from Job Description")
        st.write(final_jd_skills or "No clear keywords found.")

        # missing from resume
        missing = missing_skills(resume_text, jd_text, top_k=20)
        st.metric("ATS Match Score", f"{score}%")

        st.subheader("Missing skills / keywords")
        st.write(missing or "None — great match!")

        st.subheader("Suggested ATS-friendly bullets to add")
        bullets = suggest_bullets(missing)
        for b in bullets:
            st.write("- " + b)
