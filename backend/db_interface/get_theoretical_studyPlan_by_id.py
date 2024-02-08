# returns the theoretical studyPlan for a given user_id
import sqlite3

def get_actual_studyplan_by_id(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the entry with the highest studyPlan_id with is_theoretical_plan_flag = 0 for a specific user_id
        # 1 = is_theoretical_plan
        query = '''
            SELECT *
            FROM StudyPlan
            WHERE is_theoretical_plan_flag = 1 AND user_id = ? 
            ORDER BY studyPlan_id DESC
            LIMIT 1
        '''
        # Execute the query
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()

        conn.close()

        # dictionary datatype with column names as keys
        columns = [description[0] for description in cursor.description]  # Spaltennamen holen
        return {columns[i]: result[i] for i in range(len(columns))} if result else None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
