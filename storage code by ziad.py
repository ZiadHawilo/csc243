from study_task import StudyTask
from validation import (parse_int, check_task_id, check_course, check_priority,
                        check_estimated_minutes)

DEFAULT_FILE = "study_data.txt"


def task_to_line(task):
    """Turn one StudyTask object into one line of text."""
    session_texts = []
    for minutes in task.sessions:
        session_texts.append(str(minutes))
    if task.completed:
        done = "1"
    else:
        done = "0"
    return "{},{},{},{},{},{}\n".format(task.task_id, task.course, task.priority,
                                         task.estimated_minutes, done, ";".join(session_texts))


def line_to_task(line):
    """Read one line and create a StudyTask object. Returns (task, "") or (None, problem)."""
    parts = line.strip().split(",")
    if len(parts) != 6:
        return None, "expected 6 fields separated by commas"
    task_id = parse_int(parts[0])
    priority = parse_int(parts[2])
    minutes = parse_int(parts[3])
    if task_id is None or priority is None or minutes is None:
        return None, "ID, priority and estimated minutes must be whole numbers"
    problem = check_task_id(task_id)
    if problem == "":
        problem = check_course(parts[1])
    if problem == "":
        problem = check_priority(priority)
    if problem == "":
        problem = check_estimated_minutes(minutes)
    if problem == "" and parts[4] != "0" and parts[4] != "1":
        problem = "completed flag must be 0 or 1"
    sessions = []
    if problem == "" and parts[5] != "":
        for piece in parts[5].split(";"):
            value = parse_int(piece)
            if value is None or value <= 0:
                problem = "sessions must be positive whole numbers"
            else:
                sessions.append(value)
    if problem != "":
        return None, problem
    task = StudyTask(task_id, parts[1].strip().upper(), priority, minutes, parts[4] == "1")
    task.sessions = sessions
    return task, ""


def save_planner(planner, filename):
    """Write all tasks to a text file. Returns (True/False, message)."""
    ids = list(planner.tasks.keys())
    ids.sort()
    try:
        out_file = open(filename, "w")
        for task_id in ids:
            out_file.write(task_to_line(planner.tasks[task_id]))
        out_file.close()
    except IOError:
        return False, "Could not write to file '{}'.".format(filename)
    return True, "Saved {} tasks to '{}'.".format(len(ids), filename)


def load_planner(planner, filename):
    """Read tasks from a file and create StudyTask objects again.
    Existing records are replaced only if the WHOLE file is valid."""
    try:
        in_file = open(filename, "r")
    except FileNotFoundError:
        return False, "File '{}' was not found. Nothing was loaded.".format(filename)
    except IOError:
        return False, "File '{}' could not be opened. Nothing was loaded.".format(filename)
    new_tasks = {}
    error = ""
    line_number = 0
    try:
        for line in in_file:
            line_number = line_number + 1
            if line.strip() != "" and error == "":
                task, problem = line_to_task(line)
                if problem != "":
                    error = "Line {}: {}.".format(line_number, problem.rstrip("."))
                elif task.task_id in new_tasks:
                    error = "Line {}: duplicate task ID {}.".format(line_number, task.task_id)
                else:
                    new_tasks[task.task_id] = task
    except UnicodeDecodeError:
        error = "The file is not a readable text file."
    in_file.close()
    if error != "":
        return False, error + " Nothing was loaded."
    planner.tasks = new_tasks
    return True, "Loaded {} tasks from '{}'.".format(len(new_tasks), filename)
