from app_model.validation import RepositoryValidator


def test_empty_name():
    assert RepositoryValidator.validate_field("name", "") is not None


def test_negative_stars():
    assert RepositoryValidator.validate_field(
        "stargazers_count", -10) is not None


def test_decimal_forks():
    assert RepositoryValidator.validate_field("forks_count", 2.5) is not None


def test_non_numeric_size():
    assert RepositoryValidator.validate_field("size", "abc") is not None


def test_valid_record():
    values = {
        "name": "example-repo",
        "language": "Python",
        "stargazers_count": 100,
        "forks_count": 20
    }

    assert RepositoryValidator.validate_record(values) is None
