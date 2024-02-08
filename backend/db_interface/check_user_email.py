# This function checks whether a specific email exists in the database table.
import sqlite3

def check_email_in_user_table(email, db_path):
    try:
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to search for the e-mail address
        query = "SELECT * FROM User WHERE user_email = ?"
        cursor.execute(query, (email,))

        # Check whether the e-mail address exists
        user_data = cursor.fetchone()  # Returns the first matching line
        conn.close()

        if user_data:
            # The e-mail address exists in the table
            #print(f"Die E-Mail-Adresse '{email}' existiert in der Tabelle") 
            return 0  #return True
        else:
            # The e-mail address does not exist in the table
            #print(f"Die E-Mail-Adresse '{email}' existiert nicht in der Tabelle") 
            return -1  #return False
    
    # Error handling if database connection fails    
    except sqlite3.Error as e:
        #print(f"Fehler beim Überprüfen der E-Mail-Adresse: {e}")
        return -2  # In the event of an error, -2 is returned
