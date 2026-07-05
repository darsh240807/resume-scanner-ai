import os
import fitz
from docx import Document


def read_pdf(file_path):
    text = ""

    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text()

    return text.strip()


def read_docx(file_path):
    doc = Document(file_path)
    text = []

    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text.strip())

    return "\n".join(text)


def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().strip()


def read_file(file_path):
    if not os.path.exists(file_path):
        return "File not found."

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return read_pdf(file_path)

    if ext == ".docx":
        return read_docx(file_path)

    if ext == ".txt":
        return read_txt(file_path)

    return "Unsupported file format."