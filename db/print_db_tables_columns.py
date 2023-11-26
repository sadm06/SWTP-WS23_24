import sqlite3

# Verbindung zur SQLite-Datenbank herstellen
conn = sqlite3.connect('Studytrackr.db')  # Ersetze 'Studytrackr.db' durch den tatsächlichen Namen deiner Datenbankdatei
cursor = conn.cursor()

# SQL-Befehl, um alle Tabellennamen abzurufen
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

# Ausgabe der Tabellennamen und ihrer Spalten
for table in tables:
    print(f"Table: {table[0]}")
    cursor.execute(f"PRAGMA table_info({table[0]});")
    columns = cursor.fetchall()
    for column in columns:
        print(f"  Column: {column[1]}")

# Verbindung schließen
conn.close()
