from flask import Flask, render_template, request, redirect
import sqlite3
import threading
import os
import sys
import webview


def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


app = Flask(
    __name__,
    template_folder=resource_path("templates"),
    static_folder=resource_path("static"),
)

DB = os.path.join(os.path.abspath("."), "applications.db")


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    if not os.path.exists(DB):
        conn = get_db()
        with open(resource_path("database/schema.sql"), "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()


@app.route("/")
def index():
    selected_status = request.args.get("status", "").strip()
    conn = get_db()

    if selected_status:
        apps = conn.execute(
            """
            SELECT * FROM applications
            WHERE status = ?
            ORDER BY date_applied DESC, id DESC
            """,
            (selected_status,),
        ).fetchall()
    else:
        apps = conn.execute(
            """
            SELECT * FROM applications
            ORDER BY date_applied DESC, id DESC
            """
        ).fetchall()

    counts = {
        "total": conn.execute("SELECT COUNT(*) FROM applications").fetchone()[0],
        "Applied": conn.execute(
            "SELECT COUNT(*) FROM applications WHERE status = 'Applied'"
        ).fetchone()[0],
        "Interview": conn.execute(
            "SELECT COUNT(*) FROM applications WHERE status = 'Interview'"
        ).fetchone()[0],
        "Offer": conn.execute(
            "SELECT COUNT(*) FROM applications WHERE status = 'Offer'"
        ).fetchone()[0],
        "Rejected": conn.execute(
            "SELECT COUNT(*) FROM applications WHERE status = 'Rejected'"
        ).fetchone()[0],
    }

    conn.close()

    return render_template(
        "index.html",
        apps=apps,
        counts=counts,
        selected_status=selected_status,
    )


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        company = request.form["company"].strip()
        position = request.form["position"].strip()
        status = request.form["status"].strip()
        date_applied = request.form["date"].strip()
        notes = request.form["notes"].strip()

        conn = get_db()
        conn.execute(
            """
            INSERT INTO applications (company, position, status, date_applied, notes)
            VALUES (?, ?, ?, ?, ?)
            """,
            (company, position, status, date_applied, notes),
        )
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = get_db()

    if request.method == "POST":
        company = request.form["company"].strip()
        position = request.form["position"].strip()
        status = request.form["status"].strip()
        date_applied = request.form["date"].strip()
        notes = request.form["notes"].strip()

        conn.execute(
            """
            UPDATE applications
            SET company = ?, position = ?, status = ?, date_applied = ?, notes = ?
            WHERE id = ?
            """,
            (company, position, status, date_applied, notes, id),
        )
        conn.commit()
        conn.close()

        return redirect("/")

    app_data = conn.execute(
        "SELECT * FROM applications WHERE id = ?",
        (id,),
    ).fetchone()

    conn.close()

    if app_data is None:
        return redirect("/")

    return render_template("edit.html", app=app_data)


@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM applications WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")


def start_flask():
    app.run(debug=False, use_reloader=False, port=5000)


if __name__ == "__main__":
    init_db()

    flask_thread = threading.Thread(target=start_flask, daemon=True)
    flask_thread.start()

    webview.create_window(
        "Job Application Tracker",
        "http://127.0.0.1:5000",
        width=1200,
        height=800,
        min_size=(900, 650),
    )
    webview.start()