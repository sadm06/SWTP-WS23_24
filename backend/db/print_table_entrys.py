# Returns all entries from the User table
import sqlite3

# Establishing a connection to the SQLite database
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()

# sql query to get all table names
query = 'SELECT * FROM User'

# execute sql query with data and fetch all
cursor.execute(query)
rows = cursor.fetchall()

# extract column names
columns = [description[0] for description in cursor.description]

# print column names
print(", ".join(columns))

# print all rows of data from table
for row in rows:
    print(row)

# close connection
conn.close()
