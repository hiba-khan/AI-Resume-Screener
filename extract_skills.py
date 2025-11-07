# file: extract_skills.py
from keybert import KeyBERT

# Initialize KeyBERT model
kw_model = KeyBERT()

def extract_skills(text, top_n=15):
    """
    Extracts key phrases/skills from any resume or job description.
    Works for all domains.
    """
    keywords = kw_model.extract_keywords(
        text,
        keyphrase_ngram_range=(1, 3),
        stop_words='english',
        top_n=top_n
    )
    # Return only the keyword strings
    return [kw[0] for kw in keywords]
