import pytest
from unittest.mock import MagicMock
from services import TaskService, BusinessError


def make_row(id=1, title="Tâche", description="Desc",
             created_at="2026-05-14 10:00:00", updated_at="2026-05-14 10:00:00"):
    return {"id": id, "title": title, "description": description,
            "created_at": created_at, "updated_at": updated_at}


@pytest.fixture
def service():
    mock_repo = MagicMock()
    svc = TaskService()
    svc.task_repository = mock_repo
    return svc, mock_repo


class TestCreateTask:
    def test_success(self, service):
        svc, repo = service
        repo.create.return_value = 1
        repo.find_by.return_value = [make_row(title="Tâche test")]

        task = svc.create_task("Tâche test", "Desc")

        assert task.id == 1
        assert task.title == "Tâche test"
        repo.create.assert_called_once_with("Tâche test", "Desc")

    def test_title_too_short_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError, match="2 caractères"):
            svc.create_task("x", "Desc")

    def test_title_none_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError):
            svc.create_task(None, "Desc")


class TestGetTask:
    def test_success(self, service):
        svc, repo = service
        repo.find_by.return_value = [make_row()]

        task = svc.get_task(1)

        assert task.id == 1

    def test_not_found_returns_none(self, service):
        svc, repo = service
        repo.find_by.return_value = []

        assert svc.get_task(999) is None

    def test_invalid_id_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError, match="ID invalide"):
            svc.get_task(-1)

    def test_zero_id_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError):
            svc.get_task(0)


class TestUpdateTask:
    def test_success(self, service):
        svc, repo = service
        repo.find_by.return_value = [make_row(title="Modifié")]
        repo.update.return_value = 1

        task = svc.update_task(1, "Modifié", "Nouvelle desc")

        assert task.title == "Modifié"

    def test_not_found_raises(self, service):
        svc, repo = service
        repo.find_by.return_value = None

        with pytest.raises(BusinessError, match="non trouvée"):
            svc.update_task(999, "Titre", "Desc")

    def test_invalid_id_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError, match="ID invalide"):
            svc.update_task(-1, "Titre", "Desc")


class TestDeleteTasks:
    def test_success_single(self, service):
        svc, repo = service
        repo.delete_by_ids.return_value = 1

        result = svc.delete_tasks([1])

        repo.delete_by_ids.assert_called_once_with([1])
        assert result == {"requested": 1, "deleted": 1}

    def test_success_multiple(self, service):
        svc, repo = service
        repo.delete_by_ids.return_value = 3

        result = svc.delete_tasks([1, 2, 3])

        repo.delete_by_ids.assert_called_once_with([1, 2, 3])
        assert result == {"requested": 3, "deleted": 3}

    def test_partial_delete(self, service):
        svc, repo = service
        repo.delete_by_ids.return_value = 2

        result = svc.delete_tasks([1, 2, 999])

        assert result == {"requested": 3, "deleted": 2}

    def test_empty_list_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError, match="vide"):
            svc.delete_tasks([])

    def test_invalid_id_raises(self, service):
        svc, _ = service
        with pytest.raises(BusinessError, match="ID invalide"):
            svc.delete_tasks([-1])
