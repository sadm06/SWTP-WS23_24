# returns the average percentage for studyplan_id found
import sqlite3

def get_average_percentage_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the value of the average_percentage column for a specific studyPlan_id
        query = '''
            SELECT average_percentage
            FROM StudyPlan
            WHERE studyPlan_id = ?
        '''
        cursor.execute(query, (studyplan_id,))
        result = cursor.fetchone()

        conn.close()
        # Returns value otherwise none
        return result[0] if result else None
    # Error handling if database connection fails
    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
