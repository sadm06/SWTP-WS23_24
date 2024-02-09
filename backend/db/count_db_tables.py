# counts the amount of tables
import sqlite3

# establish connection to database
conn = sqlite3.connect('Studytrackr.db')

# create cursor for database operation
cursor = conn.cursor()

# sql query to get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

# fetch all table names as list
tables = cursor.fetchall()
# print all table names
print(f"Anzahl der Tabellen: {len(tables)}") 

# close connection
conn.close()
