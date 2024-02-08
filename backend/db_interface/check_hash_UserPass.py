#The function check_user_password verifies the input of a password for a specific user in the database 
#by hashing the password and comparing it with the hashed password stored 
#in the database. It is a fundamental function for password verification in an SQLite database.

import sqlite3
import hashlib
from datetime import date

def check_user_password(password, user_id, db_path):
    
    
    # Convert the password to bytes before it is hashed
    password_bytes = password.encode('utf-8')
        
    # Create the SHA-256 hash of the password
    hashed_password = hashlib.sha256(password_bytes).hexdigest()
    
    connection = None  #Initialize connection outside the try block
    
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
             # Flag for pass ckeck of password
            return 0
            
        else:
            #print("Kein entsprechender Eintrag gefunden.")
             # Flag for pass ckeck of password
            return -1
             

    except sqlite3.Error as error:
        #print("Fehler beim Vergleichen der Einträge:", error)
        return -2
    # will always be executed, no matter if the try block raises an error or not 
    finally:
        if connection:
            connection.close()
