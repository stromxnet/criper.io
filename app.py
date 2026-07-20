"""
Navya Dairy - Milk Collection Management App
----------------------------------------------
A simple Flask + SQLite web app to record daily milk collection
from farmers, view records, and see farmer-wise totals.

Beginner note: this file is organized top-to-bottom as:
1. Setup (imports, app, database helpers)
2. Routes (the actual pages / URLs of the app)
Read it in that order to understand how it works.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from datetime import date

app = Flask(__name__)
app.secret_key = "navya-dairy-secret-key"  # needed for flash messages

DB_PATH = os.path.join(os.path.dirname(__file__), "navya_dairy.db")


def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets us access columns by name
    return conn


def init_db():
    """Create the milk_entries table if it doesn't already exist."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS milk_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farmer_name TEXT NOT NULL,
            entry_date TEXT NOT NULL,
            shift TEXT NOT NULL,
            quantity_liters REAL NOT NULL,
            fat_percent REAL NOT NULL,
            rate_per_liter REAL NOT NULL,
            amount REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()


# ---------------------------------------------------------------
# ROUTES
# ---------------------------------------------------------------

@app.route("/")
def index():
    """Dashboard: shows today's summary + the most recent entries."""
    conn = get_db()
    today = date.today().isoformat()

    today_totals = conn.execute(
        "SELECT COALESCE(SUM(quantity_liters),0) AS liters, "
        "COALESCE(SUM(amount),0) AS amount, COUNT(*) AS entries "
        "FROM milk_entries WHERE entry_date = ?", (today,)
    ).fetchone()

    recent_entries = conn.execute(
        "SELECT * FROM milk_entries ORDER BY entry_date DESC, id DESC LIMIT 10"
    ).fetchall()

    conn.close()
    return render_template(
        "index.html",
        today=today,
        today_totals=today_totals,
        recent_entries=recent_entries,
    )


@app.route("/add", methods=["GET", "POST"])
def add_entry():
    """Form to add a new milk collection entry."""
    if request.method == "POST":
        farmer_name = request.form["farmer_name"].strip()
        entry_date = request.form["entry_date"]
        shift = request.form["shift"]
        quantity = float(request.form["quantity_liters"])
        fat = float(request.form["fat_percent"])
        rate = float(request.form["rate_per_liter"])
        amount = round(quantity * rate, 2)

        if not farmer_name:
            flash("Farmer name is required.", "error")
            return redirect(url_for("add_entry"))

        conn = get_db()
        conn.execute(
            "INSERT INTO milk_entries "
            "(farmer_name, entry_date, shift, quantity_liters, fat_percent, rate_per_liter, amount) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (farmer_name, entry_date, shift, quantity, fat, rate, amount),
        )
        conn.commit()
        conn.close()

        flash(f"Entry added for {farmer_name} ({quantity} L).", "success")
        return redirect(url_for("index"))

    return render_template("add_entry.html", today=date.today().isoformat())


@app.route("/entries")
def entries():
    """Full list of all milk collection entries."""
    conn = get_db()
    all_entries = conn.execute(
        "SELECT * FROM milk_entries ORDER BY entry_date DESC, id DESC"
    ).fetchall()
    conn.close()
    return render_template("entries.html", entries=all_entries)


@app.route("/entries/<int:entry_id>/delete", methods=["POST"])
def delete_entry(entry_id):
    """Delete a single entry by id."""
    conn = get_db()
    conn.execute("DELETE FROM milk_entries WHERE id = ?", (entry_id,))
    conn.commit()
    conn.close()
    flash("Entry deleted.", "success")
    return redirect(url_for("entries"))


@app.route("/reports")
def reports():
    """Farmer-wise totals: total liters and total amount per farmer."""
    conn = get_db()
    summary = conn.execute(
        "SELECT farmer_name, "
        "SUM(quantity_liters) AS total_liters, "
        "SUM(amount) AS total_amount, "
        "COUNT(*) AS total_entries, "
        "AVG(fat_percent) AS avg_fat "
        "FROM milk_entries "
        "GROUP BY farmer_name "
        "ORDER BY total_amount DESC"
    ).fetchall()
    conn.close()
    return render_template("reports.html", summary=summary)


if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="0.0.0.0", port=5000)
