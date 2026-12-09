
from candidate import Candidate
from job import Job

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

candidate1.display_candidate()
candidate2.display_candidate()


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

job1.display_job()
job2.display_job()