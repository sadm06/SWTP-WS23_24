# Returns the ungraded_flag value of a module
import sqlite3

def get_ungraded_flag_by_module_code(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the ungraded_flag value based on the module_code
        query = '''
            SELECT ungraded_flag FROM Module WHERE module_code = ?
        '''
        cursor.execute(query, (module_code,))
        ungraded_flag = cursor.fetchone()

        conn.close()

        if ungraded_flag:
            return ungraded_flag[0]  # Value of the ungraded_flag column
        else:
            return None
    # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
