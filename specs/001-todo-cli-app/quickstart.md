# Quickstart Guide: Todo CLI Application - Phase I

## Running the Application

1. Ensure you have Python 3.13+ installed on your system
2. Navigate to the application directory
3. Run the application with the command:
   ```bash
   python main.py
   ```
4. The application will start and display the main menu

## Using the Application

The application provides a menu-driven interface with 6 options:

1. **Add Task**: Enter a title (required) and description (optional) for a new task
2. **View All Tasks**: Displays all tasks with their ID, Title, Status, and Description
3. **Update Task**: Enter the ID of the task to update, then provide new title and description
4. **Delete Task**: Enter the ID of the task to remove from the list
5. **Mark Task Complete/Incomplete**: Enter the ID of the task to toggle its status
6. **Exit**: Gracefully exits the application

## Example Workflow

1. Select "Add Task" and enter a task title like "Buy groceries"
2. Select "View All Tasks" to see your task in the list
3. Select "Mark Task Complete/Incomplete" to toggle the status
4. Continue using the application to manage your tasks
5. Select "Exit" when finished

## Error Handling

- If you enter an invalid menu option, the application will show an error and display the menu again
- If you enter an invalid task ID, the application will show an error and ask for a valid ID
- If you try to add or update a task with an empty title, the application will reject it and ask again