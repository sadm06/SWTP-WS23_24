# return studyPlan_id of user_id
import sqlite3

def get_studyplan_by_userId_and_flag(user_id, is_theoretical, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the entry with the matching is_theoretical_plan_flag for a specific user_id 
        query = '''
            SELECT studyPlan_id
            FROM StudyPlan
            WHERE user_id = ?
            AND is_theoretical_plan_flag = ?
            LIMIT 1
        '''
        cursor.execute(query, (user_id, is_theoretical))
        result = cursor.fetchone()

        conn.close()
        # Returns value otherwise none
        return result[0] if result else None
    # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
