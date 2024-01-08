# Fragt ab ob die eigeneben course_of_study_id ein bachelor Kurs ist
import sqlite3

def get_bachelor_flag(course_of_study_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Wert von is_bachelor basierend auf course_of_study_id zu erhalten
        query = '''
            SELECT bachelor_flag
            FROM Course_of_Study
            WHERE course_of_study_id = ?
        '''
        cursor.execute(query, (course_of_study_id,))
        result = cursor.fetchone()

        if result:
            # Wenn is_bachelor 1 ist, gib 1 zurück, sonst 0
            return 1 if result[0] else 0
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
