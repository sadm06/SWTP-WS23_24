# Diese Funktion überprüft, ob eine bestimmte email in der Datenbanktabelle vorhanden ist. 
import sqlite3

def check_email_in_user_table(email, db_path):
    try:
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um nach der E-Mail-Adresse zu suchen
        query = "SELECT * FROM User WHERE user_email = ?"
        cursor.execute(query, (email,))

        # Überprüfen, ob die E-Mail-Adresse vorhanden ist
        user_data = cursor.fetchone()  # Gibt die erste passende Zeile zurück

        conn.close()

        if user_data:
            # Die E-Mail-Adresse existiert in der Tabelle
            print(f"Die E-Mail-Adresse '{email}' existiert in der Tabelle") # eingegebene E-Mail in gescheiften Klammern ausgeben
            return 0  #return True
        else:
            # Die E-Mail-Adresse existiert nicht in der Tabelle
            print(f"Die E-Mail-Adresse '{email}' existiert nicht in der Tabelle") # eingegebene E-Mail in gescheiften Klammern ausgeben
            return -1  #return False
        
    except sqlite3.Error as e:
        print(f"Fehler beim Überprüfen der E-Mail-Adresse: {e}")
        return -2  # Bei einem Fehler wird -2 zurückgegeben
