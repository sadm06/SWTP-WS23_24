import sqlite3

def find_courses_with_degree(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Abfrage um Einträge mit dem gesuchten Abschlussgrad zu erhalten
        query = "SELECT name FROM Course_of_study WHERE name LIKE ?"
        cursor.execute(query, ('%(B.Sc.)%',))  # Suche nach "(B.Sc.)" in allen Einträgen

        # Alle passenden Einträge für die Spalte 'name' erhalten
        matching_names = cursor.fetchall()

        conn.close()

        return matching_names

    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Kurse mit dem Abschlussgrad '(B.Sc.)': {e}")
        return None
