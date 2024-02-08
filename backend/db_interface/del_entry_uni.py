# Deletes an entry in the University table using the university_id
import sqlite3

def delete_university_by_id(university_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # SQL query to find and delete entry with the university_id
        delete_query = '''
            DELETE FROM University
            WHERE university_id = ?
        '''

        cursor.execute(delete_query, (university_id,))
        if cursor.rowcount > 0:
            conn.commit()
            conn.close()
            #print(f"Daten mit university_id {university_id} wurden erfolgreich gelöscht.")
        else:
            # error message if entry not found
            conn.close()
            #print(f"Kein Datensatz mit university_id {university_id} gefunden.")
    # Error message if deletion failed
    except sqlite3.Error as e:
        print(f"Fehler beim Löschen der Daten: {e}")
