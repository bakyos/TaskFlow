
from flask import Flask, render_template, request, redirect, url_for
from database import init_db, get_db_connection

app = Flask(__name__)

# Create the database table if it doesn't exist.
init_db()


@app.route("/")
def index():
    status_filter = request.args.get("status", "All")

    connection = get_db_connection()

    if status_filter in ["Pending", "Completed"]:
        tasks = connection.execute(
            """
            SELECT * FROM tasks
            WHERE status = ?
            ORDER BY created_at DESC
            """,
            (status_filter,)
        ).fetchall()
    else:
        status_filter = "All"
        tasks = connection.execute(
            "SELECT * FROM tasks ORDER BY created_at DESC"
        ).fetchall()

    connection.close()

    completed_count = sum(
        1 for task in tasks if task["status"] == "Completed"
    )
    pending_count = sum(
        1 for task in tasks if task["status"] == "Pending"
    )

    return render_template(
        "index.html",
        tasks=tasks,
        completed_count=completed_count,
        pending_count=pending_count,
        status_filter=status_filter
    )


@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        # Get the values submitted through the HTML form.
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "Medium")
        due_date = request.form.get("due_date", "").strip()

        # A task must have a title.
        if not title:
            return render_template(
                "add_task.html",
                error="Task title is required."
            )

        # Open a connection to the database.
        connection = get_db_connection()

        # Insert the new task into SQLite.
        connection.execute(
            """
            INSERT INTO tasks (title, description, priority, due_date)
            VALUES (?, ?, ?, ?)
            """,
            (title, description, priority, due_date or None)
        )

        # Save the changes and close the connection.
        connection.commit()
        connection.close()

        # Return the user to the dashboard.
        return redirect(url_for("index"))

    # If the user opens /add with GET, show the form.
    return render_template("add_task.html")



@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    connection = get_db_connection()

    # Find the task that we want to edit.
    task = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    # If the task doesn't exist, return a 404 error.
    if task is None:
        connection.close()
        return "Task not found", 404

    if request.method == "POST":
        # Read the updated values from the form.
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "Medium")
        status = request.form.get("status", "Pending")
        due_date = request.form.get("due_date", "").strip()

        # Validate the title.
        if not title:
            connection.close()
            return render_template(
                "edit_task.html",
                task=task,
                error="Task title is required."
            )

        # Update the existing task, not a new one.
        connection.execute(
            """
            UPDATE tasks
            SET title = ?,
                description = ?,
                priority = ?,
                status = ?,
                due_date = ?
            WHERE id = ?
            """,
            (
                title,
                description,
                priority,
                status,
                due_date or None,
                task_id
            )
        )

        connection.commit()
        connection.close()

        return redirect(url_for("index"))

    # GET request: display the existing task in the form.
    connection.close()
    return render_template("edit_task.html", task=task)


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    connection = get_db_connection()

    connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("index"))


@app.route("/toggle-status/<int:task_id>", methods=["POST"])
def toggle_status(task_id):
    connection = get_db_connection()

    task = connection.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()

    if task is not None:
        if task["status"] == "Completed":
            new_status = "Pending"
        else:
            new_status = "Completed"

        connection.execute(
            "UPDATE tasks SET status = ? WHERE id = ?",
            (new_status, task_id)
        )

        connection.commit()

    connection.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
