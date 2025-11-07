# file: extract_skills.py
import spacy
from spacy.matcher import PhraseMatcher

# Load small English model
nlp = spacy.load("en_core_web_sm")

# Expanded and customizable skill list
SKILL_LIST = [
    "Python", "SQL", "Machine Learning", "Deep Learning",
    "Data Analysis", "Natural Language Processing", "NLP",
    "TensorFlow", "Keras", "PyTorch", "Excel", "Statistics",
    "Power BI", "Tableau", "AWS", "Azure", "Spark"
]

# Create PhraseMatcher for exact phrase/word matching
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
patterns = [nlp.make_doc(skill) for skill in SKILL_LIST]
matcher.add("SKILLS", patterns)

def extract_skills(text):
    """Extracts both single-word and multi-word skills from text."""
    doc = nlp(text)
    matches = matcher(doc)
    found = set()
    for match_id, start, end in matches:
        span = doc[start:end]
        found.add(span.text)
    return list(found)

