from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime, date

app = Flask(__name__)

DATABASE = "task.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_db_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        assigned_to TEXT NOT NULL,
        created_by TEXT NOT NULL,
        priority TEXT NOT NULL,
        due_date TEXT NOT NULL,
        category TEXT,
        status TEXT DEFAULT 'Pending',
        created_at TEXT,
        updated_at TEXT,
        completed_at TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS comments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER,
        comment_message TEXT,
        added_by TEXT,
        created_at TEXT
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS status_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER,
        old_status TEXT,
        new_status TEXT,
        changed_by TEXT,
        changed_at TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()

@app.route("/")
def dashboard():

    conn = get_db_connection()

    total_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    pending = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Pending'"
    ).fetchone()[0]

    in_progress = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='In Progress'"
    ).fetchone()[0]

    completed = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
    ).fetchone()[0]

    overdue = conn.execute(
        """
        SELECT COUNT(*)
        FROM tasks
        WHERE due_date < ?
        AND status NOT IN ('Completed','Cancelled')
        """,
        (str(date.today()),)
    ).fetchone()[0]

    high_priority = conn.execute(
        """
        SELECT COUNT(*)
        FROM tasks
        WHERE priority IN ('High','Urgent')
        """
    ).fetchone()[0]

    latest_tasks = conn.execute(
        """
        SELECT *
        FROM tasks
        ORDER BY id DESC
        LIMIT 5
        """
    ).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        total_tasks=total_tasks,
        pending=pending,
        in_progress=in_progress,
        completed=completed,
        overdue=overdue,
        high_priority=high_priority,
        latest_tasks=latest_tasks
    )

@app.route("/add-task", methods=["GET","POST"])
def add_task():

    if request.method == "POST":

        title = request.form["title"]
        description = request.form["description"]
        assigned_to = request.form["assigned_to"]
        created_by = request.form["created_by"]
        priority = request.form["priority"]
        due_date = request.form["due_date"]
        category = request.form["category"]

        if not title:
            return render_template(
                "add_task.html",
                error="Task Title is required."
            )

        if not assigned_to:
            return render_template(
                "add_task.html",
                error="Please select assigned person."
            )

        if not due_date:
            return render_template(
                "add_task.html",
                error="Due Date is required."
            )

        if not priority:
            return render_template(
                "add_task.html",
                error="Please select task priority."
            )

        conn = get_db_connection()

        duplicate = conn.execute(
            """
            SELECT *
            FROM tasks
            WHERE title=?
            AND assigned_to=?
            AND status!='Completed'
            """,
            (title, assigned_to)
        ).fetchone()

        if duplicate:

            conn.close()

            return render_template(
                "add_task.html",
                error="Similar active task already exists for this user."
            )

        conn.execute(
            """
            INSERT INTO tasks(
                title,
                description,
                assigned_to,
                created_by,
                priority,
                due_date,
                category,
                status,
                created_at,
                updated_at
            )
            VALUES(?,?,?,?,?,?,?,?,?,?)
            """,
            (
                title,
                description,
                assigned_to,
                created_by,
                priority,
                due_date,
                category,
                "Pending",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_task.html")

@app.route("/tasks")
def task_list():

    search = request.args.get("search","")
    status = request.args.get("status","")
    priority = request.args.get("priority","")

    conn = get_db_connection()

    query = "SELECT * FROM tasks WHERE 1=1"
    params = []

    if search:
        query += """
        AND (
            title LIKE ?
            OR assigned_to LIKE ?
            OR category LIKE ?
        )
        """

        params.extend([
            f"%{search}%",
            f"%{search}%",
            f"%{search}%"
        ])

    if status:
        query += " AND status=?"
        params.append(status)

    if priority:
        query += " AND priority=?"
        params.append(priority)

    query += " ORDER BY id DESC"

    tasks = conn.execute(
        query,
        params
    ).fetchall()

    conn.close()

    return render_template(
        "task_list.html",
        tasks=tasks,
        search=search
    )

@app.route("/task/<int:task_id>")
def task_detail(task_id):

    conn = get_db_connection()

    task = conn.execute(
        "SELECT * FROM tasks WHERE id=?",
        (task_id,)
    ).fetchone()

    comments = conn.execute(
        """
        SELECT *
        FROM comments
        WHERE task_id=?
        ORDER BY id DESC
        """,
        (task_id,)
    ).fetchall()

    history = conn.execute(
        """
        SELECT *
        FROM status_history
        WHERE task_id=?
        ORDER BY id DESC
        """,
        (task_id,)
    ).fetchall()

    conn.close()

    return render_template(
        "task_detail.html",
        task=task,
        comments=comments,
        history=history
    )

@app.route("/update-task-status/<int:task_id>", methods=["POST"])
def update_task_status(task_id):

    new_status = request.form["status"]
    changed_by = request.form["changed_by"]

    conn = get_db_connection()

    task = conn.execute(
        "SELECT status FROM tasks WHERE id=?",
        (task_id,)
    ).fetchone()

    old_status = task["status"]

    completed_at = None

    if new_status == "Completed":
        completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn.execute(
        """
        UPDATE tasks
        SET status=?,
            updated_at=?,
            completed_at=?
        WHERE id=?
        """,
        (
            new_status,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            completed_at,
            task_id
        )
    )

    conn.execute(
        """
        INSERT INTO status_history(
            task_id,
            old_status,
            new_status,
            changed_by,
            changed_at
        )
        VALUES(?,?,?,?,?)
        """,
        (
            task_id,
            old_status,
            new_status,
            changed_by,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    conn.commit()
    conn.close()

    return redirect(f"/task/{task_id}")

@app.route("/add-comment/<int:task_id>", methods=["POST"])
def add_comment(task_id):

    comment = request.form["comment"]
    added_by = request.form["added_by"]

    conn = get_db_connection()

    conn.execute(
        """
        INSERT INTO comments(
            task_id,
            comment_message,
            added_by,
            created_at
        )
        VALUES(?,?,?,?)
        """,
        (
            task_id,
            comment,
            added_by,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    conn.commit()
    conn.close()

    return redirect(f"/task/{task_id}")

if __name__ == "__main__":
    app.run(debug=True)