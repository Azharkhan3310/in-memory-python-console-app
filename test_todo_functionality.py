#!/usr/bin/env python3
"""
Test script to validate the core functionality of the todo application
without requiring user input.
"""

from todo_app import Task, TaskManager

def test_task_creation():
    """Test Task class functionality."""
    print("Testing Task creation...")

    # Test valid task creation
    task = Task(1, "Test task description")
    assert task.id == 1
    assert task.description == "Test task description"
    assert task.status == False  # Default status is incomplete
    print("PASS: Valid task creation works")

    # Test task with initial complete status
    task_complete = Task(2, "Completed task", True)
    assert task_complete.status == True
    print("PASS: Task with initial complete status works")

    # Test validation - invalid ID
    try:
        Task(-1, "Invalid ID task")
        assert False, "Should raise ValueError for negative ID"
    except ValueError:
        print("PASS: Task validation for negative ID works")

    # Test validation - empty description
    try:
        Task(3, "")
        assert False, "Should raise ValueError for empty description"
    except ValueError:
        print("PASS: Task validation for empty description works")

    # Test validation - whitespace-only description
    try:
        Task(4, "   ")
        assert False, "Should raise ValueError for whitespace-only description"
    except ValueError:
        print("PASS: Task validation for whitespace-only description works")

def test_task_manager():
    """Test TaskManager functionality."""
    print("\nTesting TaskManager...")

    tm = TaskManager()

    # Test adding tasks
    task1 = tm.add_task("First task")
    assert task1.id == 1
    assert task1.description == "First task"
    assert task1.status == False
    print("PASS: Task addition works")

    task2 = tm.add_task("Second task")
    assert task2.id == 2
    assert task2.description == "Second task"
    print("PASS: Sequential ID assignment works")

    # Test getting all tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    print("PASS: Getting all tasks works")

    # Test getting task by ID
    found_task = tm.get_task_by_id(1)
    assert found_task is not None
    assert found_task.id == 1
    assert found_task.description == "First task"
    print("PASS: Getting task by ID works")

    # Test getting non-existent task
    not_found_task = tm.get_task_by_id(999)
    assert not_found_task is None
    print("PASS: Getting non-existent task returns None")

    # Test updating task description
    result = tm.update_task(1, "Updated first task")
    assert result == True
    updated_task = tm.get_task_by_id(1)
    assert updated_task.description == "Updated first task"
    print("PASS: Task update works")

    # Test marking complete/incomplete
    result = tm.mark_complete(1)
    assert result == True
    completed_task = tm.get_task_by_id(1)
    assert completed_task.status == True
    print("PASS: Mark complete works")

    result = tm.mark_incomplete(1)
    assert result == True
    incomplete_task = tm.get_task_by_id(1)
    assert incomplete_task.status == False
    print("PASS: Mark incomplete works")

    # Test deleting task
    result = tm.delete_task(1)
    assert result == True
    remaining_tasks = tm.get_all_tasks()
    assert len(remaining_tasks) == 1
    assert remaining_tasks[0].id == 2
    print("PASS: Task deletion works")

    # Test operations on non-existent tasks
    result = tm.update_task(999, "Non-existent task")
    assert result == False
    print("PASS: Update non-existent task returns False")

    result = tm.delete_task(999)
    assert result == False
    print("PASS: Delete non-existent task returns False")

    result = tm.mark_complete(999)
    assert result == False
    print("PASS: Mark complete non-existent task returns False")

def test_task_storage():
    """Test TaskStorage functionality."""
    print("\nTesting TaskStorage...")

    from todo_app import TaskStorage

    storage = TaskStorage()
    assert storage.is_empty() == True
    print("PASS: Empty storage check works")

    task = Task(1, "Storage test task")
    storage.add_task(task)
    assert storage.is_empty() == False
    print("PASS: Add task and non-empty check works")

    retrieved_task = storage.get_task_by_id(1)
    assert retrieved_task is not None
    assert retrieved_task.id == 1
    print("PASS: Storage get task by ID works")

    next_id = storage.get_next_id()
    assert next_id == 1  # First ID should be 1
    next_id2 = storage.get_next_id()
    assert next_id2 == 2  # Next ID should be 2
    print("PASS: Sequential ID generation works")

def run_all_tests():
    """Run all tests."""
    print("Starting Todo Application Functionality Tests...\n")

    test_task_creation()
    test_task_storage()
    test_task_manager()

    print("\nPASS: All tests passed! The todo application core functionality is working correctly.")

if __name__ == "__main__":
    run_all_tests()