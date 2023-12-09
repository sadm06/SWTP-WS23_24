import sqlite3
import os

# Pfad zur SQLite-Datenbank relativ zum aktuellen Arbeitsverzeichnis des Skripts
db_path = os.path.join('..', 'db', 'Studytrackr.db') 

try:
    # Verbindung zur SQLite-Datenbank herstellen
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Führe hier deine SQL-Abfragen aus oder arbeite mit der Datenbank

    # Beispiel: Eine Tabelle anzeigen lassen
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tabellen in der Datenbank:")
    for table in tables:
        print(table[0])

    # Schließe die Verbindung zur Datenbank
    conn.close()

except sqlite3.Error as e:
    print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
