# function get_module_info, which retrieves information on module names and their ECTS points from database
import sqlite3

def get_module_info(db_path):
   
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT module_name, ects FROM Module")
        rows = cursor.fetchall()
        
        #creates an empty list and then iterates over the rows in the variable "rows".
        value_pairs = []
        #print("module_name = ects")
        for row in rows:
            # in each iteration, the values of the first two elements of each line are extracted 
            # and stored in list 
            # with two elements called "module_name" and "ects"
            module_name = row[0]
            ects = row[1]
            value_pairs.append([module_name, ects])
            #print(f"{module_name} = {ects} ECTS")

        conn.close()
        # returns the list 
        return value_pairs
    # error message if database connection fails
    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
