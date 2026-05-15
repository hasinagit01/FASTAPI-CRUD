from datetime import datetime
from models import Task
from utils import ModelMapper


class TestModelMapper:
    def _row(self, **kwargs):
        base = {"id": 1, "title": "Test", "description": "Desc", "created_at": None, "updated_at": None}
        base.update(kwargs)
        return base

    def test_basic_fields_mapped(self):
        task = ModelMapper.to_model(Task, self._row())
        assert task.id == 1
        assert task.title == "Test"
        assert task.description == "Desc"

    def test_datetime_fields_parsed(self):
        task = ModelMapper.to_model(Task, self._row(
            created_at="2026-05-14 10:00:00",
            updated_at="2026-05-14 11:00:00",
        ))
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)
        assert task.created_at == datetime(2026, 5, 14, 10, 0, 0)

    def test_none_datetime_stays_none(self):
        task = ModelMapper.to_model(Task, self._row())
        assert task.created_at is None
        assert task.updated_at is None
