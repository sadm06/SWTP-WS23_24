# Dieser Code ermöglicht es, die Eingabe eines Passworts für einen bestimmten Benutzer in der Datenbank zu überprüfen, 
# indem es das Passwort hashet und mit dem in der Datenbank gespeicherten gehashten Passwort vergleicht. 
# Es handelt sich um eine grundlegende Funktion zur Überprüfung von Passwörtern in einer SQLite-Datenbank.

import sqlite3
import os
import hashlib
from datetime import date

# actual sys-directory
basedir = os.getcwd()

# db path
#db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

def check_user_password(password, user_id, db_path):
    
    #get hash of pass
    # Konvertiere das Passwort in Bytes, bevor es gehasht wird
    password_bytes = password.encode('utf-8')
        
    # Erstelle den SHA-256-Hash des Passworts
    hashed_password = hashlib.sha256(password_bytes).hexdigest()
    
    connection = None  # Initialisiere connection außerhalb des try-Blocks
    
    try:
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        cursor.execute('''
            SELECT pass_hash, user_id
            FROM User_password
            WHERE pass_hash = ? AND user_id = ?
        ''', (hashed_password, user_id))  

        rows = cursor.fetchall()

        if rows:
            print("Eintrag gefunden.")
            # Hier kann noch eine Flag für pass ckeck of Passwort eingefügt werden
        else:
            print("Kein entsprechender Eintrag gefunden.")
               # Hier kann noch eine Flag für faild ckeck of Passwort eingefügt werden

    except sqlite3.Error as error:
        print("Fehler beim Vergleichen der Einträge:", error)
     
    finally:
        if connection:
            connection.close()
