
import json
import os

from candidate import Candidate
from job import Job


class FileManager:

    def __init__(self):
        os.makedirs("data", exist_ok=True)

        self.candidate_file = "data/candidates.json"
        self.job_file = "data/jobs.json"

    # Save Candidates
    def save_candidates(self, candidates):

        data = []

        for c in candidates:
            data.append({
                "candidate_id": c.candidate_id,
                "name": c.name,
                "email": c.email,
                "mobile": c.mobile,
                "skills": c.skills,
                "education": c.education,
                "experience": c.experience,
                "projects": c.projects
            })

        with open(self.candidate_file, "w") as file:
            json.dump(data, file, indent=4)

        print("Candidates saved successfully!")

    # Load Candidates
    def load_candidates(self):

        try:
            with open(self.candidate_file, "r") as file:
                data = json.load(file)

            candidates = []

            for c in data:
                candidate = Candidate(
                    c["candidate_id"],
                    c["name"],
                    c["email"],
                    c["mobile"],
                    c["skills"],
                    c["education"],
                    c["experience"],
                    c["projects"]
                )

                candidates.append(candidate)

            return candidates

        except (FileNotFoundError, json.JSONDecodeError):
            return []

    # Save Jobs
    def save_jobs(self, jobs):

        data = []

        for j in jobs:
            data.append({
                "job_id": j.job_id,
                "title": j.title,
                "required_skills": j.required_skills,
                "min_experience": j.min_experience,
                "location": j.location,
                "status": j.status
            })

        with open(self.job_file, "w") as file:
            json.dump(data, file, indent=4)

        print("Jobs saved successfully!")

    # Load Jobs
    def load_jobs(self):

        try:
            with open(self.job_file, "r") as file:
                data = json.load(file)

            jobs = []

            for j in data:
                job = Job(
                    j["job_id"],
                    j["title"],
                    j["required_skills"],
                    j["min_experience"],
                    j["location"]
                )

                job.status = j["status"]
                jobs.append(job)

            return jobs

        except (FileNotFoundError, json.JSONDecodeError):
            return []
