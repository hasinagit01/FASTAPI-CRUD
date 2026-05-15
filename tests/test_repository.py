import pytest
from database.repositories.task_repository import TaskRepository


@pytest.fixture
def repo(test_db):
    return TaskRepository()


class TestTaskRepository:
    def test_create_and_find_by_id(self, repo):
        task_id = repo.create("Titre", "Description")
        rows = repo.find_by({"id": task_id})

        assert len(rows) == 1
        assert rows[0]["title"] == "Titre"
        assert rows[0]["description"] == "Description"

    def test_find_all_returns_all(self, repo):
        repo.create("Tâche 1", "Desc 1")
        repo.create("Tâche 2", "Desc 2")

        rows = repo.find_all()

        assert len(rows) == 2

    def test_find_all_ordered_by_id_desc(self, repo):
        repo.create("Première", "")
        repo.create("Deuxième", "")

        rows = repo.find_all()

        assert rows[0]["title"] == "Deuxième"

    def test_update(self, repo):
        task_id = repo.create("Titre original", "Desc")
        repo.update(task_id, "Titre modifié", "Nouvelle desc")

        rows = repo.find_by({"id": task_id})

        assert rows[0]["title"] == "Titre modifié"
        assert rows[0]["description"] == "Nouvelle desc"

    def test_find_by_not_found(self, repo):
        assert repo.find_by({"title": "Inexistant"}) == []
