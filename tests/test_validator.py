import pytest
from validators import TaskValidator
from services.business_error import BusinessError


class TestTaskValidator:
    def setup_method(self):
        self.validator = TaskValidator()

    # --- validate_title ---

    def test_title_valid(self):
        assert self.validator.validate_title("Ma tâche") == "Ma tâche"

    def test_title_strips_whitespace(self):
        assert self.validator.validate_title("  Ma tâche  ") == "Ma tâche"

    def test_title_exact_minimum(self):
        assert self.validator.validate_title("ab") == "ab"

    def test_title_too_short_raises(self):
        with pytest.raises(BusinessError, match="2 caractères"):
            self.validator.validate_title("x")

    def test_title_empty_raises(self):
        with pytest.raises(BusinessError):
            self.validator.validate_title("")

    def test_title_none_raises(self):
        with pytest.raises(BusinessError):
            self.validator.validate_title(None)

    # --- validate_description ---

    def test_description_valid(self):
        assert self.validator.validate_description("Ma description") == "Ma description"

    def test_description_strips_whitespace(self):
        assert self.validator.validate_description("  desc  ") == "desc"

    def test_description_none_returns_empty(self):
        assert self.validator.validate_description(None) == ""

    def test_description_empty_returns_empty(self):
        assert self.validator.validate_description("") == ""
