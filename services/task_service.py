from typing import Dict, List, Optional
from models import Task
from database import task_repository, DuplicateError
from utils import ModelMapper
from services.business_error import BusinessError
from validators import TaskValidator

class TaskService:
    def __init__(self):
        self.task_repository = task_repository
        self.validator = TaskValidator()

    def create_task(self, title: str, description: Optional[str]) -> Task:
        title = self.validator.validate_title(title)
        description = self.validator.validate_description(description)

        try:
            task_id = self.task_repository.create(title, description)
        except DuplicateError:
            raise BusinessError("Une tâche avec ce titre existe déjà.")

        rows = self.task_repository.find_by({"id": task_id})
        return ModelMapper.to_model(Task, rows[0])

    def count_tasks(self) -> int:
        return self.task_repository.count()

    def list_tasks(self, page: int = 1, limit: Optional[int] = None) -> List[Task]:
        if limit is None:
            rows = self.task_repository.find_all()
        else:
            offset = (page - 1) * limit
            rows = self.task_repository.find_all(limit=limit, offset=offset)
        return [ModelMapper.to_model(Task, row) for row in rows]

    def get_task(self, task_id: int) -> Optional[Task]:
        self.validator.validate_id(task_id)

        rows = self.task_repository.find_by({"id": task_id})
        return ModelMapper.to_model(Task, rows[0]) if rows else None

    def update_task(self, task_id: int, new_title: str, new_description: Optional[str]) -> Task:
        self.validator.validate_id(task_id)

        new_title = self.validator.validate_title(new_title)
        new_description = self.validator.validate_description(new_description)

        try:
            rows_affected = self.task_repository.update(task_id, new_title, new_description)
        except DuplicateError:
            raise BusinessError("Le titre est déjà utilisé par une autre tâche")

        if rows_affected != 1:
            raise BusinessError(f"Tâche ID {task_id} non trouvée", status_code=404)

        rows = self.task_repository.find_by({"id": task_id})
        return ModelMapper.to_model(Task, rows[0])

    def delete_tasks(self, ids: List[int]) -> Dict[str, int]:
        if not ids:
            raise BusinessError("La liste d'IDs est vide")
        for task_id in ids:
            self.validator.validate_id(task_id)
        deleted = self.task_repository.delete_by_ids(ids)
        return {"requested": len(ids), "deleted": deleted}
