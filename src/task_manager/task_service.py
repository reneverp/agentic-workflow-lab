"""Business logic layer for task management."""
from datetime import datetime
from typing import List
from task_manager.models import Task
from task_manager.task_repository import TaskRepository


class TaskService:
    """Service for managing task business logic.
    
    Attributes:
        repository: Repository for task persistence
    """

    def __init__(self, repository: TaskRepository):
        """Initialize service with repository.
        
        Args:
            repository: TaskRepository instance for data persistence
        """
        self.repository = repository

    def add_task(self, description: str) -> Task:
        """Create and add a new task.
        
        Args:
            description: Description of the task
            
        Returns:
            The newly created task with assigned ID
            
        Raises:
            ValueError: If description is empty or whitespace only
        """
        # Validate and clean description
        description = description.strip()
        if not description:
            raise ValueError("Task description cannot be empty")
        
        # Create new task
        task = Task(
            id=0,  # Will be assigned by repository
            description=description,
            completed=False,
            created_at=datetime.now()
        )
        
        # Add to repository
        return self.repository.add(task)

    def list_tasks(self) -> List[Task]:
        """Get all tasks.
        
        Returns:
            List of all tasks
        """
        return self.repository.get_all()

    def complete_task(self, task_id: int) -> Task:
        """Mark a task as completed.
        
        Args:
            task_id: ID of the task to complete
            
        Returns:
            The updated task
            
        Raises:
            ValueError: If task with given ID is not found
        """
        # Find the task
        tasks = self.repository.get_all()
        task = None
        for t in tasks:
            if t.id == task_id:
                task = t
                break
        
        if task is None:
            raise ValueError(f"Task with id {task_id} not found")
        
        # Update task status
        task.completed = True
        self.repository.update(task)
        
        return task
