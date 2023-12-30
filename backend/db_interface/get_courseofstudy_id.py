import sqlite3

def get_course_id_by_name(name, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Abfrage um die course_of_study_id basierend auf dem Namen zu erhalten
        query = "SELECT course_of_study_id FROM Course_of_study WHERE name = ?"
        cursor.execute(query, (name,))
        
        # Kurs-ID erhalten
        course_id = cursor.fetchone()

        conn.close()

        if course_id:
            # Rückgabe der Studiengangs-ID, wenn gefunden
            return course_id[0]
        else:
            # Falls der Kursname nicht gefunden wurde
            return -1

    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Kurs-ID: {e}")
        return None
