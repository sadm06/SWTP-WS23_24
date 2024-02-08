# returns user_id of the corresponding username
import sqlite3

def get_user_id_by_first_name(username, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the user_id based on the first name
        query = '''
            SELECT user_id
            FROM User
            WHERE username = CAST(? AS CHAR(3))
        '''
        cursor.execute(query, (username,))
        user_id = cursor.fetchone()

        # if a user_id was found, return it, otherwise return None
        if user_id:
            return user_id[0]
        else:
            return None
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
