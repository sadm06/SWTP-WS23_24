# Fügt Daten als Einträge in die Tabelle StudyPlan_Module ein
import sqlite3
from datetime import date

def insert_into_studyplan_module(studyplan_id, module_code, grade_point, grade_percentage, pass_flag, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO StudyPlan_Module (
                studyplan_id, module_code, grade_point, grade_percentage, pass_flag, date
            ) VALUES (?, ?, ?, ?, ?, ?)
        ''', (studyplan_id, module_code, grade_point, grade_percentage, pass_flag, date.today()))

        conn.commit()
        conn.close()

        return True  # Erfolgsmeldung

    except sqlite3.Error as e:
        print(f"Fehler beim Hinzufügen des Eintrags für Modul {module_code}: {e}")
        return False  # Fehlerbehandlung
