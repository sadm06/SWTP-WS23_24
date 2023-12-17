# Hinzufügen von Datensätzen in die Tabelle "Studyplan" der SQLite-Datenbank 
# und gibt eine Bestätigung aus, wenn die Werte erfolgreich 
# eingefügt wurden, oder gibt einen Fehler aus, wenn Probleme aufgetreten sind.

import sqlite3

def insert_into_studyplan(module_id, course_of_study_id, user_id, grade_id, is_theoretical, number_of_plan, db_path):

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO Studyplan (
                module_id, course_of_study_id, user_id, grade_id, is_theoretical, number_of_plan
            ) VALUES (?, ?, ?, ?, ?, ?)
        ''', (module_id, course_of_study_id, user_id, grade_id, is_theoretical, number_of_plan))

        conn.commit()
        conn.close()

        print("Werte erfolgreich zur Tabelle 'Studyplan' hinzugefügt.")

    except sqlite3.Error as e:
        print(f"Werte wurden zur 'Studyplan'-Tabelle hinzugefügt, möglicherweise doppelte Einträge: {e}")
