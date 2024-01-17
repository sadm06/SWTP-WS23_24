import sqlite3

def get_sws(module_code, db_path):

    # Verbindung zur Datenbank herstellen
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # SQL-Abfrage, um den Eintrag in der Spalte 'sws' basierend auf dem 'module_code' zu erhalten
    query = "SELECT sws FROM Module WHERE module_code = ?"

    # Ausführung der Abfrage
    cursor.execute(query, (module_code,))
    result = cursor.fetchone()  

    # Verbindung schließen
    conn.close()

    if result:
        return result[0]
    else:
        return None
