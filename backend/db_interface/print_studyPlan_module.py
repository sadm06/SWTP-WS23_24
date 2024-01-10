# Gibt für eine Bestimmte StudyPlan_ID alle StudyPlan_Module-Informationen aus
import sqlite3

def get_studyplan_module_by_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die Informationen für einen bestimmten StudyPlan_ID aus StudyPlan_Module abzurufen
        cursor.execute('''
            SELECT * FROM StudyPlan_Module WHERE studyplan_id = ?
        ''', (studyplan_id,))
        
        # Alle Ergebnisse abrufen
        studyplan_module_info = cursor.fetchall()

        conn.close()

        return studyplan_module_info

    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der StudyPlan_Module-Informationen: {e}")
        return None