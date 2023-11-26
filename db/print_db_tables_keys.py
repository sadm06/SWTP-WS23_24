import sqlite3

# Verbindung zur SQLite-Datenbank herstellen
conn = sqlite3.connect('Studytrackr.db')  # Ersetze 'Studytrackr.db' durch den tatsächlichen Namen deiner Datenbankdatei
cursor = conn.cursor()

# SQL-Befehl, um alle Tabellennamen abzurufen
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

# Ausgabe der Tabellennamen, ihrer Spalten, Primär- und Fremdschlüssel
for table in tables:
    print(f"Table: {table[0]}")
    
    # Spaltennamen
    cursor.execute(f"PRAGMA table_info({table[0]});")
    columns = cursor.fetchall()
    for column in columns:
        print(f"  Column: {column[1]}")
    
    # Primär- und Fremdschlüssel
    cursor.execute(f"PRAGMA foreign_key_list({table[0]});")
    keys = cursor.fetchall()
    if keys:
        print("  Keys:")
        for key in keys:
            print(f"    Foreign key: {key[3]} references {key[2]}({key[4]})")

# Verbindung schließen
conn.close()
