import pytest
from unittest.mock import patch, MagicMock
from io import StringIO
from todo_app import TodoApp


class TestCLIIntegration:
    """Integration tests for the CLI interface and its interaction with the TaskManager."""

    def setup_method(self):
        """Set up a fresh TodoApp for each test."""
        self.app = TodoApp()

    def test_display_menu(self):
        """Test that the menu displays correctly."""
        # Capture the printed output
        import sys
        from io import StringIO

        captured_output = StringIO()
        sys.stdout = captured_output

        self.app.display_menu()

        # Restore stdout
        sys.stdout = sys.__stdout__

        output = captured_output.getvalue()
        assert "TODO LIST APPLICATION" in output
        assert "1. Add Task" in output
        assert "2. View All Tasks" in output
        assert "7. Exit" in output

    @patch('builtins.input', side_effect=['Test task description'])
    def test_handle_add_task(self, mock_input):
        """Test adding a task through the CLI."""
        initial_task_count = len(self.app.task_manager.get_all_tasks())
        self.app.handle_add_task()
        final_task_count = len(self.app.task_manager.get_all_tasks())

        assert final_task_count == initial_task_count + 1

    @patch('builtins.input', side_effect=[''])
    def test_handle_add_task_empty_description(self, mock_input):
        """Test adding a task with empty description through the CLI."""
        initial_task_count = len(self.app.task_manager.get_all_tasks())
        self.app.handle_add_task()
        final_task_count = len(self.app.task_manager.get_all_tasks())

        assert final_task_count == initial_task_count  # No task added

    def test_handle_view_tasks_empty(self):
        """Test viewing tasks when the list is empty."""
        # Clear all tasks first
        tasks = self.app.task_manager.get_all_tasks().copy()
        for task in tasks:
            self.app.task_manager.delete_task(task.id)

        # This should not raise an exception
        self.app.handle_view_tasks()

    def test_handle_view_tasks_with_tasks(self):
        """Test viewing tasks when the list has tasks."""
        # Add a task first
        self.app.task_manager.add_task("Test task")

        # This should not raise an exception
        self.app.handle_view_tasks()

    @patch('builtins.input', side_effect=['1', 'Updated description'])
    def test_handle_update_task(self, mock_input):
        """Test updating a task through the CLI."""
        # Add a task first
        task = self.app.task_manager.add_task("Original task")

        initial_task = self.app.task_manager.get_task_by_id(task.id)
        assert initial_task.description == "Original task"

        self.app.handle_update_task()

        updated_task = self.app.task_manager.get_task_by_id(task.id)
        assert updated_task.description == "Updated description"

    @patch('builtins.input', side_effect=['1', 'y'])
    def test_handle_delete_task(self, mock_input):
        """Test deleting a task through the CLI."""
        # Add a task first
        task = self.app.task_manager.add_task("Task to delete")

        initial_task_count = len(self.app.task_manager.get_all_tasks())
        assert initial_task_count == 1

        self.app.handle_delete_task()

        final_task_count = len(self.app.task_manager.get_all_tasks())
        assert final_task_count == 0

    @patch('builtins.input', side_effect=['1'])
    def test_handle_mark_complete(self, mock_input):
        """Test marking a task as complete through the CLI."""
        # Add a task first
        task = self.app.task_manager.add_task("Task to complete")

        # Verify it starts as incomplete
        initial_task = self.app.task_manager.get_task_by_id(task.id)
        assert initial_task.status == False

        self.app.handle_mark_complete()

        # Verify it's now complete
        completed_task = self.app.task_manager.get_task_by_id(task.id)
        assert completed_task.status == True

    @patch('builtins.input', side_effect=['1'])
    def test_handle_mark_incomplete(self, mock_input):
        """Test marking a task as incomplete through the CLI."""
        # Add a task first and mark it complete
        task = self.app.task_manager.add_task("Task to incomplete")
        self.app.task_manager.mark_complete(task.id)

        # Verify it starts as complete
        initial_task = self.app.task_manager.get_task_by_id(task.id)
        assert initial_task.status == True

        self.app.handle_mark_incomplete()

        # Verify it's now incomplete
        incomplete_task = self.app.task_manager.get_task_by_id(task.id)
        assert incomplete_task.status == False

    def test_get_user_input_valid(self):
        """Test getting valid user input."""
        with patch('builtins.input', return_value='5'):
            result = self.app.get_user_input()
            assert result == 5

    def test_get_user_input_invalid(self):
        """Test getting invalid user input."""
        with patch('builtins.input', return_value='invalid'):
            result = self.app.get_user_input()
            assert result is None

    def test_get_user_input_empty(self):
        """Test getting empty user input."""
        with patch('builtins.input', return_value=''):
            result = self.app.get_user_input()
            assert result is None


if __name__ == "__main__":
    pytest.main()