# Allows access to information on modules 
# based on the last name of a professor in the database

import sqlite3

def get_module_info_by_prof_surname(prof_surname, db_path):
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # SQL query to get the entry where profSurname = prof_surname
        cursor.execute("""
            SELECT module_name, module_code, profTitle || ' ' || profForename || ' ' || profSurname 
            FROM Module 
            WHERE profSurname = ?
        """, (prof_surname,))

        rows = cursor.fetchall()
        module_info = {}
        # Create a dictionary with module_name as key and (module_code, professor_name) as value
        for row in rows:
            module_name = row[0]
            module_code = row[1]
            professor_name = row[2]
            module_info.setdefault(module_name, []).append((module_code, professor_name))

        conn.close()
        return module_info
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return {}
