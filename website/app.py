from flask import Flask, render_template
from pathlib import Path
import sqlite3

app = Flask(__name__)
DB_PATH = Path(__file__).resolve().parent.parent / "database" / "project.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html", show_records=False)

@app.route("/records")
def records():
    conn = get_db_connection()
    try:
        patients = conn.execute("SELECT * FROM patients").fetchall()
    finally:
        conn.close()
    return render_template("index.html", show_records=True,
                           patients=patients)


@app.route("/analysis")
def analysis():
    conn = get_db_connection()
    try:
        patients = conn.execute("SELECT * FROM patients").fetchall()
    finally:
        conn.close()

    chart_data = {}
    for patient in patients:
        category = patient["gender"]
        chart_data[category] = chart_data.get(category, 0) + 1

    age_groups = {
        "Under 40": 0,
        "40–49": 0,
        "50–59": 0,
        "60 and over": 0,
    }

    for patient in patients:
        age = patient["age"]

        if age is None:
            continue
        elif age < 40:
            age_groups["Under 40"] += 1
        elif age < 50:
            age_groups["40–49"] += 1
        elif age < 60:
            age_groups["50–59"] += 1
        else:
            age_groups["60 and over"] += 1

    return render_template(
        "analysis.html",
        chart_labels=list(chart_data.keys()),
        chart_values=list(chart_data.values()),
        age_labels=list(age_groups.keys()),
        age_values=list(age_groups.values()),
    )

if __name__ == "__main__":
    app.run(debug=True)
