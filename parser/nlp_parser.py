import spacy
import re

# Attempt to load the small English model; fall back to a blank model
# if it's not installed so the app doesn't crash at import time.
try:
    nlp = spacy.load("en_core_web_sm")
    _SPACY_LOADED = True
except Exception:
    nlp = spacy.blank("en")
    _SPACY_LOADED = False

SKILLS = [
    "Python", "Java", "C++", "SQL", "Flask",
    "Django", "Machine Learning", "Data Science",
    "HTML", "CSS", "JavaScript"
]


def _fallback_name_extraction(text):
    # naive fallback: look for lines like "Name: First Last" or first two capitalized words
    m = re.search(r"Name[:\s]+([A-Z][a-z]+\s+[A-Z][a-z]+)", text)
    if m:
        return m.group(1)
    m2 = re.search(r"^([A-Z][a-z]+\s+[A-Z][a-z]+)", text)
    return m2.group(1) if m2 else None


def parse_resume(text):
    doc = nlp(text)

    name = None
    if _SPACY_LOADED:
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                name = ent.text
                break
    else:
        name = _fallback_name_extraction(text)

    email_match = re.search(r"[\w\.-]+@[\w\.-]+", text)
    email = email_match.group(0) if email_match else None

    skills = [skill for skill in SKILLS if skill.lower() in text.lower()]

    education = None
    low = text.lower()
    if "b.tech" in low or "b.e" in low:
        education = "Bachelor of Engineering / Technology"
    elif "m.tech" in low or "m.e" in low:
        education = "Master of Engineering / Technology"

    return {
        "name": name,
        "email": email,
        "skills": skills,
        "education": education
    }
