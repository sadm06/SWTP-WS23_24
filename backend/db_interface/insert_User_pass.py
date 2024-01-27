# Passwort-Hash und zugehörige Informationen 
# in eine SQLite-Datenbanktabelle "User_password" einzufügen.

import sqlite3
from datetime import date


def insert_user_password(pass_hash, user_id, valid_flag, db_path):
    
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        current_date = date.today()

        cursor.execute('''
            INSERT INTO User_password (pass_hash, user_id, date, valid_flag)
            VALUES (?, ?, ?, ?)
        ''', (pass_hash, user_id, current_date, valid_flag))

        connection.commit()
        #print("Eintrag erfolgreich hinzugefügt.")
        return 0

    except sqlite3.Error as error:
        print("Fehler beim Einfügen des Eintrags:", error)
        return -2

    finally:
        if connection:
            connection.close()
