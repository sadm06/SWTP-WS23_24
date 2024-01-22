# gibt die voraussetzten Module eines Moduls aus
import sqlite3

def get_module_requirements(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um Modulanforderungen basierend auf dem Modulcode zu erhalten
        query = '''
            SELECT module_code
            FROM Module_requirements
            WHERE module_required = ?
        '''
        cursor.execute(query, (module_code,))
        module_requirements = cursor.fetchall()
        liste = []
        if module_requirements:
            for module in module_requirements:
                liste.append(module[0])
            return liste
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return False
    finally:
        conn.close()
