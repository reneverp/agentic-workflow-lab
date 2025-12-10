"""Unit tests for TaskService."""
import pytest
from datetime import datetime
from unittest.mock import Mock, MagicMock
from task_manager.task_service import TaskService
from task_manager.models import Task


class TestTaskService:
    """Test cases for TaskService."""

    @pytest.fixture
    def mock_repository(self):
        """Create a mock repository for testing."""
        return Mock()

    @pytest.fixture
    def service(self, mock_repository):
        """Create a TaskService instance with mock repository."""
        return TaskService(mock_repository)

    def test_service_initialization(self, mock_repository):
        """Test service initialization with repository."""
        # Act
        service = TaskService(mock_repository)

        # Assert
        assert service.repository == mock_repository

    def test_add_task(self, service, mock_repository):
        """Test adding a task through service."""
        # Arrange
        description = "Buy groceries"
        mock_task = Task(
            id=1,
            description=description,
            completed=False,
            created_at=datetime.now()
        )
        mock_repository.add.return_value = mock_task

        # Act
        result = service.add_task(description)

        # Assert
        assert result.id == 1
        assert result.description == description
        assert result.completed is False
        mock_repository.add.assert_called_once()
        
        # Verify the task passed to repository
        call_args = mock_repository.add.call_args[0][0]
        assert call_args.description == description
        assert call_args.completed is False

    def test_add_task_with_empty_description_raises_error(self, service):
        """Test that adding a task with empty description raises ValueError."""
        # Act & Assert
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            service.add_task("")

    def test_add_task_with_whitespace_only_raises_error(self, service):
        """Test that adding a task with only whitespace raises ValueError."""
        # Act & Assert
        with pytest.raises(ValueError, match="Task description cannot be empty"):
            service.add_task("   ")

    def test_list_tasks(self, service, mock_repository):
        """Test listing all tasks."""
        # Arrange
        tasks = [
            Task(id=1, description="Task 1", completed=False, created_at=datetime.now()),
            Task(id=2, description="Task 2", completed=True, created_at=datetime.now()),
        ]
        mock_repository.get_all.return_value = tasks

        # Act
        result = service.list_tasks()

        # Assert
        assert len(result) == 2
        assert result[0].id == 1
        assert result[1].id == 2
        mock_repository.get_all.assert_called_once()

    def test_list_tasks_empty(self, service, mock_repository):
        """Test listing tasks when repository is empty."""
        # Arrange
        mock_repository.get_all.return_value = []

        # Act
        result = service.list_tasks()

        # Assert
        assert result == []
        mock_repository.get_all.assert_called_once()

    def test_complete_task(self, service, mock_repository):
        """Test completing a task by ID."""
        # Arrange
        task_id = 1
        existing_task = Task(
            id=task_id,
            description="Task to complete",
            completed=False,
            created_at=datetime.now()
        )
        mock_repository.get_all.return_value = [existing_task]

        # Act
        result = service.complete_task(task_id)

        # Assert
        assert result.completed is True
        mock_repository.update.assert_called_once()
        
        # Verify the updated task
        updated_task = mock_repository.update.call_args[0][0]
        assert updated_task.id == task_id
        assert updated_task.completed is True

    def test_complete_task_that_is_already_completed(self, service, mock_repository):
        """Test completing a task that is already completed."""
        # Arrange
        task_id = 1
        existing_task = Task(
            id=task_id,
            description="Already completed",
            completed=True,
            created_at=datetime.now()
        )
        mock_repository.get_all.return_value = [existing_task]

        # Act
        result = service.complete_task(task_id)

        # Assert
        assert result.completed is True
        mock_repository.update.assert_called_once()

    def test_complete_nonexistent_task_raises_error(self, service, mock_repository):
        """Test completing a task that doesn't exist raises ValueError."""
        # Arrange
        mock_repository.get_all.return_value = []

        # Act & Assert
        with pytest.raises(ValueError, match="Task with id 999 not found"):
            service.complete_task(999)

    def test_complete_task_with_multiple_tasks(self, service, mock_repository):
        """Test completing a specific task when multiple tasks exist."""
        # Arrange
        tasks = [
            Task(id=1, description="Task 1", completed=False, created_at=datetime.now()),
            Task(id=2, description="Task 2", completed=False, created_at=datetime.now()),
            Task(id=3, description="Task 3", completed=False, created_at=datetime.now()),
        ]
        mock_repository.get_all.return_value = tasks

        # Act
        result = service.complete_task(2)

        # Assert
        assert result.id == 2
        assert result.completed is True
        mock_repository.update.assert_called_once()
        
        # Verify only the correct task was updated
        updated_task = mock_repository.update.call_args[0][0]
        assert updated_task.id == 2

    def test_add_task_strips_whitespace(self, service, mock_repository):
        """Test that add_task strips leading and trailing whitespace."""
        # Arrange
        description = "  Task with spaces  "
        mock_task = Task(
            id=1,
            description="Task with spaces",
            completed=False,
            created_at=datetime.now()
        )
        mock_repository.add.return_value = mock_task

        # Act
        result = service.add_task(description)

        # Assert
        call_args = mock_repository.add.call_args[0][0]
        assert call_args.description == "Task with spaces"
