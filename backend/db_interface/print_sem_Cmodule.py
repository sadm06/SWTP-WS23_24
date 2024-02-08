# Access names of modules based on their module codes
import sqlite3

def retrieve_module_names(module_codes, db_path):
    
    try:
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # empty dictionary to store the module names
        module_names_dict = {}

        for code in module_codes:
            # SQL query to get the module_name based on the module_code
            cursor.execute("SELECT module_name FROM Module WHERE module_code = ?", (code,))
            module_names = cursor.fetchall()

            # add module_name to found_module_names if it exists in the database else add an empty list
            if module_names:
                module_names_dict[code] = [module_name[0] for module_name in module_names]
            else:
                module_names_dict[code] = []

        
        conn.close()

        return module_names_dict
    # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Error accessing the SQLite database: {e}")
        return {}
