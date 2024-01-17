import sys
import os

# Aktuelles Verzeichnis von sys
basedir = os.getcwd()

# Pfad zur Datenbank
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# Pfad zur Datenbankschnittstelle
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_user_entry import get_user_by_id

user_id_to_query = 5

# Rufe die Funktion auf, um die Benutzerdaten abzurufen
user_data = get_user_by_id(user_id_to_query, db_path)

# Überprüfe, ob Benutzerdaten gefunden wurden
if user_data:
    print(f"Benutzerdaten gefunden: {user_data}")
else:
    print("Benutzer nicht gefunden.")