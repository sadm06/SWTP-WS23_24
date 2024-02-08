# This function checks whether a specific user name exists in the database table.
import sqlite3

def check_username_in_user_table(username, db_path):
    try:
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to search for the username
        query = "SELECT * FROM User WHERE username = ?"
        cursor.execute(query, (username,))

        # Check whether the user name exists
        user_data = cursor.fetchone()  

        conn.close()

        if user_data:
            # The user name exists in the table
            #print(f"Der Username '{username}' existiert in der Tabelle") 
            return 0  # Return that the user name was found
        else:
            # The user name does not exist in the table
            #print(f"Der Username '{username}' existiert nicht in der Tabelle") 
            return -1  # Return that the user name was not found

    # error handling if database connection fails    
    except sqlite3.Error as e:
        #print(f"Fehler beim Überprüfen des Usernames: {e}")
        return -2  # In the event of an error, -2 is returned