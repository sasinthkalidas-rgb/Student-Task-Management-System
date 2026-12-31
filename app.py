from datetime import date, datetime
from pathlib import Path
import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "tasks.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-before-deployment"


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                subject TEXT DEFAULT '',
                due_date TEXT DEFAULT '',
                priority TEXT NOT NULL DEFAULT 'Medium',
                status TEXT NOT NULL DEFAULT 'To Do',
                created_at TEXT NOT NULL
            )
        """)
        count = db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        if count == 0:
            samples = [
                ("Complete Python lab record", "Finish the remaining programs and check output.", "Python", "2027-01-05", "High", "In Progress"),
                ("Prepare mathematics assignment", "Revise the examples and write the solutions.", "Mathematics", "2027-01-08", "Medium", "To Do"),
                ("Read Git branching notes", "Practice creating and merging branches.", "Git & GitHub", "2027-01-03", "Low", "Completed"),
            ]
            for title, description, subject, due_date, priority, status in samples:
                db.execute("""
                    INSERT INTO tasks
                    (title, description, subject, due_date, priority, status, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (title, description, subject, due_date, priority, status,
                      datetime.now().isoformat(timespec="seconds")))


@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    status_filter = request.args.get("status", "All")
    query = "SELECT * FROM tasks WHERE 1=1"
    params = []
    if search:
        query += " AND (title LIKE ? OR subject LIKE ? OR description LIKE ?)"
        term = f"%{search}%"
        params.extend([term, term, term])
    if status_filter in ("To Do", "In Progress", "Completed"):
        query += " AND status = ?"
        params.append(status_filter)
    query += """
        ORDER BY
        CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END,
        CASE WHEN due_date = '' THEN 1 ELSE 0 END,
        due_date ASC, id DESC
    """
    with get_db() as db:
        tasks = db.execute(query, params).fetchall()
        totals = db.execute("""
            SELECT COUNT(*) AS total,
                   SUM(CASE WHEN status='To Do' THEN 1 ELSE 0 END) AS todo,
                   SUM(CASE WHEN status='In Progress' THEN 1 ELSE 0 END) AS progress,
                   SUM(CASE WHEN status='Completed' THEN 1 ELSE 0 END) AS completed
            FROM tasks
        """).fetchone()
    stats = {key: totals[key] or 0 for key in ("total", "todo", "progress", "completed")}
    today = date.today().isoformat()
    return render_template("index.html", tasks=tasks, stats=stats, search=search,
                           status_filter=status_filter, today=today)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    if not title:
        flash("Please enter a task title.", "error")
        return redirect(url_for("index"))
    values = (
        title,
        request.form.get("description", "").strip(),
        request.form.get("subject", "").strip(),
        request.form.get("due_date", "").strip(),
        request.form.get("priority", "Medium"),
        "To Do",
        datetime.now().isoformat(timespec="seconds"),
    )
    with get_db() as db:
        db.execute("""
            INSERT INTO tasks
            (title, description, subject, due_date, priority, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, values)
    flash("Task added successfully.", "success")
    return redirect(url_for("index"))


@app.route("/task/<int:task_id>/edit", methods=["POST"])
def edit_task(task_id):
    title = request.form.get("title", "").strip()
    if not title:
        flash("Task title cannot be empty.", "error")
        return redirect(url_for("index"))
    status = request.form.get("status", "To Do")
    priority = request.form.get("priority", "Medium")
    if status not in ("To Do", "In Progress", "Completed"):
        status = "To Do"
    if priority not in ("Low", "Medium", "High"):
        priority = "Medium"
    with get_db() as db:
        db.execute("""
            UPDATE tasks
            SET title=?, description=?, subject=?, due_date=?, priority=?, status=?
            WHERE id=?
        """, (title, request.form.get("description", "").strip(),
              request.form.get("subject", "").strip(),
              request.form.get("due_date", "").strip(),
              priority, status, task_id))
    flash("Task updated.", "success")
    return redirect(url_for("index"))


@app.route("/task/<int:task_id>/status", methods=["POST"])
def update_status(task_id):
    status = request.form.get("status", "To Do")
    if status in ("To Do", "In Progress", "Completed"):
        with get_db() as db:
            db.execute("UPDATE tasks SET status=? WHERE id=?", (status, task_id))
        flash("Task status updated.", "success")
    return redirect(url_for("index"))


@app.route("/task/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    with get_db() as db:
        db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    flash("Task deleted.", "success")
    return redirect(url_for("index"))


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=50008, debug=True)
