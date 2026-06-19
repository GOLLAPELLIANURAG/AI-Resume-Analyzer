import streamlit as st

from modules.candidate import Candidate
from modules.recommendation import recommend_domain
from modules.recommendation import generate_suggestions
from modules.storage import save_resume


st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("AI Powered Resume Analyzer")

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