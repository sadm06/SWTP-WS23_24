# Outputs ects for a module
import sqlite3

def get_ects(module_code, db_path):

    # Connecting to the database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # SQL query to get the entry in the ects column based on the module_code
    query = "SELECT ects FROM Module WHERE module_code = ?"

    # Execution of the query
    cursor.execute(query, (module_code,))
    result = cursor.fetchone()  

    # closing the connection
    conn.close()
    
    # Returns value otherwise none
    if result:
        return result[0]
    else:
        return None
