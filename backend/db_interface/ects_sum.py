#  Method to retrieve the total number of ECTS credits for two specific modules from the database

import sqlite3

def get_ects_sum(module_code_entry1, module_code_entry2, db_path):
   
    try:
        # Search for the modules in the table Module
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT module_name, ects FROM Module WHERE module_code = ? OR module_code = ?", (module_code_entry1, module_code_entry2))
        rows = cursor.fetchall()

        # Sum of the called credit points
        total_ects = 0
        for row in rows:
            total_ects += row[1]

        conn.close()
        return total_ects
    
    # Error handling if connection to database fails
    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
