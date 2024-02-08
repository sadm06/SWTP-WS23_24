# Outputs time and date for studyplan_id in table History
import sqlite3

def get_timestamps_and_history_id_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get history_id, datestamp and timestamp based on studyPlan_id
        query = '''
            SELECT history_id, datestamp, timestamp
            FROM History
            WHERE studyPlan_id = ?
        '''
        cursor.execute(query, (studyplan_id,))
        # timestamp und history_id as list
        timestamps_and_history_id = cursor.fetchall()

        conn.close()
        
        return timestamps_and_history_id
    # Error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
