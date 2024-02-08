# Function to output the actual StudyPlan of a user using user_id from the StudyPlan table
import sqlite3

def get_actual_studyplan_by_id(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the entry with the highest studyPlan_id with is_theoretical_plan_flag = 0 for a given user_id
        # 0 = is actual plan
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
        # Get column names as Dictionary keys
        columns = [description[0] for description in cursor.description]  
        return {columns[i]: result[i] for i in range(len(columns))} if result else None
    # Error handling if connection to database fails
    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
