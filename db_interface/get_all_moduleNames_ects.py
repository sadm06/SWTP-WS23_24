import sqlite3
import os

# Pfad zur SQLite-Datenbank relativ zum aktuellen Arbeitsverzeichnis des Skripts
db_path = os.path.join('..', 'db', 'Studytrackr.db')  # Passe den Pfad entsprechend an

try:
    # Verbindung zur SQLite-Datenbank herstellen
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # SQL-Abfrage für den Abruf der Spalten 'module_name' und 'ects' aus der Tabelle 'Module'
    cursor.execute("SELECT module_name, ects FROM Module")

    # Abrufen der Ergebnisse in einem zweidimensionalen Array
    rows = cursor.fetchall()

    # Ausgabe der Wertepaare und Speicherung in einem zweidimensionalen Array
    value_pairs = []
    print("module_name = ects")
    for row in rows:
        module_name = row[0]
        ects = row[1]
        value_pairs.append([module_name, ects])  # Wertepaare dem Array hinzufügen
        print(f"{module_name} = {ects} ECTS")

    # Schließe die Verbindung zur Datenbank
    conn.close()

except sqlite3.Error as e:
    print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
