# returns module requirements for the corresponding module_code	
import sqlite3

def get_module_requirements(module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to get the module_requirements by module_code
        query = '''
            SELECT module_code
            FROM Module_requirements
            WHERE module_required = ?
        '''
        # query execution with parameters
        cursor.execute(query, (module_code,))
        module_requirements = cursor.fetchall()
        # list of modules
        liste = []
        # if no module_requirements found, return None
        if module_requirements:
            for module in module_requirements:
                liste.append(module[0])
            return liste
        else:
            return None
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return False
    # will always be executed, no matter if the try block raises an error or not
    finally:
        conn.close()
