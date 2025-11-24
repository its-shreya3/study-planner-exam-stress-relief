from storage import load_data, save_data
from planner import add_task, list_tasks, mark_task_completed, view_today_plan
from stress_relief import show_breathing_exercise, show_quick_tip, show_motivational_quote


def print_menu() -> None:
    print("\n==============================")
    print("  Study Planner – Exam Helper ")
    print("==============================")
    print("1. Add new study task")
    print("2. View all tasks")
    print("3. View today's plan")
    print("4. Mark task as completed")
    print("5. Stress relief: breathing exercise")
    print("6. Stress relief: quick tip")
    print("7. Stress relief: motivational quote")
    print("0. Exit")
    print("==============================")


def main() -> None:
    data = load_data()
    tasks = data["tasks"]

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
            save_data({"tasks": tasks})
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            view_today_plan(tasks)
        elif choice == "4":
            mark_task_completed(tasks)
            save_data({"tasks": tasks})
        elif choice == "5":
            show_breathing_exercise()
        elif choice == "6":
            show_quick_tip()
        elif choice == "7":
            show_motivational_quote()
        elif choice == "0":
            print("\nGood luck with your studies! 👋")
            save_data({"tasks": tasks})
            break
        else:
            print("❌ Invalid choice. Please select a valid option.")


if __name__ == "__main__":
    main()
