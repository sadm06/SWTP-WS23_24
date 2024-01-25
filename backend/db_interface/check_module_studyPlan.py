# Überprüft, ob eine bestimmte Kombination aus studyplan_id und module_code in der StudyPlan_Module-Tabelle vorhanden ist.
import sqlite3

def check_entry_in_studyplan_module(studyplan_id, module_code, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um zu überprüfen, ob die Kombination von studyplan_id und module_code existiert
        query = "SELECT * FROM StudyPlan_Module WHERE studyplan_id = ? AND module_code = ?"
        cursor.execute(query, (studyplan_id, module_code))

        # Überprüfen, ob der Eintrag vorhanden ist
        entry_data = cursor.fetchone()

        conn.close()

        if entry_data:
            # Die Kombination existiert in der Tabelle
            #print(f"Eintrag mit studyplan_id '{studyplan_id}' und module_code '{module_code}' existiert.")
            return 1  # Rückgabe, dass die Kombination gefunden wurde
        else:
            # Die Kombination existiert nicht in der Tabelle
            #print(f"Eintrag mit studyplan_id '{studyplan_id}' und module_code '{module_code}' existiert nicht.")
            return 0  # Rückgabe, dass die Kombination nicht gefunden wurde

    except sqlite3.Error as e:
        #print(f"Fehler beim Überprüfen des Eintrags in StudyPlan_Module: {e}")
        return -2  # Rückgabe von -2 im Falle eines Fehlers
