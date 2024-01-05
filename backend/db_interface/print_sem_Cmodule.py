#Zugriff auf die Namen von Modulen basierend auf ihren Modulcodes 
import sqlite3

def retrieve_module_names(module_codes, db_path):
    
    try:
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        module_names_dict = {}

        for code in module_codes:
            
            cursor.execute("SELECT module_name FROM Module WHERE module_code = ?", (code,))
            module_names = cursor.fetchall()

            
            if module_names:
                module_names_dict[code] = [module_name[0] for module_name in module_names]
            else:
                module_names_dict[code] = []

        
        conn.close()

        return module_names_dict

    except sqlite3.Error as e:
        print(f"Error accessing the SQLite database: {e}")
        return {}
