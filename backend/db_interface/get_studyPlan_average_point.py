# Function to get the average_point and average_percentage based on the studyplan_id
import sqlite3


def get_average_point_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the average point and average percentage based on the studyplan_id
        query = '''
            SELECT average_point, average_percentage
            FROM StudyPlan
            WHERE studyplan_id = ?
        '''
        
        # execute the query
        cursor.execute(query, (studyplan_id,))
        result = cursor.fetchone()

        # close the connection
        conn.close()

        # If a data set was found, return average_point and average_percentage as a tuple, otherwise None
        if result:
            return result
        else:
            return None
    # Error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
