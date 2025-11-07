# file: rank_resumes.py
from sentence_transformers import SentenceTransformer, util
import torch

model = SentenceTransformer('all-MiniLM-L6-v2')

def rank_resumes(job_description, resume_texts):
    job_embedding = model.encode(job_description, convert_to_tensor=True)
    scores = []
    for name, text in resume_texts.items():
        emb = model.encode(text, convert_to_tensor=True)
        similarity = util.cos_sim(job_embedding, emb).item()
        scores.append((name, similarity))
    ranked = sorted(scores, key=lambda x: x[1], reverse=True)
    return ranked
