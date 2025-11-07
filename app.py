# file: app.py
import streamlit as st
from parse_resume import extract_text_from_pdf, extract_text_from_docx
from extract_skills import extract_skills
from rank_resumes import rank_resumes
from transformers import pipeline

st.title("🧠 AI Resume Screener (Domain-Agnostic, Free Version)")

job_desc = st.text_area("📄 Paste Job Description", height=200)
uploaded_files = st.file_uploader("📂 Upload Resumes (PDF/DOCX)", type=["pdf", "docx"], accept_multiple_files=True)

if st.button("Analyze"):
    if not job_desc.strip():
        st.warning("⚠️ Enter a job description first.")
    elif not uploaded_files:
        st.warning("⚠️ Upload at least one resume.")
    else:
        # Extract job keywords
        job_keywords = extract_skills(job_desc)

        # Extract resume texts
        resume_texts = {}
        for file in uploaded_files:
            if file.name.endswith(".pdf"):
                resume_texts[file.name] = extract_text_from_pdf(file)
            else:
                resume_texts[file.name] = extract_text_from_docx(file)

        # Rank resumes
        ranking = rank_resumes(job_desc, resume_texts)
        st.subheader("📊 Ranking Results")

        # Load summarizer once
        @st.cache_resource
        def load_summarizer():
            return pipeline("summarization", model="sshleifer/distilbart-cnn-6-6")
        summarizer = load_summarizer()

        def explain_match(resume_text, job_desc):
            input_text = f"Compare this job description and resume. Summarize how well the resume fits the job:\n\nJob Description:\n{job_desc}\n\nResume:\n{resume_text[:1500]}"
            summary = summarizer(input_text, max_length=120, min_length=40, do_sample=False)
            return summary[0]["summary_text"]

        for name, score in ranking:
            st.write(f"**{name}** — Similarity: {score:.2f}")
            resume_keywords = extract_skills(resume_texts[name])
            st.write(f"**Keywords/Skills:** {', '.join(resume_keywords) if resume_keywords else 'No keywords detected'}")

            # Match level
            if score > 0.7:
                st.success("🟢 Strong match")
            elif score > 0.5:
                st.info("🟡 Moderate match")
            else:
                st.warning("🔴 Weak match")

            # Missing keywords
            missing = [k for k in job_keywords if k not in resume_keywords]
            if missing:
                st.write(f"❌ **Missing Keywords:** {', '.join(missing)}")
            else:
                st.write("✅ **All key keywords present!**")

            # Summarization explanation
            with st.spinner(f"🧠 Analyzing {name}..."):
                try:
                    summary = explain_match(resume_texts[name], job_desc)
                    st.write("**Why this match:**")
                    st.write(summary)
                except Exception as e:
                    st.error(f"❌ Could not generate summary: {e}")

            st.markdown("---")
