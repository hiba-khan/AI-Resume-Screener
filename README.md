# AI Resume Screener

## Overview
An NLP-powered resume screening system that ranks resumes 
against job descriptions using semantic similarity.

## Features
-  Supports PDF and DOCX resume uploads
-  Extracts top 15 keywords using KeyBERT
-  Ranks resumes using Sentence-BERT cosine similarity
-  Generates candidate-job fit explanations using DistilBART
-  Flags missing keywords against job requirements

## Tech Stack
- Python, Streamlit
- Sentence-BERT, HuggingFace Transformers
- KeyBERT, PyMuPDF, python-docx

## How to Run
pip install -r requirements.txt
streamlit run app.py
