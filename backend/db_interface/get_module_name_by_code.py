import sqlite3

def retrieve_module_name(module_codes, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        found_module_names = []

        for code in module_codes:
            cursor.execute("SELECT module_name FROM Module WHERE CAST(module_code AS CHAR) = ?", (code,))
            module_name = cursor.fetchone()

            if module_name:
                found_module_names.append(module_name[0])

        conn.close()

        if found_module_names:
            return found_module_names[0]
        else:
            return None

    except sqlite3.Error as e:
        print(f"Error accessing the SQLite database: {e}")
        return None
