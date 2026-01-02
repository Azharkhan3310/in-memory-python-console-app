"""
Todo Console Application - Phase I Implementation

A simple in-memory Python console application for managing a todo list.
Users can add, view, update, delete, and mark tasks as complete/incomplete.
"""


class Task:
    """
    Represents a single todo task with ID, description, and completion status.

    Attributes:
        id (int): Unique identifier for the task (positive integer)
        description (str): Text description of the task (non-empty)
        status (bool): Completion status (True for complete, False for incomplete)
    """

    def __init__(self, task_id, description, status=False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task (positive integer)
            description (str): Text description of the task (non-empty)
            status (bool): Completion status (default: False/incomplete)

        Raises:
            ValueError: If task_id is not a positive integer or description is empty/whitespace
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {task_id}")

        if not isinstance(description, str) or not description.strip():
            raise ValueError(f"Task description cannot be empty or whitespace only, got '{description}'")

        self.id = task_id
        self.description = description.strip()
        self.status = status  # False = incomplete, True = complete

    def __str__(self):
        """Return a string representation of the task."""
        status_str = "Complete" if self.status else "Incomplete"
        return f"{self.id} | {status_str} | {self.description}"

    def to_dict(self):
        """Convert task to dictionary format."""
        return {
            'id': self.id,
            'description': self.description,
            'status': self.status
        }

    @staticmethod
    def validate_description(description):
        """
        Validate that a task description is not empty or whitespace only.

        Args:
            description (str): The description to validate

        Returns:
            bool: True if valid, raises ValueError if invalid
        """
        if not isinstance(description, str) or not description.strip():
            raise ValueError(f"Task description cannot be empty or whitespace only, got '{description}'")
        return True

    @staticmethod
    def validate_task_id(task_id):
        """
        Validate that a task ID is a positive integer.

        Args:
            task_id (int): The task ID to validate

        Returns:
            bool: True if valid, raises ValueError if invalid
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {task_id}")
        return True


class TaskStorage:
    """
    Manages in-memory storage for tasks.
    Stores tasks in a list and maintains an auto-incrementing ID counter.
    """

    def __init__(self):
        """Initialize the task storage with an empty list and ID counter."""
        self.tasks = []  # List to store Task objects
        self.next_id = 1  # Counter for generating unique sequential IDs

    def get_next_id(self):
        """
        Get the next unique ID and increment the counter.

        Returns:
            int: The next unique ID
        """
        current_id = self.next_id
        self.next_id += 1
        return current_id

    def add_task(self, task):
        """
        Add a task to the storage.

        Args:
            task (Task): The task to add
        """
        self.tasks.append(task)

    def get_task_by_id(self, task_id):
        """
        Find and return a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task: The task with the given ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self):
        """
        Get all tasks in storage.

        Returns:
            list: List of all Task objects
        """
        return self.tasks.copy()  # Return a copy to prevent external modification

    def update_task(self, task_id, new_description=None, new_status=None):
        """
        Update a task's description and/or status by ID.

        Args:
            task_id (int): The ID of the task to update
            new_description (str, optional): New description for the task
            new_status (bool, optional): New status for the task

        Returns:
            bool: True if the task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            if new_description is not None:
                Task.validate_description(new_description)
                task.description = new_description.strip()
            if new_status is not None:
                task.status = new_status
            return True
        return False

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_complete(self, task_id):
        """
        Mark a task as complete by its ID.

        Args:
            task_id (int): The ID of the task to mark complete

        Returns:
            bool: True if the task was marked complete, False if not found
        """
        return self.update_task(task_id, new_status=True)

    def mark_incomplete(self, task_id):
        """
        Mark a task as incomplete by its ID.

        Args:
            task_id (int): The ID of the task to mark incomplete

        Returns:
            bool: True if the task was marked incomplete, False if not found
        """
        return self.update_task(task_id, new_status=False)

    def is_empty(self):
        """
        Check if the storage is empty.

        Returns:
            bool: True if there are no tasks, False otherwise
        """
        return len(self.tasks) == 0


class TaskManager:
    """
    Manages all task operations including adding, updating, deleting,
    and marking tasks as complete/incomplete.
    """

    def __init__(self):
        """Initialize the TaskManager with a TaskStorage instance."""
        self.storage = TaskStorage()

    def add_task(self, description):
        """
        Add a new task with the given description.

        Args:
            description (str): The description of the new task

        Returns:
            Task: The newly created task with a unique ID and incomplete status
        """
        Task.validate_description(description)
        task_id = self.storage.get_next_id()
        task = Task(task_id, description, status=False)
        self.storage.add_task(task)
        return task

    def get_all_tasks(self):
        """
        Get all tasks.

        Returns:
            list: List of all Task objects
        """
        return self.storage.get_all_tasks()

    def update_task(self, task_id, new_description=None):
        """
        Update a task's description by ID.

        Args:
            task_id (int): The ID of the task to update
            new_description (str, optional): New description for the task

        Returns:
            bool: True if the task was updated, False if not found
        """
        return self.storage.update_task(task_id, new_description=new_description)

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        return self.storage.delete_task(task_id)

    def mark_complete(self, task_id):
        """
        Mark a task as complete by its ID.

        Args:
            task_id (int): The ID of the task to mark complete

        Returns:
            bool: True if the task was marked complete, False if not found
        """
        return self.storage.mark_complete(task_id)

    def mark_incomplete(self, task_id):
        """
        Mark a task as incomplete by its ID.

        Args:
            task_id (int): The ID of the task to mark incomplete

        Returns:
            bool: True if the task was marked incomplete, False if not found
        """
        return self.storage.mark_incomplete(task_id)

    def get_task_by_id(self, task_id):
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the given ID, or None if not found
        """
        return self.storage.get_task_by_id(task_id)

    def is_empty(self):
        """
        Check if there are no tasks.

        Returns:
            bool: True if there are no tasks, False otherwise
        """
        return self.storage.is_empty()


class TodoApp:
    """
    Main application class that handles the CLI interface for the todo application.
    """

    def __init__(self):
        """Initialize the TodoApp with a TaskManager instance."""
        self.task_manager = TaskManager()

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*50)
        print("           TODO LIST APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("="*50)
        print("Choose an option (1-7): ", end="")

    def get_user_input(self):
        """Get and validate user input from the menu."""
        try:
            choice = input().strip()
            if not choice:
                return None
            return int(choice)
        except ValueError:
            return None

    def run(self):
        """Main application loop that handles user interaction."""
        print("Welcome to the Todo List Application!")

        while True:
            self.display_menu()
            choice = self.get_user_input()

            if choice is None:
                print("\nInvalid input. Please enter a number between 1 and 7.")
                continue

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_mark_complete()
            elif choice == 6:
                self.handle_mark_incomplete()
            elif choice == 7:
                print("\nThank you for using the Todo List Application. Goodbye!")
                break
            else:
                print(f"\nInvalid option '{choice}'. Please enter a number between 1 and 7.")

    def handle_add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        description = input("Enter task description: ").strip()

        if not description:
            print("Error: Task description cannot be empty.")
            return

        try:
            task = self.task_manager.add_task(description)
            print(f"Task added successfully! ID: {task.id}, Description: {task.description}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- All Tasks ---")
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<5} {'Status':<12} {'Description'}")
        print("-" * 50)
        for task in tasks:
            status = "Complete" if task.status else "Incomplete"
            print(f"{task.id:<5} {status:<12} {task.description}")

    def handle_update_task(self):
        """Handle updating a task description."""
        print("\n--- Update Task ---")

        if self.task_manager.is_empty():
            print("No tasks available to update.")
            return

        self.display_tasks_list()

        try:
            task_id_input = input("Enter the ID of the task to update: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return

            task_id = int(task_id_input)
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            new_description = input(f"Enter new description for task {task_id} (current: '{task.description}'): ").strip()
            if not new_description:
                print("Error: Task description cannot be empty.")
                return

            if self.task_manager.update_task(task_id, new_description):
                print(f"Task {task_id} updated successfully!")
            else:
                print(f"Error: Failed to update task {task_id}.")

        except ValueError:
            print("Error: Invalid task ID. Please enter a valid number.")

    def handle_delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")

        if self.task_manager.is_empty():
            print("No tasks available to delete.")
            return

        self.display_tasks_list()

        try:
            task_id_input = input("Enter the ID of the task to delete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return

            task_id = int(task_id_input)
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            confirm = input(f"Are you sure you want to delete task '{task.description}'? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                if self.task_manager.delete_task(task_id):
                    print(f"Task {task_id} deleted successfully!")
                else:
                    print(f"Error: Failed to delete task {task_id}.")
            else:
                print("Task deletion cancelled.")

        except ValueError:
            print("Error: Invalid task ID. Please enter a valid number.")

    def handle_mark_complete(self):
        """Handle marking a task as complete."""
        print("\n--- Mark Task Complete ---")

        if self.task_manager.is_empty():
            print("No tasks available to mark as complete.")
            return

        incomplete_tasks = [task for task in self.task_manager.get_all_tasks() if not task.status]

        if not incomplete_tasks:
            print("No incomplete tasks available to mark as complete.")
            return

        print("Incomplete tasks:")
        print(f"{'ID':<5} {'Description'}")
        print("-" * 30)
        for task in incomplete_tasks:
            print(f"{task.id:<5} {task.description}")

        try:
            task_id_input = input("Enter the ID of the task to mark complete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return

            task_id = int(task_id_input)
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            if task.status:
                print(f"Task {task_id} is already marked as complete.")
                return

            if self.task_manager.mark_complete(task_id):
                print(f"Task {task_id} marked as complete successfully!")
            else:
                print(f"Error: Failed to mark task {task_id} as complete.")

        except ValueError:
            print("Error: Invalid task ID. Please enter a valid number.")

    def handle_mark_incomplete(self):
        """Handle marking a task as incomplete."""
        print("\n--- Mark Task Incomplete ---")

        if self.task_manager.is_empty():
            print("No tasks available to mark as incomplete.")
            return

        complete_tasks = [task for task in self.task_manager.get_all_tasks() if task.status]

        if not complete_tasks:
            print("No complete tasks available to mark as incomplete.")
            return

        print("Complete tasks:")
        print(f"{'ID':<5} {'Description'}")
        print("-" * 30)
        for task in complete_tasks:
            print(f"{task.id:<5} {task.description}")

        try:
            task_id_input = input("Enter the ID of the task to mark incomplete: ").strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return

            task_id = int(task_id_input)
            task = self.task_manager.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            if not task.status:
                print(f"Task {task_id} is already marked as incomplete.")
                return

            if self.task_manager.mark_incomplete(task_id):
                print(f"Task {task_id} marked as incomplete successfully!")
            else:
                print(f"Error: Failed to mark task {task_id} as incomplete.")

        except ValueError:
            print("Error: Invalid task ID. Please enter a valid number.")

    def display_tasks_list(self):
        """Display a list of all tasks."""
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("No tasks available.")
            return

        print(f"{'ID':<5} {'Status':<12} {'Description'}")
        print("-" * 50)
        for task in tasks:
            status = "Complete" if task.status else "Incomplete"
            print(f"{task.id:<5} {status:<12} {task.description}")


if __name__ == "__main__":
    app = TodoApp()
    app.run()