from mcp_client import rank_resumes_via_mcp

results = rank_resumes_via_mcp(
    "data/resumes",
    "data/jds/sample_jd.txt"
)

print("\n===== MCP RANKING RESULT =====")

for index, candidate in enumerate(results, start=1):
    print(f"\nRank {index}")
    print("Candidate:", candidate["candidate_name"])
    print("Score:", candidate["score"])
    print("Recommendation:", candidate["recommendation"])
    print("Matched:", candidate["matched_skills"])
    print("Missing:", candidate["missing_skills"])