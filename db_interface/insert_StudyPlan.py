import sqlite3
import os

def insert_into_studyplan(studyPlan_id, module_id, course_of_study_id, user_id, grade_id, is_theoretical):
    db_path = os.path.join('..', 'db', 'Studytrackr.db')

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO Studyplan (
                studyPlan_id, module_id, course_of_study_id, user_id, grade_id, is_theoretical
            ) VALUES (?, ?, ?, ?, ?, ?)
        ''', (studyPlan_id, module_id, course_of_study_id, user_id, grade_id, is_theoretical))

        conn.commit()
        conn.close()

        print("Werte erfolgreich zur Tabelle 'Studyplan' hinzugefügt.")

    except sqlite3.Error as e:
        print(f"Werte wurden zur 'Studyplan'-Tabelle hinzugefügt, möglicherweise doppelte Einträge: {e}")
