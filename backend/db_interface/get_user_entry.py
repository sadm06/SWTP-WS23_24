# returns user data based on user_id
import sqlite3

def get_user_by_id(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the user based on the user_id
        query = '''
            SELECT *
            FROM User
            WHERE user_id = ?
        '''
        cursor.execute(query, (user_id,))
        user_data = cursor.fetchone()

        # If a data record was found, return the user data as a list, otherwise None
        if user_data:
            return list(user_data)
        else:
            return None
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return -1
