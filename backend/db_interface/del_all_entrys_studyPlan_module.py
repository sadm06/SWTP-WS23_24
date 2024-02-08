# This function deletes all entries of a StudyPlan_id in the StudyPlan_Module table
import sqlite3

def delete_all_studyplan_module_entries(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Delete all entries in the StudyPlan_Module table with the given studyPlan_id
        cursor.execute('''
            DELETE FROM StudyPlan_Module
            WHERE studyplan_id = ?
        ''', (studyplan_id,))

        conn.commit()
        conn.close()

        #print(f"Einträge mit studyPlan_id {studyplan_id} erfolgreich gelöscht.")
        return True
    # Error handling if deletion was not possible
    except sqlite3.Error as e:
        #print(f"Fehler beim Löschen der Einträge: {e}")
        return False
