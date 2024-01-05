# gibt alle Modulenamen aus
import sqlite3

# Verbindung zur SQLite-Datenbank herstellen 
conn = sqlite3.connect('Studytrackr.db') 
cursor = conn.cursor()

# SQL-Abfrage für den Abruf der Namen aus der Tabelle Module
cursor.execute('SELECT module_name FROM Module')

# Alle Namen aus der Tabelle Module abrufen
names = cursor.fetchall()

# Namen auf der Konsole ausgeben
for name in names:
    print(name[0])  # Hier wird der erste (und einzige) Eintrag des Tupels ausgegeben

# Verbindung zur Datenbank schließen
conn.close()
