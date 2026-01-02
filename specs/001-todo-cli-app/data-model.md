# Data Model: Todo CLI Application - Phase I

## Task Entity

The application will use a single data entity:

**Task**: A dictionary with the following properties:
- `id`: Integer (unique, auto-incremented starting from 1)
- `title`: String (non-empty, required)
- `description`: String (optional, can be empty)
- `status`: String (either "pending" or "completed", default "pending")

### Validation Rules
- `id` must be a positive integer
- `title` must be a non-empty string
- `status` must be either "pending" or "completed"

### State Transitions
- A new Task starts with `status` = "pending"
- The `status` can be toggled between "pending" and "completed" using the toggle function

## Data Storage

- All tasks will be stored in a single Python list called `tasks`
- The list will contain Task dictionaries
- An integer variable `next_id` will track the next available ID, starting at 1
- Data exists only in memory and is lost when the program exits