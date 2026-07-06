import streamlit as st
from pypdf import PdfReader
from analyzer import analyze_resume


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

st.markdown("""
Analyze your resume using **Google Gemini AI**.

### Features
✅ ATS Score

✅ Strengths & Weaknesses

✅ Missing Skills

✅ Resume Summary

✅ Suggestions
""")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type="pdf"
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    st.success("✅ Resume uploaded successfully!")

    if st.button("Analyze Resume"):

        with st.spinner("Analyzing..."):

            result = analyze_resume(resume_text)

        st.divider()

        st.subheader("📊 Resume Analysis")

        sections = result.split("#")

        for section in sections:
          if section.strip():

           lines = section.strip().split("\n")

           title = lines[0].strip()

           content = "\n".join(lines[1:])

           if title == "ATS Score":
            st.metric("🎯 ATS Score", content.strip())

           elif title == "Strengths":
            st.success(content)

           elif title == "Weaknesses":
            st.error(content)

           elif title == "Suggestions":
            st.info(content)

           else:
            st.markdown(f"### {title}")
            st.markdown(content)