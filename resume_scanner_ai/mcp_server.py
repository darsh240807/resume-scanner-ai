from mcp.server.fastmcp import FastMCP

from file_reader import read_file
from resume_parser import parse_resume
from jd_parser import parse_jd
from matcher import match_cv_with_jd as run_match
from ranker import rank_resumes

mcp = FastMCP("CV-JD MCP Server")


@mcp.tool()
def read_resume_file(file_path: str) -> str:
    return read_file(file_path)


@mcp.tool()
def read_jd_file(file_path: str) -> str:
    return read_file(file_path)


@mcp.tool()
def parse_resume_file(file_path: str) -> dict:
    return parse_resume(file_path)


@mcp.tool()
def parse_jd_file(file_path: str) -> dict:
    return parse_jd(file_path)


@mcp.tool()
def match_cv_with_jd(resume_path: str, jd_path: str) -> dict:
    resume_data = parse_resume(resume_path)
    jd_data = parse_jd(jd_path)

    return run_match(resume_data, jd_data)




@mcp.tool()
def rank_all_resumes(resume_folder: str, jd_path: str) -> list:
    return rank_resumes(resume_folder, jd_path)


if __name__ == "__main__":
    mcp.run()