import streamlit as st
from src.utils import read_pdf, read_text
from src.preprocess import clean_text
from src.matcher import match_resume_to_job

st.title("📄 Smart Resume Matcher")

uploaded_file = st.file_uploader("Upload Resume (PDF or TXT)", type=["pdf", "txt"])
job_desc = st.text_area("Paste Job Description")

if st.button("Match"):
    if uploaded_file and job_desc:
        
        # Read file
        if uploaded_file.type == "application/pdf":
            resume_text = read_pdf(uploaded_file)
        else:
            resume_text = read_text(uploaded_file)

        # Clean text
        resume_clean = clean_text(resume_text)
        job_clean = clean_text(job_desc)

        # Match
        score = match_resume_to_job(resume_clean, job_clean)

        st.success(f"Match Score: {score}%")
    else:
        st.warning("Please upload resume and job description")