# Faculty Demonstration Guide

## Project title
Student Task Management System

## Short introduction
"Our project is a Student Task Management System developed using Python Flask. It helps students organize assignments and academic activities by recording task details, setting deadlines and tracking progress. We used SQLite to store tasks and Git and GitHub to manage source-code versions and collaboration."

## Explain the modules
- **Dashboard:** Displays total, To Do, In Progress and Completed task counts.
- **Add task:** Saves a task title, description, subject, due date and priority.
- **Task list:** Displays tasks and their status.
- **Edit task:** Allows task information to be updated.
- **Status update:** Moves a task through To Do, In Progress and Completed.
- **Delete task:** Removes a task.
- **Search and filter:** Helps find tasks quickly.

## Explain the technologies
- **Python:** Main programming language.
- **Flask:** Connects browser requests to Python functions.
- **HTML:** Defines the page structure.
- **CSS:** Provides the visual design and responsive layout.
- **SQLite:** Stores task records in a local database.
- **Git:** Tracks changes and versions of source files.
- **GitHub:** Hosts the remote repository and supports collaboration.

## Explain Git vs GitHub
"Git is a version-control tool that runs on our computer and records code changes. GitHub is an online platform where we host the Git repository and collaborate using branches and pull requests."

## Likely viva questions

**1. What is the purpose of this project?**  
To help students organize academic tasks, deadlines and progress in one place.

**2. What is Flask?**  
Flask is a lightweight Python web framework used to build web applications.

**3. Why did you use SQLite?**  
It is lightweight, file-based and suitable for a small academic project.

**4. What is a repository?**  
A repository stores project files and their version history.

**5. What is a commit?**  
A commit is a recorded snapshot of staged changes with a message.

**6. What is a branch?**  
A branch is an independent line of development used to work on a feature without directly changing the main branch.

**7. What is a pull request?**  
A GitHub feature used to propose, review and merge changes from one branch into another.

**8. What is the difference between Git and GitHub?**  
Git is the version-control system; GitHub is an online hosting and collaboration platform for Git repositories.

**9. Where are the tasks stored?**  
In the local SQLite database file named `tasks.db`.

**10. What happens if the database file is deleted?**  
The application creates a new database and inserts sample tasks on the next start.
