# Returns the module_code of a module
import sqlite3

def get_module_code_by_name(module_name, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the module_code based on the module_name
        query = "SELECT module_code FROM Module WHERE module_name = ?"
        cursor.execute(query, (module_name,))

        # Ergebnis abrufen
        result = cursor.fetchone()

        conn.close()

        if result:
            # The module_code for the module_name was found
            return result[0]
        else:
            # The module_name was not found
            return None
    # Error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen des module_code: {e}")
        return None
