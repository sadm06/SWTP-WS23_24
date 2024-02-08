#The code defines a function, delete_from_studyplan, that deletes an entry from a table named 'Studyplan' in the 'Studytrackr.db' database. 
#It first establishes a connection to the database and checks if the entry exists based on the provided studyPlan_id. 
#If the entry exists, it gets deleted, and a success message is displayed. If not found, it raises a ValueError. 
#Error handling is in place for potential database errors during the deletion process.

import sqlite3
import os

def delete_from_studyplan(studyPlan_id,db_path):
   
    connection = None  # Initialize connection outside the try block
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check whether the entry exists before deleting it
        cursor.execute("SELECT * FROM Studyplan WHERE studyPlan_id = ?", (studyPlan_id,))
        existing_entry = cursor.fetchone()

        if existing_entry:
            cursor.execute("DELETE FROM Studyplan WHERE studyPlan_id = ?", (studyPlan_id,))
            conn.commit()
            conn.close()
            #print(f"Eintrag mit studyPlan_id '{studyPlan_id}' wurde erfolgreich gelöscht.")
        else:
            conn.close()
            raise ValueError(f"Eintrag mit studyPlan_id '{studyPlan_id}' existiert nicht.")
    # Error handling if deletion has failed
    except sqlite3.Error as e:
        print(f"Fehler beim Löschen des Eintrags in der 'Studyplan'-Tabelle: {e}")
