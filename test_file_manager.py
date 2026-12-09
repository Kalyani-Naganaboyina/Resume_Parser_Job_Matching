
from candidate import Candidate
from job import Job
from file_manager import FileManager

fm = FileManager()

# Create candidate
candidate1 = Candidate(
    101,
    "Kalyani",
    "kalyani@gmail.com",
    "9876543210",
    ["Python", "SQL", "Java"],
    "B.Tech",
    0,
    ["Sentiment Analysis"]
)
candidate2 = Candidate(
    102,
    "pavan",
    "pavan@gmail.com",
    "9100239511",
    ["html", "css", "Javascript", "bootstrap","react.js"],
    "B.Tech",
    2,
    ["Ecommerce website"]
)


# Create job
job1 = Job(
    201,
    "Python Developer",
    ["Python", "SQL", "Django"],
    0,
    "Hyderabad"
)
job2 = Job(
    202,
    "Front End Developer",
    ["html", "css", "react.js","mysql"],
    1,
    "Bangalore"
)

candidates = [candidate1,candidate2]
jobs = [job1,job2]

# Save data
fm.save_candidates(candidates)
fm.save_jobs(jobs)

# Load data
loaded_candidates = fm.load_candidates()
loaded_jobs = fm.load_jobs()

print("\n===== LOADED CANDIDATES =====")

for candidate in loaded_candidates:
    candidate.display_candidate()

print("\n===== LOADED JOBS =====")

for job in loaded_jobs:
    job.display_job()
