# Application Interface Contract: Todo CLI Application - Phase I

## Core Functions

### Data Management Functions (Pure Logic, no print/input)

#### add_task(title, description)
- **Input**: title (string, non-empty), description (string, optional)
- **Output**: task_id (integer) or error
- **Behavior**: Creates a new task with auto-incremented ID and "pending" status
- **Validation**: Title must be non-empty
- **Side Effects**: Adds task to in-memory list, increments next_id

#### view_tasks()
- **Input**: None
- **Output**: List of task dictionaries or empty list
- **Behavior**: Returns all tasks in the system
- **Side Effects**: None

#### find_task_by_id(task_id)
- **Input**: task_id (integer)
- **Output**: task dictionary or None
- **Behavior**: Finds and returns task with given ID
- **Side Effects**: None

#### update_task(task_id, new_title, new_description)
- **Input**: task_id (integer), new_title (string, non-empty), new_description (string)
- **Output**: Success/error
- **Behavior**: Updates the specified task with new values
- **Validation**: Title must be non-empty
- **Side Effects**: Modifies task in in-memory list

#### delete_task(task_id)
- **Input**: task_id (integer)
- **Output**: Success/error
- **Behavior**: Removes task from in-memory list
- **Side Effects**: Modifies in-memory list

#### toggle_task_status(task_id)
- **Input**: task_id (integer)
- **Output**: Success/error
- **Behavior**: Toggles task status between "pending" and "completed"
- **Side Effects**: Modifies task in in-memory list

### CLI/Presentation Functions

#### display_menu()
- **Input**: None
- **Output**: None (prints menu to console)
- **Behavior**: Shows the main menu options

#### get_user_choice()
- **Input**: None
- **Output**: Integer (user's menu choice)
- **Behavior**: Gets and validates user input for menu choice

#### get_task_details()
- **Input**: None
- **Output**: Dictionary with title and description
- **Behavior**: Gets user input for task details with validation