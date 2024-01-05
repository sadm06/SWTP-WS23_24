# zählt Anzahl der DB Tabellen und gibt die Zahl aus
import sqlite3

# Verbindung zur Datenbank herstellen
conn = sqlite3.connect('Studytrackr.db')

# Cursor erstellen
cursor = conn.cursor()

# SQL-Abfrage, um alle Tabellen abzurufen
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

# Alle Tabellennamen ausgeben
tables = cursor.fetchall()
print(f"Anzahl der Tabellen: {len(tables)}")

# Verbindung schließen
conn.close()
