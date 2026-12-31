import sqlite3

# Connect to database
connection = sqlite3.connect("learning.db")

# Create cursor
cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS topics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    topic TEXT NOT NULL,
    status TEXT NOT NULL
)
""")

# Insert data
cursor.execute(
    "INSERT INTO topics (topic, status) VALUES (?, ?)",
    ("SQLite Database", "Completed")
)

# Save changes
connection.commit()

# Read data
cursor.execute("SELECT * FROM topics")
results = cursor.fetchall()

for item in results:
    print(item)



cursor.execute(
    "INSERT INTO topics (topic, status) VALUES (?, ?)",
    ("Python", "Completed")
)

cursor.execute(
    "INSERT INTO topics (topic, status) VALUES (?, ?)",
    ("FastAPI", "Completed")
)

# Update a topic
cursor.execute(
    "UPDATE topics SET status = ? WHERE topic = ?",
    ("In Progress", "Python")
)

connection.commit()

# Delete a topic
cursor.execute(
    "DELETE FROM topics WHERE topic = ?",
    ("FastAPI",)
)

connection.commit()
# Close connection
connection.close()