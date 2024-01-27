import sqlite3

def delete_studyplan_module_entry(studyplan_id, module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage zum Löschen des Eintrags mit der gegebenen studyPlan_id und module_code
        delete_query = '''
            DELETE FROM StudyPlan_Module
            WHERE studyplan_id = ? AND module_code = ?
        '''
        cursor.execute(delete_query, (studyplan_id, module_code))

        conn.commit()
        conn.close()

        #print(f"Eintrag mit studyPlan_id {studyplan_id} und module_code {module_code} wurde gelöscht.")
        return True

    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return False
