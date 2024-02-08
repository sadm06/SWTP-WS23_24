# Deletes specific entry in the User table based on the user_id. 
import sqlite3

def delete_from_user(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check whether the entry exists before deleting it
        cursor.execute("SELECT * FROM User WHERE user_id = ?", (user_id,))
        existing_entry = cursor.fetchone()

        if existing_entry:
            cursor.execute("DELETE FROM User WHERE user_id = ?", (user_id,))
            conn.commit()
            conn.close()
            #print(f"Eintrag mit user_id '{user_id}' wurde erfolgreich gelöscht.")
        else:
            # Error handling if entry not found
            conn.close()
            raise ValueError(f"Eintrag mit user_id '{user_id}' existiert nicht.")
    # Error handling if deletion fails
    except sqlite3.Error as e:
        print(f"Fehler beim Löschen des Eintrags in der 'User'-Tabelle: {e}")
