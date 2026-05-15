from services.business_error import BusinessError


class TaskValidator:
    def validate_id(self, task_id) -> int:
        if not isinstance(task_id, int) or task_id <= 0:
            raise BusinessError("ID invalide")
        return task_id

    def validate_title(self, title: str) -> str:
        if not isinstance(title, str) or len(title.strip()) < 2:
            raise BusinessError("Le titre doit contenir au moins 2 caractères")
        return title.strip()

    def validate_description(self, description: str) -> str:
        if description is None:
            return ""
        return description.strip()
