from file_reader import read_file
from resume_parser import extract_skills


def parse_jd(file_path):
    text = read_file(file_path)

    return {
        "required_skills": extract_skills(text),
        "raw_text": text
    }