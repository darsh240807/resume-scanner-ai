from file_reader import read_file

file_path = "../data/resumes/sample_resume.pdf"

text = read_file(file_path)

print(text[:1000])