
from job_manager import JobManager

manager = JobManager()

while True:

    print("\n===== JOB MANAGEMENT =====")
    print("1. Add Job")
    print("2. View Jobs")
    print("3. Search Job")
    print("4. Update Job")
    print("5. Close Job")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_job()

    elif choice == "2":
        manager.view_jobs()

    elif choice == "3":
        manager.search_job()

    elif choice == "4":
        manager.update_job()

    elif choice == "5":
        manager.close_job()

    elif choice == "6":
        print("Exiting Job Management...")
        break

    else:
        print("Invalid choice!")
