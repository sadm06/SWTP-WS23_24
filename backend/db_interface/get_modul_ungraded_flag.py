# Gibt die ungraded_flag-Wert eines Moduls aus
import sqlite3

def get_ungraded_flag_by_module_code(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den ungraded_flag-Wert basierend auf dem module_code zu erhalten
        query = '''
            SELECT ungraded_flag FROM Module WHERE module_code = ?
        '''
        cursor.execute(query, (module_code,))
        ungraded_flag = cursor.fetchone()

        conn.close()

        if ungraded_flag:
            return ungraded_flag[0]  # Wert der Spalte ungraded_flag
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
