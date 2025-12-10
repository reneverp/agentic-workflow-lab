"""Command-line interface for Task Manager."""
import argparse
import sys
from pathlib import Path
from task_manager.task_repository import TaskRepository
from task_manager.task_service import TaskService


def get_data_file_path() -> str:
    """Get the path to the tasks data file.
    
    Returns:
        Path to tasks.json file in user's home directory
    """
    data_dir = Path.home() / ".task-manager"
    data_dir.mkdir(exist_ok=True)
    return str(data_dir / "tasks.json")


def create_service() -> TaskService:
    """Create and return a TaskService instance.
    
    Returns:
        Configured TaskService instance
    """
    file_path = get_data_file_path()
    repository = TaskRepository(file_path)
    return TaskService(repository)


def cmd_add(args, service: TaskService) -> int:
    """Handle the 'add' command.
    
    Args:
        args: Parsed command-line arguments
        service: TaskService instance
        
    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        task = service.add_task(args.description)
        print(f"Task added: [{task.id}] {task.description}")
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def cmd_list(args, service: TaskService) -> int:
    """Handle the 'list' command.
    
    Args:
        args: Parsed command-line arguments
        service: TaskService instance
        
    Returns:
        Exit code (0 for success)
    """
    tasks = service.list_tasks()
    
    if not tasks:
        print("No tasks found.")
        return 0
    
    print("Tasks:")
    for task in tasks:
        status = "[✓]" if task.completed else "[ ]"
        print(f"  {status} [{task.id}] {task.description}")
    
    return 0


def cmd_complete(args, service: TaskService) -> int:
    """Handle the 'complete' command.
    
    Args:
        args: Parsed command-line arguments
        service: TaskService instance
        
    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        task = service.complete_task(args.task_id)
        print(f"Task completed: [{task.id}] {task.description}")
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser.
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        prog='task-manager',
        description='Simple task management CLI'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add command
    parser_add = subparsers.add_parser('add', help='Add a new task')
    parser_add.add_argument('description', help='Task description')
    
    # List command
    parser_list = subparsers.add_parser('list', help='List all tasks')
    
    # Complete command
    parser_complete = subparsers.add_parser('complete', help='Mark a task as completed')
    parser_complete.add_argument('task_id', type=int, help='ID of the task to complete')
    
    return parser


def main() -> int:
    """Main entry point for the CLI.
    
    Returns:
        Exit code (0 for success, non-zero for error)
    """
    parser = create_parser()
    
    try:
        args = parser.parse_args()
    except SystemExit as e:
        return e.code if e.code is not None else 0
    
    if not args.command:
        parser.print_help()
        return 0
    
    service = create_service()
    
    # Route to appropriate command handler
    if args.command == 'add':
        return cmd_add(args, service)
    elif args.command == 'list':
        return cmd_list(args, service)
    elif args.command == 'complete':
        return cmd_complete(args, service)
    else:
        parser.print_help()
        return 2


if __name__ == '__main__':
    sys.exit(main())
