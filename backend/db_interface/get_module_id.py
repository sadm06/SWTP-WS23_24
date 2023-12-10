import sqlite3
import os

def retrieve_module_id(module_codes):
    # Database path relative to the current working directory of the script
    db_path = os.path.join('..', 'db', 'Studytrackr.db')  # Adjust the path accordingly

    try:
        # Establish connection to the SQLite database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        module_ids = []

        for code in module_codes:
            # SQL query to retrieve 'module_id' based on 'moduleCode'
            cursor.execute("SELECT module_id FROM Module WHERE moduleCode = ?", (code,))
            module_id = cursor.fetchone()

            # Store module_id corresponding to the specified module code
            if module_id:
                module_ids.append(module_id[0])

        # Close the database connection
        conn.close()

        return module_ids[0]

    except sqlite3.Error as e:
        print(f"Error accessing the SQLite database: {e}")
        return []
