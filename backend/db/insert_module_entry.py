import sqlite3

db_path = 'Studytrackr.db'

def insert_new_module_entry(data, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Erstelle die SQL-Abfrage für das Einfügen eines neuen Eintrags
        query = '''
            INSERT INTO Module (module_code, ss_flag, ws_flag, ungraded_flag, ects, sws, module_name, date, profForename, profSurname, profTitle)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''

        # Führe die SQL-Abfrage aus und übergebe die Daten
        cursor.execute(query, data)

        # Commit der Änderungen
        conn.commit()

        print("Neuer Eintrag erfolgreich erstellt.")

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")

    finally:
        # Schließe die Verbindung zur Datenbank
        conn.close()

# Modul ist nicht im Json import gespeichert
module_data_to_insert = ('9000001', 1, 1, 0, 3, 2, 'Reflexionsgespräch', '2024-01-13', 'Verschiedene', 'Verschiedene', 'Verschiedene')

# Funktion aufrufen, um einen neuen Eintrag zu erstellen
insert_new_module_entry(module_data_to_insert, db_path)
