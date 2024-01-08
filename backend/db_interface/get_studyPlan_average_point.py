# Funktion um den average_point basierend auf der studyplan_id zu erhalten
import sqlite3

def get_average_point_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Wert von average_point basierend auf studyplan_id zu erhalten
        query = '''
            SELECT average_point
            FROM StudyPlan
            WHERE studyPlan_id = ?
        '''
        cursor.execute(query, (studyplan_id,))
        result = cursor.fetchone()

        if result:
            return result[0]  # Gibt den Wert von average_point zurück
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
