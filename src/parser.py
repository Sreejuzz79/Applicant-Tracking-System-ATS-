# src/parser.py
import re
import spacy
from collections import Counter
from spacy.lang.en.stop_words import STOP_WORDS

# load spaCy model once
nlp = spacy.load("en_core_web_sm")

# regex to catch common tech keywords not recognized as nouns sometimes
TECH_REGEX = re.compile(
    r"\b(c\+\+|c#|sql|aws|azure|docker|kubernetes|pytorch|tensorflow|pandas|numpy|tkinter|fastapi|ml|ai|nlp|api)\b",
    re.IGNORECASE,
)

# noise words (non-skills) to ignore
NOISE_WORDS = {
    "students", "freshers", "fresh graduates", "our dynamic team", "position",
    "assist", "eagerness", "findings", "related fields", "allied backgrounds",
    "datasets", "statistics understanding", "problem-solving mindset",
    "bsc", "bca", "b.tech", "b.e.", "computer science", "computer",
    "real projects", "predictive models", "dashboards", "team", "candidate",
    "experience", "skills", "responsibilities", "graduates", "communication",
    "good communication skills", "cross", "eligibility", "fields", "models",
    "basics", "associate", "insights"
}

# whitelist of tech-related terms (used for smart filtering)
TECH_BASE = {
    "python","pandas","numpy","sql","mysql","postgres","mongodb",
    "java","js","javascript","c","c++","c#","html","css","react",
    "node","ai","ml","nlp","dl","tensorflow","pytorch","sklearn",
    "flask","fastapi","tkinter","django","docker","kubernetes",
    "aws","azure","gcp","cloud","data","analytics","api","model",
    "models","pipeline","pipelines","dashboards","analysis","visualization",
}

def is_skill_like(phrase):
    """Return True only if phrase looks like a real technical skill."""
    words = phrase.split()

    # If ANY word in phrase matches the TECH_BASE → it's a skill
    for w in words:
        if w in TECH_BASE:
            return True

    # If phrase is purely generic (fields, insights, communication) → reject
    return False  # default reject


def normalize_phrase(phrase: str) -> str:
    """Clean punctuation, strip spaces, lowercase."""
    phrase = phrase.lower().strip()
    phrase = re.sub(r'^[\W_]+|[\W_]+$', '', phrase)   # trim punctuation
    phrase = re.sub(r'\s+', ' ', phrase)               # collapse spaces
    return phrase


def extract_jd_skills(jd_text: str, top_k: int = None):
    """
    Extract skill-like phrases from job description.
    First gather candidates → filter skill-like → rank → dedupe.
    """
    text = jd_text or ""
    doc = nlp(text)

    candidates = []

    # 1) noun chunks (1–3 words)
    for chunk in doc.noun_chunks:
        phrase = normalize_phrase(chunk.text)
        if not phrase:
            continue

        words = phrase.split()
        if 1 <= len(words) <= 3:
            if phrase in NOISE_WORDS:
                continue
            if all(w in STOP_WORDS for w in words):
                continue
            candidates.append(phrase)

    # 2) regex tech matches
    for m in TECH_REGEX.findall(text):
        candidates.append(normalize_phrase(m))

    # 3) single-word nouns / proper nouns
    for token in doc:
        tok = token.text.lower()
        if token.pos_ in {"NOUN", "PROPN"} and tok not in STOP_WORDS:
            tok_norm = normalize_phrase(tok)
            if tok_norm and tok_norm not in NOISE_WORDS:
                candidates.append(tok_norm)

    # Rank candidates by frequency
    counts = Counter(candidates)

    # Bonus score for tech regex hits
    for match in TECH_REGEX.findall(text):
        counts[normalize_phrase(match)] += 2

    ordered = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    sorted_phrases = [item[0] for item in ordered]

    # Dedupe preserving order
    seen = set()
    deduped = []
    for phrase in sorted_phrases:
        if phrase not in seen:
            seen.add(phrase)
            deduped.append(phrase)

    # ⭐ NEW: keep ONLY skill-like phrases
    filtered = [p for p in deduped if is_skill_like(p)]

    if top_k:
        return filtered[:top_k]
    return filtered


def _normalize_text(text: str) -> str:
    if not text:
        return ""
    t = text.lower()
    t = re.sub(r'\s+', ' ', t)
    return t.strip()


def missing_skills_from_list(resume_text: str, jd_skill_list):
    """Return JD skills that do NOT appear in resume."""
    resume_norm = _normalize_text(resume_text)
    missing = []

    for skill in jd_skill_list:
        if not skill:
            continue
        if skill not in resume_norm:
            missing.append(skill)

    return missing
