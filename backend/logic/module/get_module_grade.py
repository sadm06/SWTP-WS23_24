import sqlite3

def get_modul_grade_percentage(studyPlan_id,modul_code, db_path):
    try:
        # Establish a connection to the SQLite database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to retrieve the grade percentage for a specific module in a study plan
        query = '''
            SELECT grade_percentage
            FROM StudyPlan_Module
            WHERE studyplan_id = ? AND module_code = ?
        '''
        
        # Execute the query with placeholders for studyPlan_id and modul_code
        cursor.execute(query, (studyPlan_id,modul_code))
        # Fetch the result (grade_percentage) from the executed query
        result = cursor.fetchone()

        # Close the database connection
        conn.close()

        # Return the retrieved grade percentage
        return result[0]

    except sqlite3.Error as e:
        # Handle any potential errors during database access
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
