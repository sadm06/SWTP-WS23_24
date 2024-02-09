# deletes entry in Course_of_study table
import sqlite3

def delete_course_by_value(value, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # sql query to get all table names
        delete_query = '''
            DELETE FROM Course_of_study
            WHERE course_of_study_id = ?
        '''
        # execute sql query to get all table names with value in Course_of_study_id column 
        cursor.execute(delete_query, (value,))
         # check if any rows were deleted
        if cursor.rowcount == 0:
            # print error message if no rows were deleted 
            print(f"Datensatz mit course_of_study_id {value} existiert nicht und konnte nicht gelöscht werden.")
        else:
            # commit changes if any rows were deleted
            conn.commit()
            print(f"Daten mit course_of_study_id {value} wurden erfolgreich gelöscht.")

        conn.close()
    # error handling if sql query fails 
    except sqlite3.Error as e:
        print(f"Fehler beim Löschen der Daten: {e}")
