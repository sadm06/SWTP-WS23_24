# gibt die voraussetzten Module eines Moduls aus
import sqlite3

def get_module_requirements(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um Modulanforderungen basierend auf dem Modulcode zu erhalten
        query = '''
            SELECT module_code, module_required
            FROM Module_requirements
            WHERE module_code = ?
        '''
        cursor.execute(query, (module_code,))
        module_requirements = cursor.fetchall()

        if module_requirements:
            return module_requirements
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return False
    finally:
        conn.close()