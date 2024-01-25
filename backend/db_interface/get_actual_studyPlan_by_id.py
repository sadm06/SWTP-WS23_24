import sqlite3

def get_actual_studyplan_by_id(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Eintrag mit der höchsten studyPlan_id mit is_theoretical_plan_flag = 0 für eine bestimmte user_id zu erhalten
         #0 = ist tatsächlicher Plan
        query = '''
            SELECT *
            FROM StudyPlan
            WHERE is_theoretical_plan_flag = 0 AND user_id = ?
            ORDER BY studyPlan_id DESC
            LIMIT 1
        '''
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()

        conn.close()

        columns = [description[0] for description in cursor.description]  # Spaltennamen holen
        return {columns[i]: result[i] for i in range(len(columns))} if result else None

    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
