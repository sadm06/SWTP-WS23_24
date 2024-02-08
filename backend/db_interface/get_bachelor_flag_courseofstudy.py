# Queries whether the own course_of_study_id is a bachelor course
import sqlite3

def get_bachelor_flag(course_of_study_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the value of is_bachelor based on course_of_study_id
        query = '''
            SELECT bachelor_flag
            FROM Course_of_Study
            WHERE course_of_study_id = ?
        '''
        cursor.execute(query, (course_of_study_id,))
        result = cursor.fetchone()

        if result:
            # If is_bachelor is 1, return 1, otherwise 0
            return 1 if result[0] else 0
        else:
            return None
    # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
