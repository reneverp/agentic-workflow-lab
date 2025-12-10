"""Unit tests for Task model."""
import pytest
from datetime import datetime
from task_manager.models import Task


class TestTask:
    """Test cases for Task model."""

    def test_task_creation(self):
        """Test creating a task with all fields."""
        # Arrange
        task_id = 1
        description = "Buy groceries"
        completed = False
        created_at = datetime(2025, 12, 10, 10, 30, 0)

        # Act
        task = Task(
            id=task_id,
            description=description,
            completed=completed,
            created_at=created_at
        )

        # Assert
        assert task.id == task_id
        assert task.description == description
        assert task.completed == completed
        assert task.created_at == created_at

    def test_task_to_dict(self):
        """Test converting task to dictionary."""
        # Arrange
        task = Task(
            id=1,
            description="Buy groceries",
            completed=False,
            created_at=datetime(2025, 12, 10, 10, 30, 0)
        )

        # Act
        task_dict = task.to_dict()

        # Assert
        assert task_dict["id"] == 1
        assert task_dict["description"] == "Buy groceries"
        assert task_dict["completed"] is False
        assert task_dict["created_at"] == "2025-12-10T10:30:00"

    def test_task_from_dict(self):
        """Test creating task from dictionary."""
        # Arrange
        task_dict = {
            "id": 1,
            "description": "Buy groceries",
            "completed": False,
            "created_at": "2025-12-10T10:30:00"
        }

        # Act
        task = Task.from_dict(task_dict)

        # Assert
        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.completed is False
        assert task.created_at == datetime(2025, 12, 10, 10, 30, 0)

    def test_task_roundtrip_serialization(self):
        """Test that task can be serialized and deserialized without data loss."""
        # Arrange
        original_task = Task(
            id=42,
            description="Write tests",
            completed=True,
            created_at=datetime(2025, 12, 10, 15, 45, 30)
        )

        # Act
        task_dict = original_task.to_dict()
        restored_task = Task.from_dict(task_dict)

        # Assert
        assert restored_task.id == original_task.id
        assert restored_task.description == original_task.description
        assert restored_task.completed == original_task.completed
        assert restored_task.created_at == original_task.created_at

    def test_task_with_special_characters_in_description(self):
        """Test task with special characters in description."""
        # Arrange
        description = 'Buy "special" items & prepare for <event>'

        # Act
        task = Task(
            id=1,
            description=description,
            completed=False,
            created_at=datetime.now()
        )

        # Assert
        assert task.description == description
        task_dict = task.to_dict()
        restored = Task.from_dict(task_dict)
        assert restored.description == description
