from .base import BaseRepository


class TaskRepository(BaseRepository):

    def __init__(self):
        super().__init__("tasks")

    def create(self, title: str, description: str) -> int:
        return self.insert({"title": title, "description": description})

    def update(self, task_id: int, title: str, description: str) -> int:
        return self.update_by_id(task_id, {"title": title, "description": description})