SKILLS_DB = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Power BI",
    "Excel",
    "TensorFlow",
    "PyTorch",
    "Git",
    "Docker",
    "AWS",
    "Java"
]

def extract_skills(text):

    detected_skills = []

    text = text.lower()

    for skill in SKILLS_DB:
        if skill.lower() in text:
            detected_skills.append(skill)

    return detected_skills