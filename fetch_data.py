from pathlib import Path
import requests
import pandas as pd

URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}


def get_data(url, params):
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("API error:", error)
        return None


def make_table(data, records_key=None):
    records = data[records_key] if records_key else data
    return pd.json_normalize(records)


KEEP = [
    "name",
    "language",
    "stargazers_count",
    "forks_count",
    "open_issues_count",
    "size",
    "created_at",
    "updated_at"
]


def tidy_data(df):
    df = df[KEEP].copy()
    df = df.dropna(subset=["name"])
    df = df.drop_duplicates(subset=["name"])
    df["language"] = df["language"].fillna("Unknown")
    return df


def save_data(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print("CSV file saved successfully!")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)

    if data is None:
        raise SystemExit("Data could not be downloaded.")

    df = make_table(data)
    df = tidy_data(df)

    print("Cleaned records:", len(df))
    print(df.isna().sum())

    save_data(df, Path(__file__).parent / "DATA/raw.csv")
