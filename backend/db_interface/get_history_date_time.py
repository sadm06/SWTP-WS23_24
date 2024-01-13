# Gibt Zeit und Datum  für studyplan_id in Tabelle Historyaus
import sqlite3

def get_timestamps_and_history_id_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um history_id, datestamp und timestamp basierend auf studyPlan_id zu erhalten
        query = '''
            SELECT history_id, datestamp, timestamp
            FROM History
            WHERE studyPlan_id = ?
        '''
        cursor.execute(query, (studyplan_id,))
        timestamps_and_history_id = cursor.fetchall()

        conn.close()

        return timestamps_and_history_id

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
