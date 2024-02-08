# print all courses of faculty
import sqlite3

def find_all_course_names(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # sql query to get all course names
        query = "SELECT name FROM Course_of_study"
        cursor.execute(query)

        # list of all course names
        all_course_names = cursor.fetchall()

        conn.close()

        return all_course_names
    # error handling if database connection fails 
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen aller Kursnamen: {e}")
        return None
