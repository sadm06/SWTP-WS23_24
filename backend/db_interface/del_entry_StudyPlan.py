import sqlite3
import os

def delete_from_studyplan(studyPlan_id):
    db_path = os.path.join('..', 'db', 'Studytrackr.db')

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Überprüfen, ob der Eintrag existiert, bevor er gelöscht wird
        cursor.execute("SELECT * FROM Studyplan WHERE studyPlan_id = ?", (studyPlan_id,))
        existing_entry = cursor.fetchone()

        if existing_entry:
            cursor.execute("DELETE FROM Studyplan WHERE studyPlan_id = ?", (studyPlan_id,))
            conn.commit()
            conn.close()
            print(f"Eintrag mit studyPlan_id '{studyPlan_id}' wurde erfolgreich gelöscht.")
        else:
            conn.close()
            raise ValueError(f"Eintrag mit studyPlan_id '{studyPlan_id}' existiert nicht.")

    except sqlite3.Error as e:
        print(f"Fehler beim Löschen des Eintrags in der 'Studyplan'-Tabelle: {e}")
