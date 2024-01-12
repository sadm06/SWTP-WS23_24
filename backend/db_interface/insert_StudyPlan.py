import sqlite3

# TODO:  return value for saved study_plan_id
#        return value for error would be also gut

def insert_into_studyplan(user_id, is_theoretical, average_point, average_percentage, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO StudyPlan (
                user_id, is_theoretical_plan_flag, average_point, average_percentage
            ) VALUES (?, ?, ?, ?)
        ''', (user_id, is_theoretical, average_point, average_percentage))

        conn.commit()
        conn.close()

        print("Werte erfolgreich zur Tabelle 'StudyPlan' hinzugefügt.")
        return True

    except sqlite3.Error as e:
        return False
        print(f"Werte wurden zur 'StudyPlan'-Tabelle hinzugefügt, möglicherweise doppelte Einträge: {e}")
