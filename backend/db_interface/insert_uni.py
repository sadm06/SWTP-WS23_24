# inserts new entrys in the University table
import sqlite3

def insert_university(university_data, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # sql query to insert data into the University table
        insert_query = '''
            INSERT INTO University (
                university_id, land, university_type, address, name
            ) VALUES ( ?, ?, ?, ?, ?)
        '''

        cursor.executemany(insert_query, university_data)

        conn.commit()
        conn.close()
        
        #print("Daten erfolgreich in die Tabelle 'University' eingefügt.")

    # error handling if database connection fails
    except sqlite3.Error as e:
        print(f"Fehler beim Einfügen der Daten: {e}")