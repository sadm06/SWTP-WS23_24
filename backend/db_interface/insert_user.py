import sqlite3

def insert_users(user_data, db_path):
    try:
        # Verbindung zur Datenbank herstellen
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-INSERT-Anweisung für die Tabelle User
        insert_query = '''
            INSERT INTO User (
                course_of_study_id,
                name, first_name, gender, bachelor_flag,
                username, user_email, role_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        '''

        # Daten einfügen
        cursor.executemany(insert_query, user_data)

        # Änderungen bestätigen und Verbindung schließen
        conn.commit()
        conn.close()
        
        #print("Daten erfolgreich eingefügt.")
        return 0

    except sqlite3.Error as e:
        print(f"Fehler beim Einfügen der Daten: {e}")
        return -2
