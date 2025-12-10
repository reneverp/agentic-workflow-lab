# Contributing Guidelines

## Code Style and Standards

### Naming Conventions

Follow [PEP 8](https://pep8.org/) naming conventions:

- **Variables and functions**: `snake_case`
  ```python
  def calculate_total_amount():
      task_count = 0
  ```

- **Classes**: `PascalCase`
  ```python
  class TaskRepository:
      pass
  ```

- **Constants**: `UPPER_SNAKE_CASE`
  ```python
  DEFAULT_DATA_PATH = "~/.task-manager/tasks.json"
  ```

- **Private methods/attributes**: prefix with single underscore `_`
  ```python
  def _save_to_file(self):
      pass
  ```

### Code Formatting

- **Line length**: Maximum 100 characters (prefer 88 for consistency with Black formatter)
- **Indentation**: 4 spaces (no tabs)
- **Imports**: Group and order as follows:
  1. Standard library imports
  2. Third-party library imports
  3. Local application imports
  
  ```python
  import json
  from datetime import datetime
  from typing import List
  
  import pytest
  
  from task_manager.models import Task
  ```

- **String quotes**: Use double quotes `"` for strings, single quotes `'` for string literals in code
- **Docstrings**: Use triple double-quotes `"""` for all docstrings

### File Organization

- One class per file (unless closely related helper classes)
- Keep files focused and under 300 lines when possible
- Group related functionality together

## Architecture and Design Principles

### Design Patterns

- **Layered Architecture**: Separate presentation, business logic, and data persistence
- **Repository Pattern**: Abstract data access behind repository interfaces
- **Dependency Injection**: Pass dependencies through constructors
- **Dataclasses**: Use `@dataclass` for simple data containers

### Error Handling

- Raise `ValueError` for invalid input or business logic violations
- Use descriptive error messages
- Catch specific exceptions, not bare `except:`
- Let unexpected errors propagate (fail fast)

```python
def add_task(self, description: str) -> Task:
    if not description.strip():
        raise ValueError("Task description cannot be empty")
    # ... rest of implementation
```

### Performance Considerations

- This is a simple CLI application - prioritize clarity over optimization
- Avoid premature optimization
- Use appropriate data structures (lists for ordered collections, dicts for lookups)

## Language-Specific Best Practices

### Python-Specific Guidelines

1. **Type Hints**: Use type hints for function signatures
   ```python
   def add_task(self, description: str) -> Task:
       pass
   ```

2. **Context Managers**: Use `with` statements for file operations
   ```python
   with open(self.file_path, 'r') as f:
       data = json.load(f)
   ```

3. **List Comprehensions**: Use when they improve readability
   ```python
   task_dicts = [task.to_dict() for task in self._tasks]
   ```

4. **String Formatting**: Use f-strings for string interpolation
   ```python
   print(f"Task added: [{task.id}] {task.description}")
   ```

5. **Docstrings**: Required for all public classes and methods
   ```python
   def add_task(self, description: str) -> Task:
       """Create and add a new task.
       
       Args:
           description: Description of the task
           
       Returns:
           The newly created task with assigned ID
           
       Raises:
           ValueError: If description is empty
       """
   ```

### Testing Guidelines

See [Testing Guidelines](.github/instructions/testing-guidelines.instructions.md) for detailed testing practices.

Key points:
- Use pytest as the testing framework
- Follow AAA pattern (Arrange, Act, Assert)
- Mock external dependencies
- Write descriptive test names
- Test edge cases and error conditions


