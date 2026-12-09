
from candidate import Candidate

class CandidateManager:

    def __init__(self):
        self.candidates = []

    # Add Candidate
    def add_candidate(self):
        candidate_id = int(input("Enter Candidate ID: "))

        for candidate in self.candidates:
            if candidate.candidate_id == candidate_id:
                print("Candidate ID already exists!")
                return

        name = input("Enter Name: ")
        email = input("Enter Email: ")
        mobile = input("Enter Mobile: ")
        skills = input("Enter Skills (comma separated): ").split(",")
        education = input("Enter Education: ")
        experience = int(input("Enter Experience in years: "))
        projects = input("Enter Projects (comma separated): ").split(",")

        candidate = Candidate(
            candidate_id, name, email, mobile,
            [s.strip() for s in skills],
            education, experience,
            [p.strip() for p in projects]
        )

        self.candidates.append(candidate)
        print("Candidate added successfully!")

    # View All Candidates
    def view_candidates(self):
        if not self.candidates:
            print("No candidates found!")
            return

        for candidate in self.candidates:
            candidate.display_candidate()

    # Search Candidate
    def search_candidate(self):
        candidate_id = int(input("Enter Candidate ID: "))

        for candidate in self.candidates:
            if candidate.candidate_id == candidate_id:
                candidate.display_candidate()
                return

        print("Candidate not found!")

    # Update Candidate
    def update_candidate(self):
        candidate_id = int(input("Enter Candidate ID: "))

        for candidate in self.candidates:
            if candidate.candidate_id == candidate_id:

                candidate.name = input("Enter New Name: ")
                candidate.email = input("Enter New Email: ")
                candidate.mobile = input("Enter New Mobile: ")

                candidate.skills = [
                    s.strip() for s in
                    input("Enter New Skills: ").split(",")
                ]

                candidate.education = input("Enter New Education: ")
                candidate.experience = int(
                    input("Enter New Experience: ")
                )

                candidate.projects = [
                    p.strip() for p in
                    input("Enter New Projects: ").split(",")
                ]

                print("Candidate updated successfully!")
                return

        print("Candidate not found!")

    # Delete Candidate
    def delete_candidate(self):
        candidate_id = int(input("Enter Candidate ID: "))

        for candidate in self.candidates:
            if candidate.candidate_id == candidate_id:
                self.candidates.remove(candidate)
                print("Candidate deleted successfully!")
                return

        print("Candidate not found!")
