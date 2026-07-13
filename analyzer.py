def analyze_resume(text):

    skills = [

    "python",
    "java",
    "c++",
    "javascript",

    "html",
    "css",
    "react",
    "flask",

    "mysql",
    "mongodb",
    "sql",

    "machine learning",
    "deep learning",
    "nlp",

    "git",
    "docker",
    "aws"

]


    found_skills = []
    missing_skills = []


    text = text.lower()


    for skill in skills:

        if skill in text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)


    score = int(
        (len(found_skills) / len(skills)) * 100
    )


    result = {

        "score": score,

        "found_skills": found_skills,

        "missing_skills": missing_skills

    }


    return result

def generate_suggestions(missing_skills):

    suggestions = []


    if "react" in missing_skills:
        suggestions.append(
            "Learn React for modern frontend development."
        )


    if "machine learning" in missing_skills:
        suggestions.append(
            "Add Machine Learning projects to strengthen your AI profile."
        )


    if "flask" in missing_skills:
        suggestions.append(
            "Learn Flask/FastAPI for backend development."
        )


    if len(missing_skills) > 5:
        suggestions.append(
            "Try adding more projects and practical experience."
        )


    if not suggestions:
        suggestions.append(
            "Great resume! Keep improving your technical skills."
        )


    return suggestions