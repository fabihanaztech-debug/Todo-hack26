#!/usr/bin/env python3
"""
Todo CLI Application - Phase I

A simple in-memory Python console application for managing todo tasks.
Features:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
"""

# Global variables for tasks storage
tasks = []  # List of task dictionaries
next_id = 1  # Auto-incrementing ID starting from 1


def display_menu():
    """Display the main menu options."""
    print("\n--- Todo Application ---")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("------------------------")


def find_task_by_id(task_id):
    """Find and return a task by its ID."""
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


def add_task(title, description=""):
    """Add a new task with the given title and description."""
    global next_id
    
    # Validate title is not empty
    if not title.strip():
        return False, "Title cannot be empty"
    
    # Create new task
    new_task = {
        'id': next_id,
        'title': title.strip(),
        'description': description.strip(),
        'status': 'pending'
    }
    
    tasks.append(new_task)
    task_id = next_id
    next_id += 1
    
    return True, f"Task added successfully with ID: {task_id}"


def view_tasks():
    """Return a formatted string of all tasks."""
    if not tasks:
        return "No tasks available."
    
    result = "\n--- Task List ---"
    for task in tasks:
        status_symbol = "✓" if task['status'] == 'completed' else "○"
        result += f"\n{task['id']}. [{status_symbol}] {task['title']} ({task['status']})"
        if task['description']:
            result += f" - {task['description']}"
    result += "\n-----------------"
    
    return result


def update_task(task_id, new_title, new_description):
    """Update the title and description of an existing task."""
    # Validate title is not empty
    if not new_title.strip():
        return False, "Title cannot be empty"
    
    task = find_task_by_id(task_id)
    if not task:
        return False, f"Task with ID {task_id} not found"
    
    task['title'] = new_title.strip()
    task['description'] = new_description.strip()
    
    return True, f"Task {task_id} updated successfully"


def delete_task(task_id):
    """Delete a task by its ID."""
    global tasks
    
    task = find_task_by_id(task_id)
    if not task:
        return False, f"Task with ID {task_id} not found"
    
    tasks = [task for task in tasks if task['id'] != task_id]
    return True, f"Task {task_id} deleted successfully"


def toggle_task_status(task_id):
    """Toggle the status of a task between 'pending' and 'completed'."""
    task = find_task_by_id(task_id)
    if not task:
        return False, f"Task with ID {task_id} not found"
    
    if task['status'] == 'pending':
        task['status'] = 'completed'
        return True, f"Task {task_id} marked as completed"
    else:
        task['status'] = 'pending'
        return True, f"Task {task_id} marked as pending"


def get_task_details():
    """Get task details from user input."""
    title = input("Enter task title (required): ").strip()
    
    if not title:
        return None, "Title cannot be empty"
    
    description = input("Enter task description (optional, press Enter to skip): ").strip()
    
    return {'title': title, 'description': description}, None


def get_task_id():
    """Get task ID from user input with validation."""
    try:
        task_id = int(input("Enter task ID: "))
        return task_id, None
    except ValueError:
        return None, "Invalid ID format. Please enter a number."


def main():
    """Main application loop."""
    print("Welcome to the Todo Application!")
    
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                # Add Task
                print("\n--- Add Task ---")
                title = input("Enter task title (required): ").strip()
                
                if not title:
                    print("Error: Title cannot be empty")
                    continue
                
                description = input("Enter task description (optional): ").strip()
                
                success, message = add_task(title, description)
                print(message)
                
            elif choice == '2':
                # View All Tasks
                print(view_tasks())
                
            elif choice == '3':
                # Update Task
                print("\n--- Update Task ---")
                task_id, error = get_task_id()
                
                if error:
                    print(f"Error: {error}")
                    continue
                
                task = find_task_by_id(task_id)
                if not task:
                    print(f"Error: Task with ID {task_id} not found")
                    continue
                
                print(f"Current task: {task['title']}")
                
                new_title = input(f"Enter new title (current: '{task['title']}'): ").strip()
                if not new_title:
                    print("Error: Title cannot be empty")
                    continue
                
                new_description = input(f"Enter new description (current: '{task['description']}'): ").strip()
                
                success, message = update_task(task_id, new_title, new_description)
                print(message)
                
            elif choice == '4':
                # Delete Task
                print("\n--- Delete Task ---")
                task_id, error = get_task_id()
                
                if error:
                    print(f"Error: {error}")
                    continue
                
                success, message = delete_task(task_id)
                print(message)
                
            elif choice == '5':
                # Mark Task Complete/Incomplete
                print("\n--- Mark Task Complete/Incomplete ---")
                task_id, error = get_task_id()
                
                if error:
                    print(f"Error: {error}")
                    continue
                
                success, message = toggle_task_status(task_id)
                print(message)
                
            elif choice == '6':
                # Exit
                print("Thank you for using the Todo Application. Goodbye!")
                break
                
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
                
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()