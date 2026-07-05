from mcp_server import read_resume_file, parse_resume_file, match_cv_with_jd, rank_all_resumes

print("\n===== MCP FUNCTION TEST =====")

print("\n1. Reading Resume:")
print(read_resume_file("../data/resumes/sample_resume.pdf")[:500])

print("\n2. Parsing Resume:")
print(parse_resume_file("../data/resumes/sample_resume.pdf"))

print("\n3. Matching CV with JD:")
print(match_cv_with_jd("../data/resumes/sample_resume.pdf", "../data/jds/sample_jd.txt"))

print("\n4. Ranking All Resumes:")
print(rank_all_resumes("../data/resumes", "../data/jds/sample_jd.txt"))