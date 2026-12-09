
from candidate_manager import CandidateManager

manager = CandidateManager()

while True:

    print("\n===== CANDIDATE MANAGEMENT =====")
    print("1. Add Candidate")
    print("2. View Candidates")
    print("3. Search Candidate")
    print("4. Update Candidate")
    print("5. Delete Candidate")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_candidate()

    elif choice == "2":
        manager.view_candidates()

    elif choice == "3":
        manager.search_candidate()

    elif choice == "4":
        manager.update_candidate()

    elif choice == "5":
        manager.delete_candidate()

    elif choice == "6":
        print("Exiting Candidate Management...")
        break

    else:
        print("Invalid choice!")
