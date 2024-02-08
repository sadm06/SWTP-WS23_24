# Access to the name of the module and the names of the professors, 
# who teach this module, based on the module code provided.
import sqlite3

def get_module_info(module_code_entry, db_path):
   
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # sql query to get the entry where module_code = module_code_entry
        cursor.execute("""
            SELECT module_name, profTitle || ' ' || profForename || ' ' || profSurname 
            FROM Module 
            WHERE module_code = ?
        """, (module_code_entry,))
        # get the result of the query
        rows = cursor.fetchall()
        # add the result to a dictionary with module_name as key and professor_name as value
        module_info = {}
        for row in rows:
            module_name = row[0]
            professor_name = row[1]
            module_info.setdefault(module_name, []).append(professor_name)

        conn.close()
        return module_info
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return {}
