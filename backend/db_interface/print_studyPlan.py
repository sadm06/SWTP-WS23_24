import sqlite3

def get_studyplan_by_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die Werte basierend auf studyplan_id zu erhalten
        query = '''
            SELECT *
            FROM StudyPlan
            WHERE studyPlan_id = ?
        '''
        cursor.execute(query, (studyplan_id,))
        result = cursor.fetchone()

        conn.close()

        return list(result) if result else None  # Gibt die Ergebnisse als Liste zurück

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
