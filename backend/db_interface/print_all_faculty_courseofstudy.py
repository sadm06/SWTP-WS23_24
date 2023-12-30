import sqlite3

def find_all_course_names(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Abfrage, um alle Einträge aus der Spalte 'name' zu erhalten
        query = "SELECT name FROM Course_of_study"
        cursor.execute(query)

        # Alle Einträge aus der Spalte 'name' erhalten
        all_course_names = cursor.fetchall()

        conn.close()

        return all_course_names

    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen aller Kursnamen: {e}")
        return None
