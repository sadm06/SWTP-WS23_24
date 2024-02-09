# adds values into Module table
import sqlite3
# establish connection and cursor for database insert
db_path = 'Studytrackr.db'

def insert_new_module_entry(data, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # sql query to insert values
        query = '''
            INSERT INTO Module (module_code, ss_flag, ws_flag, ungraded_flag, ects, sws, module_name, date, profForename, profSurname, profTitle)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        '''
        # execute sql query with data
        cursor.execute(query, data)

        # commit changes
        conn.commit()

        print("Neuer Eintrag erfolgreich erstellt.")
    # error handling if sql query fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
    # allways close connection wether error or not
    finally:
        # close connection
        conn.close()

# Module is not stored in the Json import
module_data_to_insert = ('9000001', 1, 1, 1, 0, 0, 'Reflexionsgespräch', '2024-01-13', 'Verschiedene', 'Verschiedene', 'Verschiedene')

# call function to insert values
insert_new_module_entry(module_data_to_insert, db_path)
