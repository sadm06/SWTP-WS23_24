import sqlite3

def get_modul_grade_percentage(studyPlan_id,modul_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Eintrag mit der höchsten studyPlan_id mit is_theoretical_plan_flag = 0 für eine bestimmte user_id zu erhalten
         #0 = ist tatsächlicher Plan
        query = '''
            SELECT grade_percentage
            FROM StudyPlan_Module
            WHERE studyplan_id = ? AND module_code = ?
        '''
        cursor.execute(query, (studyPlan_id,modul_code))
        result = cursor.fetchone()

        conn.close()

        return result[0]

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
