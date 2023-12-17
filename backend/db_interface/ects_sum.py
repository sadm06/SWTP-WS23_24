#  Methode, um die Gesamtzahl der ECTS-Punkte für zwei spezifische Module aus der 
#  SQLite-Datenbank abzurufen

import sqlite3

def get_ects_sum(module_code_entry1, module_code_entry2, db_path):
    #db_path = os.path.join('..', 'db', 'Studytrackr.db')  # Pfad zur SQLite-Datenbank
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT module_name, ects FROM Module WHERE moduleCode = ? OR moduleCode = ?", (module_code_entry1, module_code_entry2))
        rows = cursor.fetchall()

        total_ects = 0
        for row in rows:
            total_ects += row[1]

        conn.close()
        return total_ects

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
