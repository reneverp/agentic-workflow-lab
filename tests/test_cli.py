"""Integration tests for CLI interface."""
import pytest
import sys
from io import StringIO
from pathlib import Path
from unittest.mock import patch
from task_manager.cli import main, create_service


class TestCLI:
    """Test cases for CLI interface."""

    @pytest.fixture
    def temp_data_file(self, tmp_path):
        """Create a temporary data file path."""
        return str(tmp_path / "tasks.json")

    def test_add_command(self, temp_data_file, capsys):
        """Test adding a task via CLI."""
        # Arrange
        test_args = ['task-manager', 'add', 'Buy groceries']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Task added:" in captured.out
        assert "Buy groceries" in captured.out

    def test_list_command_empty(self, temp_data_file, capsys):
        """Test listing tasks when no tasks exist."""
        # Arrange
        test_args = ['task-manager', 'list']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "No tasks found" in captured.out

    def test_list_command_with_tasks(self, temp_data_file, capsys):
        """Test listing tasks when tasks exist."""
        # Arrange - add a task first
        add_args = ['task-manager', 'add', 'Task 1']
        with patch('sys.argv', add_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                main()

        # Act - list tasks
        list_args = ['task-manager', 'list']
        with patch('sys.argv', list_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Task 1" in captured.out
        assert "[ ]" in captured.out  # Incomplete task indicator

    def test_complete_command(self, temp_data_file, capsys):
        """Test completing a task via CLI."""
        # Arrange - add a task first
        add_args = ['task-manager', 'add', 'Task to complete']
        with patch('sys.argv', add_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                main()

        # Act - complete the task
        complete_args = ['task-manager', 'complete', '1']
        with patch('sys.argv', complete_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "Task completed:" in captured.out

    def test_list_shows_completed_tasks(self, temp_data_file, capsys):
        """Test that list shows completed tasks with checkmark."""
        # Arrange - add and complete a task
        add_args = ['task-manager', 'add', 'Completed task']
        with patch('sys.argv', add_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                main()

        complete_args = ['task-manager', 'complete', '1']
        with patch('sys.argv', complete_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                main()

        # Act - list tasks
        list_args = ['task-manager', 'list']
        with patch('sys.argv', list_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 0
        assert "[✓]" in captured.out  # Completed task indicator

    def test_add_command_with_empty_description(self, temp_data_file, capsys):
        """Test adding a task with empty description shows error."""
        # Arrange
        test_args = ['task-manager', 'add', '']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 1
        assert "Error:" in captured.err

    def test_complete_nonexistent_task(self, temp_data_file, capsys):
        """Test completing a nonexistent task shows error."""
        # Arrange
        test_args = ['task-manager', 'complete', '999']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 1
        assert "Error:" in captured.err

    def test_complete_command_requires_task_id(self, temp_data_file, capsys):
        """Test that complete command requires task ID argument."""
        # Arrange
        test_args = ['task-manager', 'complete']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        assert exit_code == 2  # argparse error code

    def test_invalid_command(self, temp_data_file, capsys):
        """Test that invalid command shows error."""
        # Arrange
        test_args = ['task-manager', 'invalid']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        assert exit_code == 2  # argparse error code

    def test_add_task_with_quotes(self, temp_data_file, capsys):
        """Test adding a task with quotes in description."""
        # Arrange
        test_args = ['task-manager', 'add', 'Buy "special" items']

        # Act
        with patch('sys.argv', test_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert exit_code == 0
        assert 'Buy "special" items' in captured.out

    def test_multiple_tasks_workflow(self, temp_data_file, capsys):
        """Test adding multiple tasks and completing one."""
        # Add multiple tasks
        for i in range(1, 4):
            add_args = ['task-manager', 'add', f'Task {i}']
            with patch('sys.argv', add_args):
                with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                    main()

        # Complete task 2
        complete_args = ['task-manager', 'complete', '2']
        with patch('sys.argv', complete_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                main()
        
        # Clear captured output from previous commands
        capsys.readouterr()

        # List all tasks
        list_args = ['task-manager', 'list']
        with patch('sys.argv', list_args):
            with patch('task_manager.cli.get_data_file_path', return_value=temp_data_file):
                exit_code = main()

        # Assert
        captured = capsys.readouterr()
        assert "Task 1" in captured.out
        assert "Task 2" in captured.out
        assert "Task 3" in captured.out
        # Check that task 2 is completed
        output_lines = captured.out.split('\n')
        for line in output_lines:
            if "Task 2" in line:
                assert "[✓]" in line
