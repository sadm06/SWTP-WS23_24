# print all courses with degree B.Sc.
import sqlite3

def find_courses_with_degree(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Query to get entries with the degree B.Sc.
        query = "SELECT name FROM Course_of_study WHERE name LIKE ?"
        cursor.execute(query, ('%(B.Sc.%',))  

        # Get all matching entries for the name column
        matching_names = cursor.fetchall()

        conn.close()
        
        return matching_names
    # error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Kurse mit dem Abschlussgrad '(B.Sc.)': {e}")
        return None
