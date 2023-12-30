import sys
import os

# Aktuelles Verzeichnis von sys
basedir = os.getcwd()

# Pfad zur Datenbank
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# Pfad zur Datenbankschnittstelle
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from check_username import check_username_in_user_table

# Zu überprüfender Username
username_to_check = 'microssoft'

# Aufruf der Funktion
username_exists = check_username_in_user_table(username_to_check, db_path)
