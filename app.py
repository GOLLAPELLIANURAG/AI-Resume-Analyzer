import streamlit as st

from modules.candidate import Candidate
from modules.recommendation import recommend_domain
from modules.recommendation import generate_suggestions
from modules.storage import save_resume

from modules.parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills
from modules.ats_score import calculate_ats_score


st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("🚀 AI Resume Analyzer")

# PDF Upload Section
st.header("Upload Resume")

uploaded_resume = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

if uploaded_resume:

    resume_text = extract_text_from_pdf(
        uploaded_resume
    )

    skills_found = extract_skills(
        resume_text
    )

    ats_score = calculate_ats_score(
        skills_found
    )

    st.subheader("Detected Skills")

    if skills_found:
        st.write(skills_found)
    else:
        st.warning("No skills detected")

    st.subheader("ATS Score")

    st.progress(ats_score / 100)

    st.success(
        f"ATS Score: {ats_score}/100"
    )

    if ats_score >= 80:
        st.success("Excellent Resume")
    elif ats_score >= 60:
        st.warning("Good Resume - Can Improve")
    else:
        st.error("Resume Needs Improvement")


st.header("Manual Resume Analysis")

name = st.text_input("Candidate Name")

email = st.text_input("Email")

skills = st.text_area(
    "Skills (Example: Python, SQL, Machine Learning)"
)

education = st.text_input("Education")

experience = st.number_input(
    "Years of Experience",
    min_value=0,
    max_value=50,
    value=0
)

if st.button("Analyze Resume"):

    candidate = Candidate(
        name,
        email,
        skills,
        education,
        experience
    )

    profile = candidate.display()

    domain = recommend_domain(skills)

    suggestions = generate_suggestions(
        skills,
        experience
    )

    save_resume(profile)

    st.success("Resume Analysis Completed")

    st.subheader("Candidate Profile")
    st.json(profile)

    st.subheader("Recommended Domain")
    st.info(domain)

    st.subheader("Suggestions")

    for item in suggestions:
        st.write("✅", item)