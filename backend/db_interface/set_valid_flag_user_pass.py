import sqlite3

def update_user_password_info(user_id, valid_flag, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Überprüfe, ob es einen Eintrag für die gegebene user_id gibt
        cursor.execute('''
            SELECT pass_hash, valid_flag
            FROM User_password
            WHERE user_id = ?
            LIMIT 1
        ''', (user_id,))
        existing_entry = cursor.fetchone()

        if existing_entry:
            # Eintrag gefunden, aktualisiere die valid_flag
            cursor.execute('''
                UPDATE User_password
                SET valid_flag = ?
                WHERE user_id = ?
            ''', (valid_flag, user_id))

            # Commite die Änderungen
            conn.commit()

            #print("Validierungsflag erfolgreich aktualisiert.")
            return 0
        else:
            #print("Kein Eintrag für die gegebene user_id gefunden.")
            return 1

        conn.close()

    except sqlite3.Error as e:
        return 2
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")