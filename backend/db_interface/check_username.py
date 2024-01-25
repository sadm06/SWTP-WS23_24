# Diese Funktion überprüft, ob ein bestimmter Benutzername in der Datenbanktabelle vorhanden ist. 
import sqlite3

def check_username_in_user_table(username, db_path):
    try:
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um nach dem Username zu suchen
        query = "SELECT * FROM User WHERE username = ?"
        cursor.execute(query, (username,))

        # Überprüfen, ob der Username vorhanden ist
        user_data = cursor.fetchone()  

        conn.close()

        if user_data:
            # Der Username existiert in der Tabelle
            #print(f"Der Username '{username}' existiert in der Tabelle") 
            return 0  # Rückgabe, dass der Username gefunden wurde
        else:
            # Der Username existiert nicht in der Tabelle
            #print(f"Der Username '{username}' existiert nicht in der Tabelle") 
            return -1  # Rückgabe, dass der Username nicht gefunden wurde
        
    except sqlite3.Error as e:
        #print(f"Fehler beim Überprüfen des Usernames: {e}")
        return -2  # Bei einem Fehler wird -2 zurückgegeben
