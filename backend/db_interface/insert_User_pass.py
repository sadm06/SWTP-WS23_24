import sqlite3
import os
from datetime import date

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'backend', 'db', 'Studytrackr.db'))


def insert_user_password(pass_hash, user_id, valid_flag):
    connection = None  # Initialisiere connection 
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        current_date = date.today()

        cursor.execute('''
            INSERT INTO User_password (pass_hash, user_id, date, valid_flag)
            VALUES (?, ?, ?, ?)
        ''', (pass_hash, user_id, current_date, valid_flag))

        connection.commit()
        print("Eintrag erfolgreich hinzugefügt.")

    except sqlite3.Error as error:
        print("Fehler beim Einfügen des Eintrags:", error)

    finally:
        if connection:
            connection.close()
