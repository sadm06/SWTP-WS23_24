# löschen eines Datensatzes der Course_of_study tabelle
import sqlite3

def delete_course_by_value(value, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        delete_query = '''
            DELETE FROM Course_of_study
            WHERE course_of_study_id = ?
        '''

        cursor.execute(delete_query, (value,))
        if cursor.rowcount == 0:  # Überprüfen, ob ein Datensatz gelöscht wurde
            print(f"Datensatz mit course_of_study_id {value} existiert nicht und konnte nicht gelöscht werden.")
        else:
            conn.commit()
            print(f"Daten mit course_of_study_id {value} wurden erfolgreich gelöscht.")

        conn.close()

    except sqlite3.Error as e:
        print(f"Fehler beim Löschen der Daten: {e}")
