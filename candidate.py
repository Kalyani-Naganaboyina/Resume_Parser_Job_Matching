
class Candidate:
    def __init__(self, candidate_id, name, email, mobile,
                 skills, education, experience, projects):

        self.candidate_id = candidate_id
        self.name = name
        self.email = email
        self.mobile = mobile
        self.skills = skills
        self.education = education
        self.experience = experience
        self.projects = projects

    def display_candidate(self):
        print("\n----- CANDIDATE DETAILS -----")
        print("Candidate ID:", self.candidate_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Mobile:", self.mobile)
        print("Skills:", ", ".join(self.skills))
        print("Education:", self.education)
        print("Experience:", self.experience)
        print("Projects:", ", ".join(self.projects))
