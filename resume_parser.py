
import re

class ResumeParser:

    def parse_resume(self, file_path):

        try:
            with open(file_path, "r") as file:
                content = file.read()

            candidate = {}

            # Extract Name
            name = re.search(r"Name:\s*(.+)", content)
            candidate["name"] = name.group(1).strip() if name else ""

            # Extract Email
            email = re.search(
                r"Email:\s*([\w.-]+@[\w.-]+\.[A-Za-z]{2,})",
                content
            )
            candidate["email"] = email.group(1) if email else ""

            # Extract Mobile
            mobile = re.search(
                r"Mobile:\s*([6-9]\d{9})",
                content
            )
            candidate["mobile"] = mobile.group(1) if mobile else ""

            # Extract Skills
            skills = re.search(r"Skills:\s*(.+)", content)
            candidate["skills"] = (
                [s.strip() for s in skills.group(1).split(",") if s.strip()]
                if skills else []
            )

            # Extract Education
            education = re.search(r"Education:\s*(.+)", content)
            candidate["education"] = (
                education.group(1).strip() if education else ""
            )

            # Extract Experience
            experience = re.search(r"Experience:\s*(\d+)", content)
            candidate["experience"] = (
                int(experience.group(1)) if experience else 0
            )

            # Extract Projects
            projects = re.search(r"Projects:\s*(.+)", content)
            candidate["projects"] = (
                [p.strip() for p in projects.group(1).split(",") if p.strip()]
                if projects else []
            )

            return candidate

        except FileNotFoundError:
            print("Resume file not found!")
            return None

        except OSError:
            print("Unable to read resume file!")
            return None
