# insert new entries in the User table
import sqlite3

def insert_users(user_data, db_path):
    try:
        # Establishing a connection to the database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # sql query to insert data into the User table
        insert_query = '''
            INSERT INTO User (
                course_of_study_id,
                name, first_name, gender, bachelor_flag,
                username, user_email, role_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        '''

        # execute the query with the data
        cursor.executemany(insert_query, user_data)

        # commit the changes
        conn.commit()
        conn.close()
        
        #print("Daten erfolgreich eingefügt.")
        # if successful return 0
        return 0
    # error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Einfügen der Daten: {e}")
        return -2