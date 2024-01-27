# gibte den durchschnittlichen prozentsatz aus bei gefunden studyplan_id
import sqlite3

def get_average_percentage_by_studyplan_id(studyplan_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um den Wert der Spalte average_percentage für eine bestimmte studyPlan_id zu erhalten
        query = '''
            SELECT average_percentage
            FROM StudyPlan
            WHERE studyPlan_id = ?
        '''
        cursor.execute(query, (studyplan_id,))
        result = cursor.fetchone()

        conn.close()

        return result[0] if result else None

    except sqlite3.Error as e:
        #print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
