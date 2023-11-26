import sqlite3

# Verbindung zur Datenbank herstellen
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()

# Beispielwerte für die Einfügung in die Tabelle User
user_data = [
    (1, 1, 1, 1, 'Max', 'Mustermann', 'Male', 1, 0),
    (2, 2, 2, 2, 'Anna', 'Schmidt', 'Female', 1, 0),
    # Weitere Datensätze hier einfügen...
]

# SQL-INSERT-Anweisung für die Tabelle User
insert_query = 'INSERT INTO User (user_id, studyPlan_id, course_of_study, module, name, first_name, gender, bachelor_flag, master_flag) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)'

# Daten einfügen
cursor.executemany(insert_query, user_data)

# Änderungen bestätigen und Verbindung schließen
conn.commit()
conn.close()
