
class Job:
    def __init__(self, job_id, title, required_skills,
                 min_experience, location):

        self.job_id = job_id
        self.title = title
        self.required_skills = required_skills
        self.min_experience = min_experience
        self.location = location
        self.status = "Open"

    def display_job(self):
        print("\n----- JOB DETAILS -----")
        print("Job ID:", self.job_id)
        print("Job Title:", self.title)
        print("Required Skills:", ", ".join(self.required_skills))
        print("Minimum Experience:", self.min_experience)
        print("Location:", self.location)
        print("Status:", self.status)
