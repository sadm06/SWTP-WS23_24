import sqlite3

def get_user_password_info(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die passenden Einträge aus der Tabelle User_password zu erhalten
        query = '''
            SELECT pass_hash, valid_flag
            FROM User_password
            WHERE user_id = ?
            LIMIT 1
        '''
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()

        conn.close()

        return result if result else None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
