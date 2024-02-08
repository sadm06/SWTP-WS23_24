# returns course_of_study_id of the corresponding studio course name
import sqlite3

def get_course_id_by_name(name, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Query to get the course_of_study_id based on the name
        query = "SELECT course_of_study_id FROM Course_of_study WHERE name = ?"
        cursor.execute(query, (name,))
        
        # course_id obtained
        course_id = cursor.fetchone()

        conn.close()

        if course_id:
            # return of the course_of_study_id, if found
            return course_id[0]
        else:
            # if the course name was not found
            return -1
    # Error handling if retrieval fails
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Kurs-ID: {e}")
        return None
