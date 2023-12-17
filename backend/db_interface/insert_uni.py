import sqlite3

def insert_university(university_data, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        insert_query = '''
            INSERT INTO University (
                course_of_study_id, land, university_type, address, name
            ) VALUES (?, ?, ?, ?, ?)
        '''

        cursor.executemany(insert_query, university_data)

        conn.commit()
        conn.close()
        
        print("Daten erfolgreich in die Tabelle 'University' eingefügt.")

    except sqlite3.Error as e:
        print(f"Fehler beim Einfügen der Daten: {e}")
