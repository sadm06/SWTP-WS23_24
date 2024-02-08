# returns the sws of the corresponding module_code
import sqlite3

def get_sws(module_code, db_path):
    try:
        # establishing the connection to the database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # sql query to get the sws based on the module_code
        query = "SELECT sws FROM Module WHERE module_code = ?"

         # query execution
        cursor.execute(query, (module_code,))
        result = cursor.fetchone()  

        # closing the connection
        conn.close()
        # returns value otherwise none
        if result:
            return result[0]
        else:
            return None
     # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Error accessing the SQLite database: {e}")
        return None 
