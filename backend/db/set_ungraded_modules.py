import sqlite3

db_path = 'Studytrackr.db'

def update_ungraded_flag_by_module_code(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die ungraded_flag zu aktualisieren
        query = '''
            UPDATE Module
            SET ungraded_flag = 1
            WHERE module_code = ?
        '''
        
        # Iteriere über die übergebenen module_codes und aktualisiere die ungraded_flag
        for code in module_code:
            cursor.execute(query, (code,))
        
        # Commit der Änderungen
        conn.commit()

        print("Update erfolgreich durchgeführt.")

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")

    finally:
        # Schließe die Verbindung zur Datenbank
        conn.close()

# Beispielaufruf mit den übergebenen Daten
module_codes_to_update = [
    "SK2017", "SK2037", "SK2032", "SK2007",
    "BA2001", "CS3004", "CS3005", "SK1007", "9000001"
]

# Funktion aufrufen, um die ungraded_flag zu aktualisieren
update_ungraded_flag_by_module_code(module_codes_to_update, db_path)
