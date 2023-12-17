# Ermöglicht einen einfachen Zugriff auf die Liste aller Tabellennamen 
# in der SQLite-Datenbank. 
import sqlite3

def print_tables(db_path):
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Führe hier deine SQL-Abfragen aus oder arbeite mit der Datenbank

        # Tabellen anzeigen lassen
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        tables_list = [table[0] for table in tables]

        # Schließe die Verbindung zur Datenbank
        conn.close()

        return tables_list

    except sqlite3.Error as e:
        return f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}"
