import sqlite3

# Connect to database
conn = sqlite3.connect("college.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

# CREATE
cursor.execute(
    "INSERT INTO students(name, age, course) VALUES (?, ?, ?)",
    ("Rahul", 20, "Computer Engineering")
)

# READ
print("Student Records:")
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)

# UPDATE
cursor.execute(
    "UPDATE students SET age = ? WHERE name = ?",
    (21, "Rahul")
)

# DELETE
cursor.execute(
    "DELETE FROM students WHERE name = ?",
    ("Rahul",)
)

conn.commit()
conn.close()

print("CRUD operations completed successfully.")