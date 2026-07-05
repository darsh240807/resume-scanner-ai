import re
from file_reader import read_file


KNOWN_SKILLS = [
    "python", "java", "sql", "fastapi", "flask", "django",
    "machine learning", "deep learning", "nlp", "pandas", "numpy",
    "scikit-learn", "data analysis", "data visualization",
    "power bi", "tableau", "excel", "git", "github",
    "rest apis", "cloud", "aws", "azure",
    "html", "css", "javascript", "react", "node.js"
]


def extract_email(text):
    match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    return match.group(0) if match else ""


def extract_phone(text):
    match = re.search(r"(\+?\d[\d\s\-\(\)]{8,}\d)", text)
    return match.group(0) if match else ""


def extract_name(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else ""


def extract_skills(text):
    text_lower = text.lower()
    found = []

    for skill in KNOWN_SKILLS:
        if skill in text_lower:
            found.append(skill.title())

    return sorted(list(set(found)))


def parse_resume(file_path):
    text = read_file(file_path)

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "raw_text": text
    }