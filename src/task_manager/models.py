"""Domain models for Task Manager CLI."""
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Any


@dataclass
class Task:
    """Represents a task in the task manager.
    
    Attributes:
        id: Unique identifier for the task
        description: Text description of the task
        completed: Whether the task has been completed
        created_at: Timestamp when the task was created
    """
    id: int
    description: str
    completed: bool
    created_at: datetime

    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary for JSON serialization.
        
        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """Create task from dictionary.
        
        Args:
            data: Dictionary containing task data
            
        Returns:
            Task instance created from the dictionary
        """
        return cls(
            id=data["id"],
            description=data["description"],
            completed=data["completed"],
            created_at=datetime.fromisoformat(data["created_at"])
        )
