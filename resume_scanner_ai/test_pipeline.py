from resume_parser import parse_resume
from jd_parser import parse_jd
from matcher import match_cv_with_jd

resume_data = parse_resume("data/resumes/sample_resume.pdf")
jd_data = parse_jd("data/jds/sample_jd.txt")

result = match_cv_with_jd(resume_data, jd_data)

print("\n===== CV-JD MATCH RESULT =====")
print("Candidate:", resume_data.get("name"))
print("Email:", resume_data.get("email"))
print("Phone:", resume_data.get("phone"))

print("\nFinal Score:", result["score"], "%")
print("Keyword Score:", result["keyword_score"], "%")
print("Semantic Score:", result["semantic_score"], "%")
print("Recommendation:", result["recommendation"])

print("\nMatched Skills:")
for skill in result["matched_skills"]:
    print("✓", skill)

print("\nMissing Skills:")
for skill in result["missing_skills"]:
    print("✗", skill)

print("\nExplanation:")
print(result["explanation"])