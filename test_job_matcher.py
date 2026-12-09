
from candidate import Candidate
from job import Job
from job_matcher import JobMatcher

# Create candidate
candidate1 = Candidate(
    101,
    "Kalyani",
    "kalyani@gmail.com",
    "9876543210",
    ["Python", "SQL", "Java", "HTML"],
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

# Create jobs
job1 = Job(
    201,
    "Python Developer",
    ["Python", "SQL", "Django", "Java"],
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

# Store objects
candidates = [candidate1,candidate2]
jobs = [job1, job2]

# Create matcher
matcher = JobMatcher()

# Find jobs for candidate
matcher.find_matching_jobs(candidate1, jobs)
matcher.find_matching_jobs(candidate2, jobs)

# Find candidates for job
matcher.find_matching_candidates(job1, candidates)
matcher.find_matching_candidates(job2, candidates)
