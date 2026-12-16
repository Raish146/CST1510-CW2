class RepositoryAnalytics:

    def __init__(self, df):
        self.df = df.copy()

    def total_stars(self):
        return self.df["stargazers_count"].sum()

    def total_forks(self):
        return self.df["forks_count"].sum()

    def top_repositories(self, limit=10):
        return self.df.nlargest(limit, "stargazers_count")

    def language_counts(self):
        return self.df["language"].value_counts()
