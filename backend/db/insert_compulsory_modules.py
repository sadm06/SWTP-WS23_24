# Schreibt werte in die Tabelle Module_requirements um Abhängikeiten abzubilden
import sqlite3

# Verbindung zur SQLite-Datenbank herstellen
db_path = 'Studytrackr.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

def insert_into_module_requirements(module_requirements, conn):
    try:
        # Insert into Module_requirements table
        for module_code, required_module_code in module_requirements:
            cursor.execute('''
                INSERT INTO Module_requirements (
                    module_code, module_required
                ) VALUES (?, ?)
            ''', (module_code, required_module_code))

        conn.commit()

        print("Werte erfolgreich zur Tabelle 'Module_requirements' hinzugefügt.")

    except sqlite3.Error as e:
        print(f"Fehler beim Hinzufügen von Werten: {e}")

# Pflichtmodule und Abhängigkeiten
module_requirements = [
    ('CS1016', 'CS1013'),
    ('CS1016', 'CS1014'),
    ('CS1017', 'CS1014'),
    ('CS1017', 'CS1013'),
    ('CS1017', '9000001'),
    ('MN1009', 'MN1007'),
    ('CS1024', 'CS1013'),
    ('CS1024', 'CS1028'),
    ('CS1018', 'CS1013'),
    ('CS1018', 'CS1017'),
    ('CS1019', 'CS1017'),
    ('CS1019', 'CS1016'),
    ('CS1021', 'CS1013'),
    ('CS1021', 'CS1017'),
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

insert_into_module_requirements(module_requirements, conn)

# Verbindung schließen
conn.close()
