# Returns all StudyPlan_Module information for a specific StudyPlan_ID
import sqlite3

def get_studyplan_module_by_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL query to retrieve the information for a specific StudyPlan_ID from StudyPlan_Module
        cursor.execute('''
            SELECT * FROM StudyPlan_Module WHERE studyplan_id = ?
        ''', (studyplan_id,))
        
        # Fetch all the results and store them in a list
        studyplan_module_info = cursor.fetchall()

        conn.close()

        return studyplan_module_info
    # Error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der StudyPlan_Module-Informationen: {e}")
        return None