# Gibt alle Einträge aus der Tabelle User aus
import sqlite3

# Verbindung zur Datenbank herstellen
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()

# SQL-Abfrage, um Einträge aus der Tabelle User abzurufen
query = 'SELECT * FROM User'

# Ausführen der Abfrage und Ausgabe der Ergebnisse mit Spaltennamen
cursor.execute(query)
rows = cursor.fetchall()

# Spaltennamen extrahieren
columns = [description[0] for description in cursor.description]

# Ausgabe der Spaltennamen
print(", ".join(columns))

# Ausgabe der Einträge
for row in rows:
    print(row)

# Verbindung schließen
conn.close()
