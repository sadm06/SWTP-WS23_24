import sqlite3

def get_user_id_by_first_name(username, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die user_id basierend auf dem Vornamen zu erhalten
        query = '''
            SELECT user_id
            FROM User
            WHERE username = CAST(? AS CHAR(3))
        '''
        cursor.execute(query, (username,))
        user_id = cursor.fetchone()

        # Wenn ein Datensatz gefunden wurde, gebe die user_id zurück, sonst None
        if user_id:
            return user_id[0]
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
