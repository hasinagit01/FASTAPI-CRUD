from .connection import get_connection, setup_database
from .exceptions import DuplicateError
from .repositories.task_repository import TaskRepository

# Instance partagée du repository
task_repository = TaskRepository()

__all__ = [
    'get_connection',
    'setup_database',
    'task_repository',
    'TaskRepository',
    'DuplicateError',
]