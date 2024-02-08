# returns the grade percentage for a specific module and studyPlan_id
import sqlite3

def get_grade_percentage_by_module_and_studyplan(module_code, studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the grade percentage for a specific module and studyPlan_id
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
    # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
