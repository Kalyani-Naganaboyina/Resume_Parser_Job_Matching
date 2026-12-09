
from candidate_manager import CandidateManager
from job_manager import JobManager
from resume_parser import ResumeParser
from job_matcher import JobMatcher
from file_manager import FileManager
from candidate import Candidate


# Initialize objects
candidate_manager = CandidateManager()
job_manager = JobManager()
resume_parser = ResumeParser()
matcher = JobMatcher()
file_manager = FileManager()


# Load existing data
candidate_manager.candidates = file_manager.load_candidates()
job_manager.jobs = file_manager.load_jobs()


# Candidate Management Menu
def candidate_menu():

    while True:
        print("\n===== CANDIDATE MANAGEMENT =====")
        print("1. Add Candidate")
        print("2. View Candidates")
        print("3. Search Candidate")
        print("4. Update Candidate")
        print("5. Delete Candidate")
        print("6. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            candidate_manager.add_candidate()
            file_manager.save_candidates(
                candidate_manager.candidates
            )

        elif choice == "2":
            candidate_manager.view_candidates()

        elif choice == "3":
            candidate_manager.search_candidate()

        elif choice == "4":
            candidate_manager.update_candidate()
            file_manager.save_candidates(
                candidate_manager.candidates
            )

        elif choice == "5":
            candidate_manager.delete_candidate()
            file_manager.save_candidates(
                candidate_manager.candidates
            )

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# Job Management Menu
def job_menu():

    while True:
        print("\n===== JOB MANAGEMENT =====")
        print("1. Add Job")
        print("2. View Jobs")
        print("3. Search Job")
        print("4. Update Job")
        print("5. Close Job")
        print("6. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            job_manager.add_job()
            file_manager.save_jobs(job_manager.jobs)

        elif choice == "2":
            job_manager.view_jobs()

        elif choice == "3":
            job_manager.search_job()

        elif choice == "4":
            job_manager.update_job()
            file_manager.save_jobs(job_manager.jobs)

        elif choice == "5":
            job_manager.close_job()
            file_manager.save_jobs(job_manager.jobs)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# Parse Resume from Text File
def parse_resume_file():

    path = input("Enter resume file path: ")

    data = resume_parser.parse_resume(path)

    if not data:
        return

    print("\n===== EXTRACTED RESUME DETAILS =====")

    for key, value in data.items():
        print(key.capitalize(), ":", value)

    candidate_id = int(input("\nEnter Candidate ID: "))

    for c in candidate_manager.candidates:
        if c.candidate_id == candidate_id:
            print("Candidate ID already exists!")
            return

    if not data["name"] or not data["email"] or not data["mobile"]:
        print("Required resume details are missing!")
        return

    candidate = Candidate(
        candidate_id,
        data["name"],
        data["email"],
        data["mobile"],
        data["skills"],
        data["education"],
        data["experience"],
        data["projects"]
    )

    candidate_manager.candidates.append(candidate)

    file_manager.save_candidates(
        candidate_manager.candidates
    )

    print("Resume parsed and candidate registered successfully!")


# Find Jobs for a Candidate
def candidate_job_matching():

    candidate_id = int(input("Enter Candidate ID: "))

    for candidate in candidate_manager.candidates:
        if candidate.candidate_id == candidate_id:

            matcher.find_matching_jobs(
                candidate,
                job_manager.jobs
            )
            return

    print("Candidate not found!")


# Find Candidates for a Job
def job_candidate_matching():

    job_id = int(input("Enter Job ID: "))

    for job in job_manager.jobs:
        if job.job_id == job_id:

            matcher.find_matching_candidates(
                job,
                candidate_manager.candidates
            )
            return

    print("Job not found!")


# Missing Skills Report
def missing_skills_report():

    print("\n===== MISSING SKILLS REPORT =====")

    found = False

    for candidate in candidate_manager.candidates:

        for job in job_manager.jobs:

            if job.status == "Closed":
                continue

            if candidate.experience < job.min_experience:
                continue

            matching, missing, score = matcher.calculate_match(
                candidate, job
            )

            found = True

            print("\nCandidate:", candidate.name)
            print("Job:", job.title)
            print("Missing Skills:", sorted(missing))
            print("Match Score:", round(score, 2), "%")

    if not found:
        print("No eligible candidate-job combinations found!")


# Main Application
while True:

    print("\n========================================")
    print("   RESUME PARSER & JOB MATCHING SYSTEM")
    print("========================================")

    print("1. Candidate Management")
    print("2. Job Management")
    print("3. Parse Resume from Text File")
    print("4. Find Matching Jobs for Candidate")
    print("5. Find Matching Candidates for Job")
    print("6. Missing Skills Report")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        candidate_menu()

    elif choice == "2":
        job_menu()

    elif choice == "3":
        parse_resume_file()

    elif choice == "4":
        candidate_job_matching()

    elif choice == "5":
        job_candidate_matching()

    elif choice == "6":
        missing_skills_report()

    elif choice == "7":
        print("\nThank you for using the application!")
        break

    else:
        print("Invalid choice! Please try again.")
