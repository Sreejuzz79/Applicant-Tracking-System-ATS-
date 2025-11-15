# src/matcher.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

from src.parser import extract_jd_skills, missing_skills_from_list

def score_resume_against_jd(resume_text, jd_text):
    """TF-IDF cosine similarity score (0-100)."""
    try:
        vect = TfidfVectorizer(stop_words='english').fit([resume_text or "", jd_text or ""])
        X = vect.transform([resume_text or "", jd_text or ""])
        sim = cosine_similarity(X[0], X[1])[0][0]
        score = round(float(sim) * 100, 1)
        return score
    except Exception:
        return 0.0

def missing_skills(resume_text: str, jd_text: str, top_k: int = 20):
    """
    Extract JD skills and return those missing from resume.
    """
    jd_skills = extract_jd_skills(jd_text, top_k=top_k)
    return missing_skills_from_list(resume_text, jd_skills)


