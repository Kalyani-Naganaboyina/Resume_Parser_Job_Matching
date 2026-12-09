
from resume_parser import ResumeParser

parser = ResumeParser()

candidate = parser.parse_resume("REsume/74_resume.txt")

if candidate:
    print("\n===== PARSED RESUME DETAILS =====")

    for key, value in candidate.items():
        print(key.capitalize(), ":", value)
