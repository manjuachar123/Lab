import sqlite3

# Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect("my_database.db")
print("✅ Connected to SQLite database")

# Create a cursor object
cursor = conn.cursor()

# Create a sample table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER
)
""")

# Insert sample data
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Alice", 22))
conn.commit()

# Query the data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("📋 Students table:")
for row in rows:
    print(row)

# Close connection
conn.close()
print("🔒 SQLite connection closed")