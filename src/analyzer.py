from file_manager import load_skills, get_all_resumes
from utils import write_log

def calculate_score(text, skills):
    score = 0
    text = text.lower()

    for skill in skills:
        if skill in text:
            score += skills[skill]

    return score


def analyze_all_resumes():
    skills = load_skills()
    resumes = get_all_resumes()

    results = []
    for name, content in resumes:
        score = calculate_score(content, skills)
        results.append((name, score))
        write_log(f"Analyzed resume: {name}")

    results.sort(key=lambda x: x[1], reverse=True)
    return results