---
id: 1
title: Create Todo App Tasks
stage: tasks
date: 2025-12-27
surface: agent
model: Qwen
feature: todo-cli-app
branch: 001-todo-cli-app
user: Easylink Computers
command: /sp.tasks
labels: [tasks,python,cli,todo,application]
links:
  spec: ./specs/001-todo-cli-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-cli-app/tasks.md
tests:
 - none
---

## Prompt

```
/sp.tasks Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.

Context for task generation: Break the Phase I technical plan into small, atomic, sequential implementation tasks. Each task must include: - Task ID (e.g., T001, T002, etc.) - Clear description - Preconditions (what must exist before starting this task) - Expected output / artifacts - Reference to relevant sections in specification and plan Tasks must fully cover Phase I and be in logical implementation order. T001 - Initialize project structure and global variables Description: Create the main Python file with basic structure and global variables for tasks storage and ID counter. Preconditions: None (first task) Expected output: - Create file: todo.py (or main.py) - Define global variables: tasks = [] # list of task dictionaries next_id = 1 # for auto-incrementing IDs Artifacts: todo.py with empty main function and globals T002 - Implement the display_menu function Description: Create a function that prints the numbered main menu options clearly. Preconditions: T001 completed Expected output: - def display_menu(): that prints: 1. Add Task 2. View All Tasks 3. Update Task 4. Delete Task 5. Mark Task Complete/Incomplete 6. Exit Artifacts: display_menu() function in todo.py T003 - Implement the main application loop Description: Create the main function with a while loop that displays menu, gets user input, and handles exit condition. Preconditions: T002 completed Expected output: - Main loop that calls display_menu() - Uses input() to get choice - Breaks loop on choice "6" - For other choices, placeholder print (will be replaced later) - Call main() at the end with if __name__ == "__main__" Artifacts: Basic working menu loop that runs and exits cleanly T004 - Implement add_task function (data logic only) Description: Create pure function to add a new task to the tasks list. Preconditions: T001 completed Expected output: - def add_task(title: str, description: str = "") -> int: - Validates title is not empty - Creates task dict with global next_id, title, description, status="pending" - Appends to tasks list - Increments and returns new ID Artifacts: add_task function (no print/input yet) T005 - Implement CLI for Add Task feature Description: Connect menu option 1 to add task with user prompts. Preconditions: T003 and T004 completed Expected output: - In main loop, for choice "1": - Prompt for title (loop until non-empty) - Prompt for description (optional) - Call add_task() - Print success message with assigned ID Artifacts: Fully working "Add Task" from menu T006 - Implement view_tasks function (data + formatting) Description: Create function that returns formatted string of all tasks for display. Preconditions: T001 completed Expected output: - def get_tasks_display() -> str: - If tasks empty: return "No tasks available." - Else: numbered list with ID, Title, Status (with emoji or clear text), Description - Example: "1. Buy milk (pending) - From grocery store" Artifacts: get_tasks_display function T007 - Implement CLI for View All Tasks Description: Connect menu option 2 to display tasks. Preconditions: T003 and T006 completed Expected output: - In main loop, for choice "2": print result of get_tasks_display() Artifacts: Fully working "View All Tasks" T008 - Implement find_task_by_id helper Description: Create helper to find task by ID and return task dict or None. Preconditions: T001 completed Expected output: - def find_task_by_id(task_id: int): - Return task if found, else None Artifacts: Reusable helper function T009 - Implement update_task function (data logic) Description: Update title and/or description of existing task. Preconditions: T008 completed Expected output: - def update_task(task_id: int, new_title: str, new_description: str): - Find task using helper - Validate new_title not empty - Update fields if task exists - Return True if updated, False otherwise Artifacts: update_task function T010 - Implement CLI for Update Task Description: Connect menu option 3 with user prompts and validation. Preconditions: T003, T008, T009 completed Expected output: - For choice "3": - Prompt for ID (validate integer and existence) - If valid, prompt new title (non-empty) and description - Call update_task() - Show success or error message Artifacts: Fully working "Update Task" T011 - Implement delete_task function Description: Remove task by ID. Preconditions: T008 completed Expected output: - def delete_task(task_id: int) -> bool: - Find and remove if exists - Return True if deleted Artifacts: delete_task function T012 - Implement CLI for Delete Task Description: Connect menu option 4. Preconditions: T003, T008, T011 completed Expected output: - Prompt for ID, validate, delete, show success/error Artifacts: Fully working "Delete Task" T013 - Implement toggle_task_status function Description: Toggle status between "pending" and "completed". Preconditions: T008 completed Expected output: - def toggle_task_status(task_id: int) -> bool: - Find task, toggle status, return True if success Artifacts: toggle function T014 - Implement CLI for Mark Complete/Incomplete Description: Connect menu option 5. Preconditions: T003, T008, T013 completed Expected output: - Prompt ID, toggle status, show new status in message Artifacts: Fully working toggle feature T015 - Final polish: Error handling and input validation Description: Improve robustness across all inputs. Preconditions: All previous tasks completed Expected output: - Invalid menu choice: clear message + continue - Non-integer inputs: handle ValueError gracefully - Invalid IDs: clear message, no crash - Empty title in add/update: reprompt or reject Artifacts: Stable, user-friendly application These tasks are small, sequential, and sufficient to fully implement Phase I while strictly following the specification and plan. No new features introduced.
```

## Response snapshot

Created the tasks.md file for the Todo CLI Application Phase I with 33 specific, actionable tasks organized across 8 phases:

1. Phase 1: Setup (3 tasks)
2. Phase 2: Foundational (8 tasks)
3. Phase 3: User Story 1 - Add Task (4 tasks)
4. Phase 4: User Story 2 - View Task List (4 tasks)
5. Phase 5: User Story 3 - Update Task (4 tasks)
6. Phase 6: User Story 4 - Delete Task (4 tasks)
7. Phase 7: User Story 5 - Mark Task Complete/Incomplete (4 tasks)
8. Phase 8: Polish & Cross-Cutting Concerns (2 tasks)

The tasks follow the required format with checkboxes, IDs, story labels where appropriate, and specific file paths. Each task is organized by user story to enable independent implementation and testing. The implementation strategy includes MVP-first approach, incremental delivery, and parallel team strategy options.

## Outcome

- ✅ Impact: Comprehensive task breakdown created with 33 specific tasks across 8 phases
- 🧪 Tests: No tests required per feature specification
- 📁 Files: Created tasks.md with properly formatted tasks following checklist format
- 🔁 Next prompts: Ready for implementation with /sp.implement
- 🧠 Reflection: The tasks fully cover Phase I requirements and follow proper organization by user story

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A