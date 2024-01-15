import sqlite3
from datetime import date

def insert_into_studyplan_module(studyplan_id, module_code, grade_point, grade_percentage, pass_flag, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Überprüfe, ob bereits ein Eintrag mit der angegebenen studyPlan_id und module_code existiert
        cursor.execute('''
            SELECT COUNT(*) 
            FROM StudyPlan_Module 
            WHERE studyplan_id = ? AND module_code = ?
        ''', (studyplan_id, module_code))
        entry_count = cursor.fetchone()[0]

        if entry_count > 0:
            # Eintrag mit der studyPlan_id und module_code existiert, aktualisiere den Eintrag
            cursor.execute('''
                UPDATE StudyPlan_Module
                SET grade_point = ?, grade_percentage = ?, pass_flag = ?, date = ?
                WHERE studyplan_id = ? AND module_code = ?
            ''', (grade_point, grade_percentage, pass_flag, date.today(), studyplan_id, module_code))
        else:
            # Eintrag mit der studyPlan_id und module_code existiert nicht, füge einen neuen Eintrag hinzu
            cursor.execute('''
                INSERT INTO StudyPlan_Module (
                    studyplan_id, module_code, grade_point, grade_percentage, pass_flag, date
                ) VALUES (?, ?, ?, ?, ?, ?)
            ''', (studyplan_id, module_code, grade_point, grade_percentage, pass_flag, date.today()))

        conn.commit()
        conn.close()

        return True  # Erfolgsmeldung

    except sqlite3.Error as e:
        print(f"Fehler beim Hinzufügen/Aktualisieren des Eintrags für Modul {module_code}: {e}")
        return False  # Fehlerbehandlung
