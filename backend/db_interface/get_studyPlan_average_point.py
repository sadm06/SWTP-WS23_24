# Funktion um den average_point und average_percentage basierend auf der studyplan_id zu erhalten
import sqlite3
import os
import sys

def get_average_point_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Durchschnittspunkt und den Durchschnittsprozentsatz basierend auf der studyplan_id zu erhalten
        query = '''
            SELECT average_point, average_percentage
            FROM StudyPlan
            WHERE studyplan_id = ?
        '''
        
        # Ausführung der Abfrage
        cursor.execute(query, (studyplan_id,))
        result = cursor.fetchone()

        # Verbindung schließen
        conn.close()

        # Wenn ein Datensatz gefunden wurde, gebe average_point und average_percentage als Tuple zurück, sonst None
        if result:
            return result
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
