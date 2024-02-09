# set ungraded flag for modules
import sqlite3

db_path = 'Studytrackr.db'

def update_ungraded_flag_by_module_code(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to update the ungraded_flag
        query = '''
            UPDATE Module
            SET ungraded_flag = 1
            WHERE module_code = ?
        '''
        
        # Iterate over the passed module_codes and update the ungraded_flag
        for code in module_code:
            cursor.execute(query, (code,))
        
        # commit changes
        conn.commit()

        print("Update erfolgreich durchgeführt.")
    # error handling if sql query fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
    # allways close connection wether error or not
    finally:
        conn.close()

# modules with ungraded flag
module_codes_to_update = [
    "SK2017", "SK2037", "SK2032", "SK2007",
    "BA2001", "CS3004", "CS3005", "SK1007", "9000001"
]

# function call to update ungraded flag
update_ungraded_flag_by_module_code(module_codes_to_update, db_path)
