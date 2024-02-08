# insert into StudyPlan_Module with studyplan_id, module_code, grade_point, grade_percentage, pass_flag
import sqlite3
from datetime import date

def insert_into_studyplan_module(studyplan_id, module_code, grade_point, grade_percentage, pass_flag, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check whether an entry with the specified studyPlan_id and module_code already exists
        cursor.execute('''
            SELECT COUNT(*) 
            FROM StudyPlan_Module 
            WHERE studyplan_id = ? AND module_code = ?
        ''', (studyplan_id, module_code))
        entry_count = cursor.fetchone()[0]

        if entry_count > 0:
            # entry with the studyPlan_id and module_code exists, update the entry
            cursor.execute('''
                UPDATE StudyPlan_Module
                SET grade_point = ?, grade_percentage = ?, pass_flag = ?, date = ?
                WHERE studyplan_id = ? AND module_code = ?
            ''', (grade_point, grade_percentage, pass_flag, date.today(), studyplan_id, module_code))
        else:
            # entry with the studyPlan_id and module_code does not exist, add a new entry
            cursor.execute('''
                INSERT INTO StudyPlan_Module (
                    studyplan_id, module_code, grade_point, grade_percentage, pass_flag, date
                ) VALUES (?, ?, ?, ?, ?, ?)
            ''', (studyplan_id, module_code, grade_point, grade_percentage, pass_flag, date.today()))

        conn.commit()
        conn.close()

        return True  # signals success
    # error handling if connection to the database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Hinzufügen/Aktualisieren des Eintrags für Modul {module_code}: {e}")
        return False  #
