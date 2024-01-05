# Zugriff auf den Namen des Moduls und die Namen der Professoren, 
# die dieses Modul unterrichten, basierend auf dem übergebenen Modulcode. 
import sqlite3

def get_module_info(module_code_entry, db_path):
   
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT module_name, profTitle || ' ' || profForename || ' ' || profSurname 
            FROM Module 
            WHERE module_code = ?
        """, (module_code_entry,))

        rows = cursor.fetchall()
        module_info = {}
        for row in rows:
            module_name = row[0]
            professor_name = row[1]
            module_info.setdefault(module_name, []).append(professor_name)

        conn.close()
        return module_info

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return {}
