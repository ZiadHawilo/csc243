def check_budget(minutes):
    """Check the daily time budget (must be a positive number of minutes)."""
    if minutes <= 0:
        return "Daily time budget must be a positive whole number of minutes."
    return ""


class StudyPlanner:
    """Stores every StudyTask in a dictionary: key = task ID, value = StudyTask object."""

    def __init__(self):
        self.tasks = {}

    def get_unfinished_sorted(self):
        """Return unfinished tasks ordered by priority (1 first), then by task ID."""
        keys = []
        for task_id in self.tasks:
            task = self.tasks[task_id]
            if not task.completed:
                keys.append((task.priority, task_id))
        keys.sort()
        ordered = []
        for pair in keys:
            ordered.append(self.tasks[pair[1]])
        return ordered

    def build_daily_plan(self, budget):
        """Greedy plan. A task is added only if its FULL estimated time still fits in the
        budget; otherwise it is skipped and the next task is checked.
        Returns (plan, skipped, used_minutes)."""
        plan = []
        skipped = []
        used = 0
        for task in self.get_unfinished_sorted():
            if used + task.estimated_minutes < budget:
                plan.append(task)
                used = used + task.estimated_minutes
            else:
                skipped.append(task)
        return plan, skipped, used

    def get_course_summary(self):
        """For each course: completed count, unfinished count, and (for completed tasks
        only) total estimated minutes, total actual minutes and difference (actual - estimated).
        Returns a dictionary: course -> dictionary of numbers."""
        summary = {}
        for task_id in self.tasks:
            task = self.tasks[task_id]
            if task.course not in summary:
                summary[task.course] = {"completed": 0, "unfinished": 0,
                                        "estimated": 0, "actual": 0, "difference": 0}
            row = summary[task.course]
            if task.completed:
                row["completed"] = row["completed"] + 1
                row["estimated"] = row["estimated"] + task.estimated_minutes
                row["actual"] = row["actual"] + task.get_total_actual_minutes()
            else:
                row["unfinished"] = row["unfinished"] + 1
        for course in summary:
            row = summary[course]
            row["difference"] = row["actual"] - row["estimated"]
        return summary

