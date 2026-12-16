import pandas as pd
from app_model.analytics import RepositoryAnalytics


def sample_data():
    return pd.DataFrame({
        "name": ["repo-a", "repo-b", "repo-c"],
        "language": ["Python", "Python", "JavaScript"],
        "stargazers_count": [100, 200, 50],
        "forks_count": [10, 20, 5]
    })


def test_total_stars():
    analytics = RepositoryAnalytics(sample_data())
    assert analytics.total_stars() == 350


def test_total_forks():
    analytics = RepositoryAnalytics(sample_data())
    assert analytics.total_forks() == 35


def test_top_repositories():
    analytics = RepositoryAnalytics(sample_data())
    assert analytics.top_repositories(1).iloc[0]["name"] == "repo-b"


def test_language_counts():
    analytics = RepositoryAnalytics(sample_data())
    assert analytics.language_counts()["Python"] == 2
