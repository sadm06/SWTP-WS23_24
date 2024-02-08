# Checks whether a specific combination of studyplan_id and module_code exists in the StudyPlan_Module table.
import sqlite3

def check_entry_in_studyplan_module(studyplan_id, module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to check whether the combination of studyplan_id and module_code exists
        query = "SELECT * FROM StudyPlan_Module WHERE studyplan_id = ? AND module_code = ?"
        cursor.execute(query, (studyplan_id, module_code))

        # Check whether the entry exists
        entry_data = cursor.fetchone()

        conn.close()

        if entry_data:
            # The combination exists in the table
            #print(f"Eintrag mit studyplan_id '{studyplan_id}' und module_code '{module_code}' existiert.")
            return 1  # Return that the combination has been found
        else:
            # The combination does not exist in the table
            #print(f"Eintrag mit studyplan_id '{studyplan_id}' und module_code '{module_code}' existiert nicht.")
            return 0  # Return that the combination was not found
    
    # Error handling if database connection fails
    except sqlite3.Error as e:
        #print(f"Fehler beim Überprüfen des Eintrags in StudyPlan_Module: {e}")
        return -2  # Return of -2 in the event of an error
