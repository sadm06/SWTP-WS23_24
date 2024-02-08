# Password hash and associated information 
# into a SQLite database table User_password

import sqlite3
from datetime import date

def insert_user_password(pass_hash, user_id, valid_flag, db_path):
    # inserts new entrys in the User_password table
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()
        # date is set to today
        current_date = date.today()
        # sql query to insert data into the User_password table
        cursor.execute('''
            INSERT INTO User_password (pass_hash, user_id, date, valid_flag)
            VALUES (?, ?, ?, ?)
        ''', (pass_hash, user_id, current_date, valid_flag))

        connection.commit()
        #print("Eintrag erfolgreich hinzugefügt.")
        # returns 0 if successful
        return 0
    # error handling if database connection fails
    except sqlite3.Error as error:
        print("Fehler beim Einfügen des Eintrags:", error)
        return -2
    # will always be executed, no matter if the try block raises an error or not
    finally:
        if connection:
            connection.close()