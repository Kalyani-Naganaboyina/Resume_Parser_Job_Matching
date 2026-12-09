
from job import Job

class JobManager:

    def __init__(self):
        self.jobs = []

    # Add Job
    def add_job(self):
        job_id = int(input("Enter Job ID: "))

        for job in self.jobs:
            if job.job_id == job_id:
                print("Job ID already exists!")
                return

        title = input("Enter Job Title: ")

        required_skills = [
            s.strip() for s in
            input("Enter Required Skills (comma separated): ").split(",")
            if s.strip()
        ]

        min_experience = int(input("Enter Minimum Experience: "))
        location = input("Enter Location: ")

        job = Job(
            job_id, title, required_skills,
            min_experience, location
        )

        self.jobs.append(job)
        print("Job added successfully!")

    # View All Jobs
    def view_jobs(self):
        if not self.jobs:
            print("No jobs available!")
            return

        for job in self.jobs:
            job.display_job()

    # Search Job
    def search_job(self):
        job_id = int(input("Enter Job ID: "))

        for job in self.jobs:
            if job.job_id == job_id:
                job.display_job()
                return

        print("Job not found!")

    # Update Job
    def update_job(self):
        job_id = int(input("Enter Job ID: "))

        for job in self.jobs:
            if job.job_id == job_id:

                if job.status == "Closed":
                    print("Closed jobs cannot be updated!")
                    return

                job.title = input("Enter New Job Title: ")

                job.required_skills = [
                    s.strip() for s in
                    input("Enter New Required Skills: ").split(",")
                    if s.strip()
                ]

                job.min_experience = int(
                    input("Enter New Minimum Experience: ")
                )

                job.location = input("Enter New Location: ")

                print("Job updated successfully!")
                return

        print("Job not found!")

    # Close Job
    def close_job(self):
        job_id = int(input("Enter Job ID: "))

        for job in self.jobs:
            if job.job_id == job_id:
                if job.status == "Closed":
                    print("Job is already closed!")
                else:
                    job.status = "Closed"
                    print("Job closed successfully!")
                return

        print("Job not found!")
