# get_module_info.py

import sqlite3
import os

def get_module_info():
    db_path = os.path.join('..', 'db', 'Studytrackr.db')  # Passe den Pfad entsprechend an

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT module_name, ects FROM Module")
        rows = cursor.fetchall()

        value_pairs = []
        print("module_name = ects")
        for row in rows:
            module_name = row[0]
            ects = row[1]
            value_pairs.append([module_name, ects])
            print(f"{module_name} = {ects} ECTS")

        conn.close()
        return value_pairs

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
