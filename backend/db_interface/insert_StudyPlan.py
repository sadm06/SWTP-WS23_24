# überprüft zunächst, ob es bereits einen Eintrag mit is_theoretical_plan_flag = 1 für die angegebene user_id gibt. 
# Wenn dies der Fall ist, wird der bestehende Eintrag in die History-Tabelle verschoben, andernfalls wird ein neuer Eintrag in die StudyPlan-Tabelle eingefügt. 
# Dabei werden auch die Spalten datestamp und timestamp in die History-Tabelle automatisch generiert und eingefügt.
# Fügt Einträge in die Tabelle StudyPlan hinzu 

import sqlite3
from datetime import datetime

def insert_into_studyplan(user_id, is_theoretical, average_point, average_percentage, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        studyplan_id = None  # Initialisiere studyplan_id auf None

        # Überprüfe, ob es bereits einen Eintrag für die gegebene user_id und is_theoretical gibt
        cursor.execute('''
            SELECT studyPlan_id, is_theoretical_plan_flag
            FROM StudyPlan
            WHERE user_id = ? AND is_theoretical_plan_flag = ?
        ''', (user_id, is_theoretical))
        existing_entry = cursor.fetchone()
        
        if existing_entry:
            # Wenn ein Eintrag für die user_id mit is_theoretical_plan_flag = is_theoretical existiert
            studyplan_id, existing_is_theoretical = existing_entry

            if existing_is_theoretical == 0:
                # Aktualisiere den bestehenden Eintrag in der StudyPlan-Tabelle
                cursor.execute('''
                    UPDATE StudyPlan
                    SET average_point = ?, average_percentage = ?
                    WHERE studyPlan_id = ? AND is_theoretical_plan_flag = 0
                ''', (average_point, average_percentage, studyplan_id))
            elif existing_is_theoretical == 1:
                # Verschiebe den bestehenden Eintrag in die History-Tabelle
                datestamp = datetime.now().strftime('%Y-%m-%d')
                timestamp = datetime.now().strftime('%H:%M:%S')

                cursor.execute('''
                    INSERT INTO History (
                        studyPlan_id, user_id, is_theoretical_plan_flag, average_point, average_percentage, datestamp, timestamp
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (studyplan_id, user_id, is_theoretical, average_point, average_percentage, datestamp, timestamp))

                # Aktualisiere den bestehenden Eintrag in der StudyPlan-Tabelle
                cursor.execute('''
                    UPDATE StudyPlan
                    SET average_point = ?, average_percentage = ?
                    WHERE studyPlan_id = ? AND is_theoretical_plan_flag = 1
                ''', (average_point, average_percentage, studyplan_id))
        else:
            # Füge einen neuen Eintrag in die StudyPlan-Tabelle ein
            datestamp = datetime.now().strftime('%Y-%m-%d')
            timestamp = datetime.now().strftime('%H:%M:%S')

            cursor.execute('''
                INSERT INTO StudyPlan (
                    user_id, is_theoretical_plan_flag, average_point, average_percentage
                ) VALUES (?, ?, ?, ?)
            ''', (user_id, is_theoretical, average_point, average_percentage))

            # Hole die zuletzt eingefügte studyPlan_id
            studyplan_id = cursor.lastrowid

            # Füge einen Eintrag in die History-Tabelle ein, wenn is_theoretical_plan_flag = 1
            if is_theoretical == 1:
                datestamp = datetime.now().strftime('%Y-%m-%d')
                timestamp = datetime.now().strftime('%H:%M:%S')

                cursor.execute('''
                    INSERT INTO History (
                        studyPlan_id, user_id, is_theoretical_plan_flag, average_point, average_percentage, datestamp, timestamp
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (studyplan_id, user_id, is_theoretical, average_point, average_percentage, datestamp, timestamp))

        # Überprüfe, ob die user_id mehr als drei Einträge in der Tabelle History hat
        cursor.execute('''
            SELECT COUNT(*) AS entry_count
            FROM History
            WHERE user_id = ?
        ''', (user_id,))
        entry_count = cursor.fetchone()[0]

        if entry_count > 3:
            # Lösche den Eintrag mit der niedrigsten history_id
            cursor.execute('''
                DELETE FROM History
                WHERE history_id = (
                    SELECT history_id
                    FROM History
                    WHERE user_id = ?
                    ORDER BY history_id ASC
                    LIMIT 1
                )
            ''', (user_id,))

        conn.commit()
        conn.close()

        #print("Werte erfolgreich zur Tabelle 'StudyPlan' hinzugefügt/aktualisiert.")
        return studyplan_id

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return False
