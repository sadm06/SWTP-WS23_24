# Outputs all DB tables and their columns
import sqlite3

# Establishing a connection to the SQLite database
conn = sqlite3.connect('Studytrackr.db') 
cursor = conn.cursor()

# sql query to get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

# print all table names
for table in tables:
    print(f"Table: {table[0]}")
    cursor.execute(f"PRAGMA table_info({table[0]});")
    columns = cursor.fetchall()
    for column in columns:
        print(f"  Column: {column[1]}")

# close connection
conn.close()
