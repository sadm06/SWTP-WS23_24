# Die Funktion check_user_password überprüft die Eingabe eines Passworts für einen bestimmten Benutzer in der Datenbank, 
# indem es das Passwort hashet und mit dem in der Datenbank gespeicherten gehashten Passwort vergleicht. 
# Es handelt sich um eine grundlegende Funktion zur Überprüfung von Passwörtern in einer SQLite-Datenbank.

import sqlite3
import hashlib
from datetime import date

def check_user_password(password, user_id, db_path):
    
    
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
            #print("Eintrag gefunden.")
             #Flag für pass ckeck of Passwort
            return 0
            
        else:
            #print("Kein entsprechender Eintrag gefunden.")
             #Flag für pass ckeck of Passwort
            return -1
             

    except sqlite3.Error as error:
        #print("Fehler beim Vergleichen der Einträge:", error)
        return -2
     
    finally:
        if connection:
            connection.close()
