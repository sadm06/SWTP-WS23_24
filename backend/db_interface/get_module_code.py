# Gibt den module_code eines Moduls aus
import sqlite3

def get_module_code_by_name(module_name, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den module_code basierend auf dem module_name zu erhalten
        query = "SELECT module_code FROM Module WHERE module_name = ?"
        cursor.execute(query, (module_name,))

        # Ergebnis abrufen
        result = cursor.fetchone()

        conn.close()

        if result:
            # Der module_code für den module_name wurde gefunden
            return result[0]
        else:
            # Der module_name wurde nicht gefunden
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen des module_code: {e}")
        return None
