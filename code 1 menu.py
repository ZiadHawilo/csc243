from study_planner import StudyPlanner
from menu_a import (handle_add, handle_edit, handle_search, handle_list,
                    handle_session, handle_complete)
from menu_b import handle_plan, handle_summary, handle_save, handle_load


def show_menu():
    print("")
    print("===== STUDY TASK PLANNER =====")
    print(" 1. Add task")
    print(" 2. Edit task")
    print(" 3. Search tasks")
    print(" 4. List all tasks")
    print(" 5. Record study session")
    print(" 6. Mark task completed")
    print(" 7. Create daily plan")
    print(" 8. Course summary")
    print(" 9. Save to file")
    print("10. Load from file")
    print(" 0. Exit")


def run_choice(planner, choice):
    """Call the handler for a valid menu number."""
    if choice == 1:
        handle_add(planner)
    elif choice == 2:
        handle_edit(planner)
    elif choice == 3:
        handle_search(planner)
    elif choice == 4:
        handle_list(planner)
    elif choice == 5:
        handle_session(planner)
    elif choice == 6:
        handle_complete(planner)
    elif choice == 7:
        handle_plan(planner)
    elif choice == 8:
        handle_summary(planner)
    elif choice == 9:
        handle_save(planner)
    elif choice == 10:
        handle_load(planner)


def main():
    planner = StudyPlanner()
    running = True
    while running:
        show_menu()
        text = input("Choose 0-10: ").strip()
        if text.isdigit() and 0 <= int(text) <= 10:
            choice = int(text)
            if choice == 0:
                print("Goodbye!")
                running = False
            else:
                run_choice(planner, choice)
        else:
            print("Invalid choice '{}'. Please type a number from 0 to 10.".format(text))


main()