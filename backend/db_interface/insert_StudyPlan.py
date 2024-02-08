# first checks whether there is already an entry with is_theoretical_plan_flag = 1 for the specified user_id. 
# If this is the case, the existing entry is moved to the history table, otherwise a new entry is inserted in the StudyPlan table. 
# The datestamp and timestamp columns are also automatically generated and inserted in the history table.
# Adds entries to the StudyPlan table

import sqlite3
from datetime import datetime

def insert_into_studyplan(user_id, is_theoretical, average_point, average_percentage, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        studyplan_id = None  # Initialize studyplan_id to None

        # Check whether there is already an entry for the given user_id and is_theoretical
        cursor.execute('''
            SELECT studyPlan_id, is_theoretical_plan_flag
            FROM StudyPlan
            WHERE user_id = ? AND is_theoretical_plan_flag = ?
        ''', (user_id, is_theoretical))
        existing_entry = cursor.fetchone()
        
        if existing_entry:
            # If an entry exists for the user_id with is_theoretical_plan_flag = is_theoretical
            studyplan_id, existing_is_theoretical = existing_entry

            if existing_is_theoretical == 0:
                # Update the existing entry in the StudyPlan table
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
            # Add a new entry to the StudyPlan table
            datestamp = datetime.now().strftime('%Y-%m-%d')
            timestamp = datetime.now().strftime('%H:%M:%S')

            cursor.execute('''
                INSERT INTO StudyPlan (
                    user_id, is_theoretical_plan_flag, average_point, average_percentage
                ) VALUES (?, ?, ?, ?)
            ''', (user_id, is_theoretical, average_point, average_percentage))

            # Get the last inserted studyPlan_id
            studyplan_id = cursor.lastrowid

            # Insert an entry in the history table if is_theoretical_plan_flag = 1
            if is_theoretical == 1:
                datestamp = datetime.now().strftime('%Y-%m-%d')
                timestamp = datetime.now().strftime('%H:%M:%S')

                cursor.execute('''
                    INSERT INTO History (
                        studyPlan_id, user_id, is_theoretical_plan_flag, average_point, average_percentage, datestamp, timestamp
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (studyplan_id, user_id, is_theoretical, average_point, average_percentage, datestamp, timestamp))

        # Check whether the user_id has more than three entries in the History table
        cursor.execute('''
            SELECT COUNT(*) AS entry_count
            FROM History
            WHERE user_id = ?
        ''', (user_id,))
        entry_count = cursor.fetchone()[0]

        if entry_count > 3:
            # Delete the entry with the lowest history_id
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
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return False
