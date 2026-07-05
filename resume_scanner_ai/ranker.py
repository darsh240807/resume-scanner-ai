import os

from resume_parser import parse_resume
from jd_parser import parse_jd
from matcher import match_cv_with_jd


def rank_resumes(resume_folder, jd_path):

    jd_data = parse_jd(jd_path)

    results = []

    for file_name in os.listdir(resume_folder):

        if not file_name.lower().endswith((".pdf", ".docx", ".txt")):
            continue

        resume_path = os.path.join(resume_folder, file_name)

        try:
            resume_data = parse_resume(resume_path)

            result = match_cv_with_jd(
                resume_data,
                jd_data
            )

            result["file_name"] = file_name
            result["candidate_name"] = resume_data.get("name", "")
            result["email"] = resume_data.get("email", "")
            result["phone"] = resume_data.get("phone", "")

            results.append(result)

        except Exception as e:

            print(f"Error processing {file_name}: {e}")

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results