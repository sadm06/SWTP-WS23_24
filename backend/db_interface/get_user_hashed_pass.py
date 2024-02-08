# returns pass_hash and valid_flag of the corresponding user_id
import sqlite3

def get_user_password_info(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the matching entries from the User_password table
        query = '''
            SELECT pass_hash, valid_flag
            FROM User_password
            WHERE user_id = ?
            LIMIT 1 
        '''# limit 1 to return only one result

        cursor.execute(query, (user_id,))
        result = cursor.fetchone()

        conn.close()
        # Returns value otherwise none
        return result if result else None
    # error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None