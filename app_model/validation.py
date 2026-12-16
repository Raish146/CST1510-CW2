class RepositoryValidator:

    numeric_fields = [
        "stargazers_count",
        "forks_count",
        "open_issues_count",
        "size"
    ]

    @staticmethod
    def validate_field(column, value):
        if column == "name" and not str(value or "").strip():
            return "Repository name cannot be empty."

        if column in RepositoryValidator.numeric_fields:
            try:
                number = float(value)
                if number < 0 or not number.is_integer():
                    return f"{column} must be a non-negative whole number."
            except (ValueError, TypeError):
                return f"{column} must be numeric."

        return None

    @classmethod
    def validate_record(cls, values):
        for column, value in values.items():
            error = cls.validate_field(column, value)
            if error:
                return error

        return None
