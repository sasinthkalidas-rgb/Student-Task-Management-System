# Student Task Management System

A student-friendly task planner built with **Python Flask, SQLite, HTML and CSS**. It demonstrates practical Git and GitHub workflows including commits, branches, merging and pull requests.

## Features

* Add, view, edit and delete academic tasks
* Track task status: To Do, In Progress and Completed
* Set subject, due date and priority
* Search by task title, subject or description
* Filter tasks by status
* Dashboard summary cards
* SQLite database (created automatically on first run)
* Responsive professional dashboard layout

## Requirements

* Python 3.9 or newer
* Git
* A GitHub account
* Internet connection for the optional Google Fonts import; the app itself works without it

## Run locally

### Windows

```bash
py -m venv .venv
.venv\\\\Scripts\\\\activate
pip install -r requirements.txt
py app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:50008** in your browser.

The first run creates `tasks.db` and inserts three sample tasks. The database is intentionally ignored by Git so each person can have their own local task data.

## Suggested Git and GitHub practical demonstration

### 1\. Configure Git (once)

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

### 2\. Initialize and make the first commit

Run these commands from the project folder:

```bash
git init
git add .
git status
git commit -m "Initial commit: student task manager"
```

### 3\. Create a GitHub repository

1. Sign in to GitHub and choose **New repository**.
2. Name it `student-task-management-system`.
3. Keep it empty (do not add a README, license or `.gitignore`, because these are already included).
4. Copy the repository HTTPS URL.

Connect and push:

```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-task-management-system.git
git push -u origin main
```

Replace the URL with your own repository URL.

### 4\. Demonstrate feature branches

Create a branch for a feature:

```bash
git switch -c feature/task-search
```

Make a small change in the project (for example, improve the search placeholder or add a small UI label), then:

```bash
git add .
git commit -m "Improve task search interface"
git push -u origin feature/task-search
```

On GitHub, open a **Pull Request** from `feature/task-search` into `main`, review it, and merge it. Back in the terminal:

```bash
git switch main
git pull origin main
git branch -d feature/task-search
```

For a second branch demonstration, use `feature/dashboard-ui` and make a different small interface improvement.

### 5\. Useful Git commands to explain

|Command|Purpose|
|-|-|
|`git status`|Shows changed and staged files|
|`git add .`|Stages changes|
|`git commit -m "message"`|Saves a version locally|
|`git log --oneline`|Shows commit history|
|`git branch`|Lists branches|
|`git switch -c branch-name`|Creates and switches to a branch|
|`git merge branch-name`|Merges a branch|
|`git push`|Uploads commits to GitHub|
|`git pull`|Downloads and integrates remote changes|
|`git clone URL`|Copies a remote repository locally|

## Suggested live demo sequence

1. Start the Flask app and show the dashboard.
2. Add a task with a subject, due date and priority.
3. Edit it and change its status to In Progress.
4. Search for the task and filter by status.
5. Mark it Completed, then show the dashboard count changing.
6. Delete a sample task if appropriate.
7. Show the source files and explain Flask routes and SQLite storage.
8. In the terminal, show `git status`, `git log --oneline` and the branches.
9. Open GitHub and show the repository, commits, branch and merged Pull Request.

## Project structure

```text
Student\_Task\_Management\_System/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   └── index.html
└── static/
    └── style.css
```

`tasks.db` is generated automatically when the application starts and is not committed to Git.

## Notes

* This is a local academic demonstration project, not a production-hosted service.
* Before deploying publicly, replace the development secret key, disable Flask debug mode, add authentication and apply production security settings.
* Do not commit passwords, API keys, personal information or local database files.



Documentation updated for Student Task Management System.

