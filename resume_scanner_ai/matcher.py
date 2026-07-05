from semantic_matcher import semantic_similarity


def match_cv_with_jd(resume_data: dict, jd_data: dict) -> dict:
    resume_skills = set(skill.lower() for skill in resume_data.get("skills", []))
    jd_skills = set(skill.lower() for skill in jd_data.get("required_skills", []))

    matched_skills = sorted(list(resume_skills.intersection(jd_skills)))
    missing_skills = sorted(list(jd_skills.difference(resume_skills)))

    if jd_skills:
        keyword_score = (len(matched_skills) / len(jd_skills)) * 100
    else:
        keyword_score = 0

    resume_text = resume_data.get("raw_text", "")
    jd_text = jd_data.get("raw_text", "")

    semantic_score = semantic_similarity(resume_text, jd_text)

    final_score = round((keyword_score * 0.7) + (semantic_score * 0.3), 2)

    if final_score >= 75:
        recommendation = "Strong"
    elif final_score >= 50:
        recommendation = "Moderate"
    else:
        recommendation = "Weak"

    explanation = generate_explanation(
        final_score,
        recommendation,
        matched_skills,
        missing_skills,
        semantic_score
    )

    return {
        "score": final_score,
        "keyword_score": round(keyword_score, 2),
        "semantic_score": semantic_score,
        "recommendation": recommendation,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "explanation": explanation
    }


def generate_explanation(score, recommendation, matched_skills, missing_skills, semantic_score):
    explanation = []

    explanation.append(f"This candidate is a {recommendation} match with an overall score of {score}%.")

    if matched_skills:
        explanation.append(
            f"The candidate matches important skills such as {', '.join(matched_skills[:5])}."
        )

    if missing_skills:
        explanation.append(
            f"The candidate is missing skills such as {', '.join(missing_skills[:5])}."
        )

    explanation.append(
        f"The semantic similarity score is {semantic_score}%, which checks how closely the resume meaning matches the job description beyond exact keywords."
    )

    return " ".join(explanation)