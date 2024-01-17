import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from set_valid_flag_user_pass import update_user_password_info

user_id = '102'  
new_valid_flag = 0  

# Aufruf der Funktion
result = update_user_password_info(user_id, new_valid_flag, db_path)

# Interpretation des Rückgabewerts
if result == 0:
    print("Validierungsflag erfolgreich aktualisiert.")
elif result == 1:
    print("Kein Eintrag für die gegebene user_id gefunden.")
elif result == 2:
    print("Fehler beim Zugriff auf die SQLite-Datenbank.")