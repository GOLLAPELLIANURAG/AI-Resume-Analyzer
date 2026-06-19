def recommend_domain(skills):
    
    skills = skills.lower()

    if "python" in skills and "machine learning" in skills:
        return "AI/ML Engineer"

    elif "python" in skills and "data analysis" in skills:
        return "Data Analyst"

    elif "sql" in skills and "power bi" in skills:
        return "Business Intelligence Analyst"

    elif "java" in skills:
        return "Java Developer"

    elif "web" in skills or "html" in skills:
        return "Full Stack Developer"

    else:
        return "General Software Engineer"


def generate_suggestions(skills, experience):

    suggestions = []

    if "sql" not in skills.lower():
        suggestions.append("Learn SQL")

    if "api" not in skills.lower():
        suggestions.append("Learn REST APIs")

    if experience < 2:
        suggestions.append("Build More Projects")

    suggestions.append("Practice DSA")
    suggestions.append("Improve Communication Skills")

    return suggestions