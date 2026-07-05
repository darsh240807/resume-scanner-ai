from ranker import rank_resumes

results = rank_resumes(
    "data/resumes",
    "data/jds/sample_jd.txt"
)

print("\n===== CANDIDATE RANKING =====")

for index, candidate in enumerate(results, start=1):
    print(f"\nRank {index}")
    print("File:", candidate["file_name"])
    print("Candidate:", candidate["candidate_name"])
    print("Email:", candidate["email"])
    print("Phone:", candidate["phone"])
    print("Final Score:", candidate["score"], "%")
    print("Keyword Score:", candidate["keyword_score"], "%")
    print("Semantic Score:", candidate["semantic_score"], "%")
    print("Recommendation:", candidate["recommendation"])
    print("Matched:", candidate["matched_skills"])
    print("Missing:", candidate["missing_skills"])
    print("Explanation:", candidate["explanation"])