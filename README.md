# RepoScope – GitHub Analytics

## Project Overview

RepoScope is an interactive GitHub repository analytics
application developed using Python and Streamlit for the
CST1510 CW2 coursework.

The application collects, cleans, stores and analyses
repository data obtained from the GitHub REST API.

It provides user authentication, data management,
interactive visualisations, repository popularity
rankings and an AI-powered data assistant.

The project demonstrates object-oriented programming,
database management, password hashing, input validation
and automated software testing.

## Features

•⁠  ⁠GitHub API data collection
•⁠  ⁠Data cleaning using Pandas
•⁠  ⁠User registration and authentication
•⁠  ⁠Bcrypt password hashing
•⁠  ⁠SQLite database and CRUD operations
•⁠  ⁠Interactive analytics dashboard
•⁠  ⁠Programming language distribution
•⁠  ⁠Repository popularity analysis
•⁠  ⁠AI-powered data assistant
•⁠  ⁠Input validation
•⁠  ⁠Automated testing

## Technologies

•⁠  ⁠Python
•⁠  ⁠Streamlit
•⁠  ⁠Pandas
•⁠  ⁠SQLite
•⁠  ⁠Bcrypt
•⁠  ⁠GitHub REST API
•⁠  ⁠Groq API
•⁠  ⁠Pytest

## Data Source

https://api.github.com/orgs/python/repos

The included dataset contains 100 repositories
and 8 selected data fields.

## Installation

Create and activate a virtual environment on macOS:

⁠ ```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
 ⁠```

## Running the Application

⁠ ```bash
python -m streamlit run main.py
 ```⁠

The database is initialized automatically from DATA/raw.csv
when the records table does not exist.

## AI Configuration

Create .streamlit/secrets.toml using the supplied example
and configure your own Groq API key.

Never commit real API keys to GitHub.

## Automated Testing

⁠ ```bash
python -m pytest -q
 ⁠```

## Object-Oriented Programming

•⁠  ⁠RepositoryAnalytics
•⁠  ⁠RepositoryValidator

## Limitations

This application is an educational prototype.
The dataset is a snapshot, and the AI assistant uses
a data summary rather than the entire dataset.
Local SQLite data may not persist on cloud hosting.

## Acknowledgements

Based on CST1510 laboratory teaching materials.
AI assistance was used for guidance, debugging,
code development and testing.
## Project Structure

⁠ text
CST1510_CW2/
├── main.py
├── fetch_data.py
├── load_data.py
├── app_model/
│   ├── db.py
│   ├── records.py
│   ├── analytics.py
│   ├── validation.py
│   ├── session.py
│   └── ai.py
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
├── DATA/
│   └── raw.csv
├── tests/
├── .streamlit/
├── .gitignore
├── requirements.txt
└── README.md
 ⁠

## Deployment

The application is deployed using Streamlit Community Cloud.

https://reposcope-cst1510.streamlit.app

Authorised users can access the deployed application,
register an account and log in to explore its features.