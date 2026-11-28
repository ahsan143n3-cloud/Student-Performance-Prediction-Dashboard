# Student Performance Prediction Dashboard

A beginner-friendly Streamlit project for Programming for AI Assignment #2.

## Project objective
Build an interactive dashboard for a student-performance classification idea.
This assignment version includes database-backed authentication, sample data,
visualizations, and a simulated performance estimator. It does **not** train an ML model.

## Planned public dataset
UCI Student Performance:
https://archive.ics.uci.edu/dataset/320/student+performance

## Features
- User signup and login
- SQLite database
- PBKDF2 password hashing with a unique salt
- Dashboard with sample student records and charts
- Rule-based demonstration estimator
- About page describing the project and dataset

## Installation (Windows / VS Code)

1. Install Python.
2. Open this folder in VS Code.
3. Open Terminal and create a virtual environment:

   `python -m venv myvenv`

4. Activate it in PowerShell:

   `.\myvenv\Scripts\Activate.ps1`

   If PowerShell blocks activation, run this command in the current terminal:

   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

   Then activate again.

5. Install dependencies:

   `python -m pip install -r requirements.txt`

6. Run the application:

   `streamlit run app.py`

7. Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Database
The SQLite database file `users.db` is created automatically when the app starts.
It is excluded from GitHub because it contains account information.

## Security notes
- Passwords are not stored as plain text.
- Passwords are hashed using PBKDF2-HMAC-SHA256 with a random salt.
- Do not commit `.env`, credentials, database files, or virtual environments.
- This is an educational prototype, not a production authentication system.

## Future work
For the final course project, clean and explore the UCI dataset, train a
classification model, evaluate it, and replace the demonstration estimator
with model-based predictions.
