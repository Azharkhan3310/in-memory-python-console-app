import pytest
from todo_app import Task, TaskManager


class TestTaskModel:
    """Unit tests for the Task class and its validation methods."""

    def test_task_creation_valid(self):
        """Test creating a valid task."""
        task = Task(1, "Test description")
        assert task.id == 1
        assert task.description == "Test description"
        assert task.status == False  # Default status is incomplete

    def test_task_creation_with_status(self):
        """Test creating a task with initial complete status."""
        task = Task(1, "Test description", True)
        assert task.id == 1
        assert task.description == "Test description"
        assert task.status == True

    def test_task_creation_invalid_id(self):
        """Test creating a task with invalid ID raises ValueError."""
        with pytest.raises(ValueError):
            Task(-1, "Test description")

        with pytest.raises(ValueError):
            Task(0, "Test description")

    def test_task_creation_invalid_description(self):
        """Test creating a task with invalid description raises ValueError."""
        with pytest.raises(ValueError):
            Task(1, "")

        with pytest.raises(ValueError):
            Task(1, "   ")

        with pytest.raises(ValueError):
            Task(1, None)

    def test_task_string_representation(self):
        """Test the string representation of a task."""
        task = Task(1, "Test description")
        expected = "1 | Incomplete | Test description"
        assert str(task) == expected

        task.status = True
        expected = "1 | Complete | Test description"
        assert str(task) == expected

    def test_task_to_dict(self):
        """Test converting a task to dictionary format."""
        task = Task(1, "Test description", True)
        expected_dict = {
            'id': 1,
            'description': 'Test description',
            'status': True
        }
        assert task.to_dict() == expected_dict

    def test_validate_description_valid(self):
        """Test validating a valid description."""
        assert Task.validate_description("Valid description") == True

    def test_validate_description_invalid(self):
        """Test validating an invalid description raises ValueError."""
        with pytest.raises(ValueError):
            Task.validate_description("")

        with pytest.raises(ValueError):
            Task.validate_description("   ")

        with pytest.raises(ValueError):
            Task.validate_description(None)

    def test_validate_task_id_valid(self):
        """Test validating a valid task ID."""
        assert Task.validate_task_id(1) == True

    def test_validate_task_id_invalid(self):
        """Test validating an invalid task ID raises ValueError."""
        with pytest.raises(ValueError):
            Task.validate_task_id(-1)

        with pytest.raises(ValueError):
            Task.validate_task_id(0)

        with pytest.raises(ValueError):
            Task.validate_task_id("not a number")


class TestTaskManager:
    """Unit tests for all TaskManager methods."""

    def setup_method(self):
        """Set up a fresh TaskManager for each test."""
        self.task_manager = TaskManager()

    def test_add_task(self):
        """Test adding a task."""
        task = self.task_manager.add_task("New task")
        assert task.id == 1
        assert task.description == "New task"
        assert task.status == False

    def test_add_task_invalid_description(self):
        """Test adding a task with invalid description raises error."""
        with pytest.raises(ValueError):
            self.task_manager.add_task("")

        with pytest.raises(ValueError):
            self.task_manager.add_task("   ")

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        # Initially empty
        assert len(self.task_manager.get_all_tasks()) == 0

        # Add tasks and verify
        task1 = self.task_manager.add_task("Task 1")
        task2 = self.task_manager.add_task("Task 2")

        tasks = self.task_manager.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 2

    def test_update_task(self):
        """Test updating a task."""
        task = self.task_manager.add_task("Original task")
        result = self.task_manager.update_task(task.id, "Updated task")

        assert result == True
        updated_task = self.task_manager.get_task_by_id(task.id)
        assert updated_task.description == "Updated task"

    def test_update_nonexistent_task(self):
        """Test updating a non-existent task returns False."""
        result = self.task_manager.update_task(999, "Updated task")
        assert result == False

    def test_delete_task(self):
        """Test deleting a task."""
        task = self.task_manager.add_task("Task to delete")
        result = self.task_manager.delete_task(task.id)

        assert result == True
        assert self.task_manager.get_task_by_id(task.id) is None
        assert len(self.task_manager.get_all_tasks()) == 0

    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task returns False."""
        result = self.task_manager.delete_task(999)
        assert result == False

    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = self.task_manager.add_task("Incomplete task")
        result = self.task_manager.mark_complete(task.id)

        assert result == True
        completed_task = self.task_manager.get_task_by_id(task.id)
        assert completed_task.status == True

    def test_mark_complete_nonexistent(self):
        """Test marking a non-existent task as complete returns False."""
        result = self.task_manager.mark_complete(999)
        assert result == False

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.task_manager.add_task("Complete task")
        # First mark it complete
        self.task_manager.mark_complete(task.id)
        # Then mark it incomplete
        result = self.task_manager.mark_incomplete(task.id)

        assert result == True
        incomplete_task = self.task_manager.get_task_by_id(task.id)
        assert incomplete_task.status == False

    def test_mark_incomplete_nonexistent(self):
        """Test marking a non-existent task as incomplete returns False."""
        result = self.task_manager.mark_incomplete(999)
        assert result == False

    def test_get_task_by_id(self):
        """Test getting a task by ID."""
        task = self.task_manager.add_task("Test task")
        retrieved = self.task_manager.get_task_by_id(task.id)

        assert retrieved is not None
        assert retrieved.id == task.id
        assert retrieved.description == task.description
        assert retrieved.status == task.status

    def test_get_nonexistent_task_by_id(self):
        """Test getting a non-existent task by ID returns None."""
        retrieved = self.task_manager.get_task_by_id(999)
        assert retrieved is None

    def test_is_empty(self):
        """Test checking if task manager is empty."""
        assert self.task_manager.is_empty() == True

        self.task_manager.add_task("New task")
        assert self.task_manager.is_empty() == False


if __name__ == "__main__":
    pytest.main()