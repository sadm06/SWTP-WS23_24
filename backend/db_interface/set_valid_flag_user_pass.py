# update valid flag for user password
import sqlite3

def update_user_password_info(user_id, valid_flag, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check whether there is an entry for the given user_id
        cursor.execute('''
            SELECT pass_hash, valid_flag
            FROM User_password
            WHERE user_id = ?
            LIMIT 1
        ''', (user_id,))
        existing_entry = cursor.fetchone()

        if existing_entry:
            # Entry found, update the valid_flag
            cursor.execute('''
                UPDATE User_password
                SET valid_flag = ?
                WHERE user_id = ?
            ''', (valid_flag, user_id))

            # Commit the changes
            conn.commit()

            #print("Validierungsflag erfolgreich aktualisiert.")
            # if successful return 0
            return 0
        else:
            #print("Kein Eintrag für die gegebene user_id gefunden.")
            # if not successful return 1
            return 1

        conn.close()
    # Error handling if connection to database fails
    except sqlite3.Error as e:
        return 2
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")