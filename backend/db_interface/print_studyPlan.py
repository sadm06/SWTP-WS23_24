# prints all studyplan entries with passed studyplan_id
import sqlite3

def get_studyplan_by_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # sql query to retrieve the information for a specific studyPlan_id
        query = '''
            SELECT *
            FROM StudyPlan
            WHERE studyPlan_id = ?
        '''
        # execute the query
        cursor.execute(query, (studyplan_id,))
        # fetch the result and store it in a list
        result = cursor.fetchone()

        conn.close()
        # return the list of results otherwise none
        return list(result) if result else None  
    # error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
