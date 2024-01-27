import sqlite3

def delete_university_by_id(university_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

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
            conn.close()
            #print(f"Kein Datensatz mit university_id {university_id} gefunden.")

    except sqlite3.Error as e:
        print(f"Fehler beim Löschen der Daten: {e}")
