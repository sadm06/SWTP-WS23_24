# inserts values into Module_requirements table to build dependencies for compulsory modules
import sqlite3

# establish connection and cursor for database insert
db_path = 'Studytrackr.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

def insert_into_module_requirements(module_requirements, conn):
    try:
        # Insert into Module_requirements table
        for module_code, required_module_code in module_requirements:
            # check if required module exists
            cursor.execute('''
                INSERT INTO Module_requirements (
                    module_code, module_required
                ) VALUES (?, ?)
            ''', (module_code, required_module_code))
        # if required module doesn't exist, insert it
        conn.commit()
        
        print("Werte erfolgreich zur Tabelle 'Module_requirements' hinzugefügt.")
    # error handling if sql query fails
    except sqlite3.Error as e:
        print(f"Fehler beim Hinzufügen von Werten: {e}")

# create list of tuples with module code and required module code
# example:  ('CS1016', 'CS1013')
# information taken from PO-2010        
module_requirements = [
    ('CS1016', 'CS1013'),
    ('CS1016', 'CS1014'),
    ('CS1017', 'CS1014'),
    ('CS1017', 'CS1013'),
    ('MN1009', 'MN1007'),
    ('CS1024', 'CS1013'),
    ('CS1024', 'CS1028'),
    ('CS1018', 'CS1013'),
    ('CS1018', 'CS1017'),
    ('CS1019', 'CS1017'),
    ('CS1019', 'CS1016'),
    ('CS1021', 'CS1013'),
    ('CS1021', 'CS1017'),
    ('CS1021', '9000001'),
    ('CS1023', 'CS1016'),
    ('CS1023', 'CS1020'),
    ('CS1023', 'CS1021'),
    ('CS1025', 'CS1013'),
    ('CS1025', 'CS1014'),
    ('CS1025', 'CS1016'),
    ('CS3004', 'CS1023'),
    ('CS3004', 'CS3005'),
    ('CS3005', 'CS3004')
]
# call function to insert values
insert_into_module_requirements(module_requirements, conn)

# close connection to database
conn.close()
