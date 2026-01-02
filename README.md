# Todo Console Application

A simple in-memory Python console application for managing a todo list. Users can add, view, update, delete, and mark tasks as complete/incomplete.

## Features

- Add new tasks with descriptions
- View all tasks with their ID, description, and completion status
- Update task descriptions
- Delete tasks
- Mark tasks as complete or incomplete
- Input validation and error handling
- Menu-driven interface

## Requirements

- Python 3.x

## How to Run

1. Make sure you have Python installed on your system
2. Run the application using the command:
   ```bash
   python todo_app.py
   ```
3. Follow the on-screen menu prompts to interact with the application

## Usage

The application provides a menu with the following options:

1. **Add Task**: Create a new task with a description
2. **View All Tasks**: Display all tasks with their ID, status, and description
3. **Update Task**: Modify the description of an existing task
4. **Delete Task**: Remove a task from the list
5. **Mark Task Complete**: Change a task's status to complete
6. **Mark Task Incomplete**: Change a task's status to incomplete
7. **Exit**: Close the application

## Data Model

- **Task**: Each task has:
  - ID: A unique sequential identifier
  - Description: The task description text
  - Status: Boolean indicating if the task is complete (True) or incomplete (False)

## Architecture

The application follows a clean architecture with separation of concerns:

- **Task**: Represents a single todo item with validation
- **TaskStorage**: Manages in-memory storage of tasks
- **TaskManager**: Handles all business logic operations
- **TodoApp**: Provides the CLI interface and user interaction

## Error Handling

The application includes comprehensive error handling for:
- Invalid task IDs
- Empty task descriptions
- Non-existent tasks
- Invalid menu choices
- Empty task lists

## Persistence

This application stores all data in memory only. When the application exits, all tasks are lost. This is intentional for the Phase I specification.