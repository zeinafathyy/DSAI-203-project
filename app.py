import os
import sqlite3
from flask import Flask, jsonify, render_template

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "zewail_dashboard.db")

app = Flask(__name__)

def get_connection():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(
            "Database not found. Keep zewail_dashboard.db beside app.py."
        )
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/students")
def api_students():
    con = get_connection()
    rows = [dict(row) for row in con.execute(
        """SELECT student_id, school, program, enrollment_date, gender,
                  status, semester, completed_credit_hours, gpa, target_gpa
           FROM students ORDER BY student_id"""
    )]
    con.close()
    return jsonify(rows)

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "database": os.path.basename(DB_PATH)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
