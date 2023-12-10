import sqlite3
import os

def retrieve_module_names(module_codes):
    # Database path relative to the current working directory of the script
    db_path = os.path.join('..', 'db', 'Studytrackr.db')  # Adjust the path accordingly

    try:
        # Establish connection to the SQLite database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        module_names_dict = {}

        for code in module_codes:
            # SQL query to retrieve 'module_name' based on 'moduleCode'
            cursor.execute("SELECT module_name FROM Module WHERE moduleCode = ?", (code,))
            module_names = cursor.fetchall()

            # Store module names corresponding to the specified module codes
            if module_names:
                module_names_dict[code] = [module_name[0] for module_name in module_names]
            else:
                module_names_dict[code] = []

        # Close the database connection
        conn.close()

        return module_names_dict

    except sqlite3.Error as e:
        print(f"Error accessing the SQLite database: {e}")
        return {}
