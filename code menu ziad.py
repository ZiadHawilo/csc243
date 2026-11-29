from menu_a import ask_valid
from study_planner import check_budget
from storage import save_planner, load_planner, DEFAULT_FILE


def handle_plan(planner):
    print("--- Daily study plan ---")
    if len(planner.get_unfinished_sorted()) == 0:
        print("There are no unfinished tasks to plan.")
        return
    budget = ask_valid("Daily time budget (minutes): ", check_budget)
    plan, skipped, used = planner.build_daily_plan(budget)
    if len(plan) == 0:
        print("No unfinished task fits in {} minutes.".format(budget))
    else:
        print("Plan for {} minutes:".format(budget))
        for task in plan:
            print("  " + str(task))
        print("Planned time: {} min, free time: {} min".format(used, budget - used))
    if len(skipped) > 0:
        print("Skipped (did not fit):")
        for task in skipped:
            print("  " + str(task))


def handle_summary(planner):
    print("--- Course summary ---")
    summary = planner.get_course_summary()
    if len(summary) == 0:
        print("There are no tasks to summarise.")
        return
    courses = list(summary.keys())
    courses.sort()
    print("{:<8} {:>9} {:>10} {:>9} {:>7} {:>7}".format(
        "Course", "Completed", "Unfinished", "Estimated", "Actual", "Diff"))
    for course in courses:
        row = summary[course]
        if row["completed"] == 0:
            print("{:<8} {:>9} {:>10} {:>9} {:>7} {:>7}".format(
                course, 0, row["unfinished"], "-", "-", "-"))
        else:
            print("{:<8} {:>9} {:>10} {:>9} {:>7} {:>+7}".format(
                course, row["completed"], row["unfinished"],
                row["estimated"], row["actual"], row["difference"]))
    print("(Estimated, Actual and Diff use completed tasks only. Diff = actual - estimated.)")


def ask_filename():
    name = input("File name (Enter for {}): ".format(DEFAULT_FILE)).strip()
    if name == "":
        name = DEFAULT_FILE
    return name


def handle_save(planner):
    print("--- Save ---")
    ok, message = save_planner(planner, ask_filename())
    print(message)


def handle_load(planner):
    print("--- Load ---")
    ok, message = load_planner(planner, ask_filename())
    print(message)
