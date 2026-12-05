import sqlite3
from pathlib import Path

db = Path(__file__).with_name("zewail_dashboard.db")
con = sqlite3.connect(db)
print("Students:", con.execute("SELECT COUNT(*) FROM students").fetchone()[0])
print("School enrollment:")
for school, n in con.execute("SELECT school, COUNT(*) FROM students GROUP BY school ORDER BY COUNT(*) DESC"):
    print(f"  {school}: {n}")
print("Programs:", con.execute("SELECT COUNT(DISTINCT program) FROM students").fetchone()[0])
print("Average GPA:", round(con.execute("SELECT AVG(gpa) FROM students").fetchone()[0], 3))
print("Average target GPA:", round(con.execute("SELECT AVG(target_gpa) FROM students").fetchone()[0], 3))
con.close()
