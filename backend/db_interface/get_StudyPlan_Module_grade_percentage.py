# gibt den Notenprozentsatz für ein bestimmtes Modul und studyPlan_id aus
import sqlite3

def get_grade_percentage_by_module_and_studyplan(module_code, studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Notenprozentsatz für ein bestimmtes Modul und studyPlan_id zu erhalten
        query = '''
            SELECT grade_percentage
            FROM StudyPlan_Module
            WHERE module_code = ?
            AND studyPlan_id = ?
            LIMIT 1
        '''
        cursor.execute(query, (module_code, studyplan_id))
        result = cursor.fetchone()

        conn.close()

        return result[0] if result else None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
