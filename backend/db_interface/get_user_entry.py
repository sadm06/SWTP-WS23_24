import sqlite3

def get_user_by_id(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Benutzer basierend auf der user_id zu erhalten
        query = '''
            SELECT *
            FROM User
            WHERE user_id = ?
        '''
        cursor.execute(query, (user_id,))
        user_data = cursor.fetchone()

        # Wenn ein Datensatz gefunden wurde, gebe die Benutzerdaten als Liste zurück, sonst None
        if user_data:
            return list(user_data)
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return -1
