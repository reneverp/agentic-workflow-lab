"""Unit tests for TaskRepository."""
import pytest
import json
import os
from pathlib import Path
from datetime import datetime
from task_manager.task_repository import TaskRepository
from task_manager.models import Task


class TestTaskRepository:
    """Test cases for TaskRepository."""

    @pytest.fixture
    def temp_file(self, tmp_path):
        """Create a temporary file path for testing."""
        return tmp_path / "test_tasks.json"

    @pytest.fixture
    def repository(self, temp_file):
        """Create a TaskRepository instance with temporary file."""
        return TaskRepository(str(temp_file))

    def test_repository_initialization(self, temp_file):
        """Test repository initialization creates file if it doesn't exist."""
        # Arrange & Act
        repo = TaskRepository(str(temp_file))

        # Assert
        assert temp_file.exists()
        with open(temp_file, 'r') as f:
            data = json.load(f)
        assert data == {"tasks": [], "next_id": 1}

    def test_repository_loads_existing_file(self, temp_file):
        """Test repository loads existing data from file."""
        # Arrange
        existing_data = {
            "tasks": [
                {
                    "id": 1,
                    "description": "Existing task",
                    "completed": False,
                    "created_at": "2025-12-10T10:00:00"
                }
            ],
            "next_id": 2
        }
        with open(temp_file, 'w') as f:
            json.dump(existing_data, f)

        # Act
        repo = TaskRepository(str(temp_file))
        tasks = repo.get_all()

        # Assert
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].description == "Existing task"

    def test_get_all_empty(self, repository):
        """Test get_all returns empty list for new repository."""
        # Act
        tasks = repository.get_all()

        # Assert
        assert tasks == []

    def test_add_task(self, repository):
        """Test adding a task to repository."""
        # Arrange
        task = Task(
            id=0,  # ID will be assigned by repository
            description="New task",
            completed=False,
            created_at=datetime(2025, 12, 10, 10, 30, 0)
        )

        # Act
        added_task = repository.add(task)

        # Assert
        assert added_task.id == 1
        assert added_task.description == "New task"
        assert len(repository.get_all()) == 1

    def test_add_multiple_tasks(self, repository):
        """Test adding multiple tasks assigns sequential IDs."""
        # Arrange
        task1 = Task(id=0, description="Task 1", completed=False, created_at=datetime.now())
        task2 = Task(id=0, description="Task 2", completed=False, created_at=datetime.now())

        # Act
        added1 = repository.add(task1)
        added2 = repository.add(task2)

        # Assert
        assert added1.id == 1
        assert added2.id == 2
        assert len(repository.get_all()) == 2

    def test_update_task(self, repository):
        """Test updating an existing task."""
        # Arrange
        task = Task(id=0, description="Original", completed=False, created_at=datetime.now())
        added_task = repository.add(task)
        
        # Act
        added_task.completed = True
        added_task.description = "Updated"
        repository.update(added_task)
        
        # Assert
        all_tasks = repository.get_all()
        assert len(all_tasks) == 1
        assert all_tasks[0].completed is True
        assert all_tasks[0].description == "Updated"

    def test_update_nonexistent_task_raises_error(self, repository):
        """Test updating a task that doesn't exist raises ValueError."""
        # Arrange
        task = Task(id=999, description="Nonexistent", completed=False, created_at=datetime.now())

        # Act & Assert
        with pytest.raises(ValueError, match="Task with id 999 not found"):
            repository.update(task)

    def test_get_next_id(self, repository):
        """Test get_next_id returns correct next ID."""
        # Act & Assert
        assert repository.get_next_id() == 1
        
        task1 = Task(id=0, description="Task 1", completed=False, created_at=datetime.now())
        repository.add(task1)
        assert repository.get_next_id() == 2
        
        task2 = Task(id=0, description="Task 2", completed=False, created_at=datetime.now())
        repository.add(task2)
        assert repository.get_next_id() == 3

    def test_persistence_across_instances(self, temp_file):
        """Test that tasks persist across repository instances."""
        # Arrange
        repo1 = TaskRepository(str(temp_file))
        task = Task(id=0, description="Persistent task", completed=False, created_at=datetime.now())
        repo1.add(task)

        # Act
        repo2 = TaskRepository(str(temp_file))
        tasks = repo2.get_all()

        # Assert
        assert len(tasks) == 1
        assert tasks[0].description == "Persistent task"

    def test_file_corruption_handling(self, temp_file):
        """Test repository handles corrupted JSON file."""
        # Arrange - create corrupted file
        with open(temp_file, 'w') as f:
            f.write("{ invalid json ]")

        # Act & Assert - should raise an exception or handle gracefully
        with pytest.raises(json.JSONDecodeError):
            TaskRepository(str(temp_file))

    def test_add_task_saves_to_file(self, repository, temp_file):
        """Test that adding a task immediately saves to file."""
        # Arrange
        task = Task(id=0, description="Test task", completed=False, created_at=datetime.now())

        # Act
        repository.add(task)

        # Assert - read file directly
        with open(temp_file, 'r') as f:
            data = json.load(f)
        assert len(data["tasks"]) == 1
        assert data["tasks"][0]["description"] == "Test task"
        assert data["next_id"] == 2

    def test_update_task_saves_to_file(self, repository, temp_file):
        """Test that updating a task immediately saves to file."""
        # Arrange
        task = Task(id=0, description="Original", completed=False, created_at=datetime.now())
        added_task = repository.add(task)

        # Act
        added_task.completed = True
        repository.update(added_task)

        # Assert - read file directly
        with open(temp_file, 'r') as f:
            data = json.load(f)
        assert data["tasks"][0]["completed"] is True
