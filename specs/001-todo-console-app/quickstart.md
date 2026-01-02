# Quickstart Guide for Phase I Todo Console Application

## Running the Application

1. Ensure Python 3.x is installed on your system
2. Navigate to the project directory
3. Run the application with: `python todo_app.py`
4. Follow the on-screen menu prompts to interact with your todo list

## Available Commands

- **1. Add Task**: Enter a new task description
- **2. View Tasks**: Display all tasks with their IDs and status
- **3. Update Task**: Modify a task's description by providing its ID
- **4. Delete Task**: Remove a task by providing its ID
- **5. Mark Complete**: Mark a task as complete by providing its ID
- **6. Mark Incomplete**: Mark a task as incomplete by providing its ID
- **7. Exit**: Quit the application

## Example Usage

```
Welcome to the Todo App!
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit
Choose an option: 1
Enter task description: Buy groceries
Task added with ID: 1

Choose an option: 2
ID | Status | Description
1  | Incomplete | Buy groceries
```

## Error Handling

- If you enter an invalid task ID, you'll receive an appropriate error message
- If the task list is empty, the application will notify you
- Invalid menu choices will be rejected with a prompt to try again