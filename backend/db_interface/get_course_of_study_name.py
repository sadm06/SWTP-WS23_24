# Returns the corresponding course name for a passed course_of_study_id
import sqlite3

def get_course_name(course_of_study_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Query to get names based on the course_of_study_id
        query = "SELECT name FROM Course_of_study WHERE course_of_study_id = ?"
        cursor.execute(query, (course_of_study_id,))
        
        # Course name obtained
        course_of_study = cursor.fetchone()

        conn.close()

        if course_of_study:
            # Return of the study program ID, if found
            return course_of_study[0]
        else:
            # Error handling if the course name was not found
            return -1
    # Error handling if call failed
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Kurs-ID: {e}")
        return None