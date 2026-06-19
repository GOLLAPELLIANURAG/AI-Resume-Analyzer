def calculate_ats_score(skills):
    
    score = 0

    score += min(len(skills) * 10, 60)

    important_skills = [
        "Python",
        "SQL",
        "Git",
        "Docker"
    ]

    for skill in important_skills:
        if skill in skills:
            score += 10

    return min(score, 100)