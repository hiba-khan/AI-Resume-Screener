# file: rank_resumes.py
from sentence_transformers import SentenceTransformer, util

# Load a compact embedding model (free, small, fast)
model = SentenceTransformer('all-MiniLM-L6-v2')

def rank_resumes(job_description, resume_texts):
    """
    Returns a list of (resume_name, similarity_score) sorted from highest match to lowest.
    """
    job_embedding = model.encode(job_description, convert_to_tensor=True)
    scores = []

    for name, text in resume_texts.items():
        resume_embedding = model.encode(text, convert_to_tensor=True)
        similarity = util.cos_sim(job_embedding, resume_embedding).item()
        scores.append((name, similarity))

    # Sort descending by similarity
    ranked = sorted(scores, key=lambda x: x[1], reverse=True)
    return ranked
