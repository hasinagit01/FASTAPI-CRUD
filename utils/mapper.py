import dataclasses
import typing
from datetime import datetime

_hints_cache: dict = {}


class ModelMapper:
    @classmethod
    def to_model(cls, model_class, row: dict):
        if model_class not in _hints_cache:
            _hints_cache[model_class] = typing.get_type_hints(model_class)
        hints = _hints_cache[model_class]
        kwargs = {}
        for field in dataclasses.fields(model_class):
            value = row.get(field.name)
            if value is not None and cls._is_datetime_field(hints[field.name]):
                value = datetime.fromisoformat(value)
            kwargs[field.name] = value
        return model_class(**kwargs)

    @classmethod
    def _is_datetime_field(cls, hint) -> bool:
        if hint is datetime:
            return True
        if typing.get_origin(hint) is typing.Union:
            return datetime in typing.get_args(hint)
        return False
