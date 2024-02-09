# outputs all module names
import sqlite3

# Establishing a connection to the SQLite database 
conn = sqlite3.connect('Studytrackr.db') 
cursor = conn.cursor()

# SQL-Abfrage für den Abruf der Namen aus der Tabelle Module
cursor.execute('SELECT module_name FROM Module')

# list of all module names  
names = cursor.fetchall()

# print all module names
for name in names:
    print(name[0])  # Hier wird der erste (und einzige) Eintrag des Tupels ausgegeben

# close connection
conn.close()
