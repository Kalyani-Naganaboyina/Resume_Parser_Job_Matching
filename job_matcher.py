
class JobMatcher:

    # Compare candidate skills with job skills
    def calculate_match(self, candidate, job):

        candidate_skills = {
            skill.strip().lower()
            for skill in candidate.skills
        }

        required_skills = {
            skill.strip().lower()
            for skill in job.required_skills
        }

        matching_skills = candidate_skills.intersection(
            required_skills
        )

        missing_skills = required_skills.difference(
            candidate_skills
        )

        if len(required_skills) == 0:
            score = 0
        else:
            score = (len(matching_skills) / len(required_skills)) * 100

        return matching_skills, missing_skills, score

    # Find jobs matching a candidate
    def find_matching_jobs(self, candidate, jobs):

        print("\n===== CANDIDATE JOB MATCHING =====")

        found = False

        for job in jobs:

            if job.status == "Closed":
                continue

            if candidate.experience < job.min_experience:
                continue

            matching, missing, score = self.calculate_match(
                candidate, job
            )

            found = True

            print("\nJob Title:", job.title)
            print("Location:", job.location)
            print("Matching Skills:", sorted(matching))
            print("Missing Skills:", sorted(missing))
            print("Match Percentage:", round(score, 2), "%")

        if not found:
            print("No eligible active jobs found!")

    # Find candidates for a particular job
    def find_matching_candidates(self, job, candidates):

        if job.status == "Closed":
            print("This job is closed!")
            return

        print("\n===== MATCHING CANDIDATES =====")

        found = False

        for candidate in candidates:

            if candidate.experience < job.min_experience:
                continue

            matching, missing, score = self.calculate_match(
                candidate, job
            )

            found = True

            print("\nCandidate:", candidate.name)
            print("Matching Skills:", sorted(matching))
            print("Missing Skills:", sorted(missing))
            print("Match Percentage:", round(score, 2), "%")

        if not found:
            print("No eligible candidates found!")
