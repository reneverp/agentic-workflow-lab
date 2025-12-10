"""Data persistence layer for tasks using JSON file storage."""
import json
import os
from pathlib import Path
from typing import List
from task_manager.models import Task


class TaskRepository:
    """Repository for managing task persistence to JSON file.
    
    Attributes:
        file_path: Path to the JSON file for storing tasks
    """

    def __init__(self, file_path: str):
        """Initialize repository with file path.
        
        Args:
            file_path: Path to the JSON file for storing tasks
        """
        self.file_path = file_path
        self._tasks: List[Task] = []
        self._next_id: int = 1
        
        # Create parent directory if it doesn't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize or load existing data
        if os.path.exists(file_path):
            self._load()
        else:
            self._save()

    def _load(self) -> None:
        """Load tasks from JSON file."""
        with open(self.file_path, 'r') as f:
            data = json.load(f)
        
        self._tasks = [Task.from_dict(task_dict) for task_dict in data["tasks"]]
        self._next_id = data["next_id"]

    def _save(self) -> None:
        """Save tasks to JSON file."""
        data = {
            "tasks": [task.to_dict() for task in self._tasks],
            "next_id": self._next_id
        }
        
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=2)

    def get_all(self) -> List[Task]:
        """Get all tasks.
        
        Returns:
            List of all tasks
        """
        return self._tasks.copy()

    def add(self, task: Task) -> Task:
        """Add a new task with auto-assigned ID.
        
        Args:
            task: Task to add (id will be overwritten)
            
        Returns:
            The added task with assigned ID
        """
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        self._save()
        return task

    def update(self, task: Task) -> None:
        """Update an existing task.
        
        Args:
            task: Task with updated data
            
        Raises:
            ValueError: If task with given ID is not found
        """
        for i, existing_task in enumerate(self._tasks):
            if existing_task.id == task.id:
                self._tasks[i] = task
                self._save()
                return
        
        raise ValueError(f"Task with id {task.id} not found")

    def get_next_id(self) -> int:
        """Get the next available task ID.
        
        Returns:
            Next task ID that will be assigned
        """
        return self._next_id
