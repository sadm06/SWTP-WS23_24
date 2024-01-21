import sqlite3

def get_course_name(course_of_study_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Abfrage um die course_of_study_id basierend auf dem Namen zu erhalten
        query = "SELECT name FROM Course_of_study WHERE course_of_study_id = ?"
        cursor.execute(query, (course_of_study_id,))
        
        # Kurs-ID erhalten
        course_of_study = cursor.fetchone()

        conn.close()

        if course_of_study:
            # Rückgabe der Studiengangs-ID, wenn gefunden
            return course_of_study[0]
        else:
            # Falls der Kursname nicht gefunden wurde
            return -1

    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Kurs-ID: {e}")
        return None