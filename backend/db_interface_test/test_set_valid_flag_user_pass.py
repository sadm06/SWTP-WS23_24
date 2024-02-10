# test script to set valid flag for user password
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

# set valid flag for user
user_id = '102'  
new_valid_flag = 0  

# call update_user_password_info function to update valid flag for user
result = update_user_password_info(user_id, new_valid_flag, db_path)

# print result or error message 
if result == 0:
    print("Validierungsflag erfolgreich aktualisiert.")
elif result == 1:
    print("Kein Eintrag für die gegebene user_id gefunden.")
elif result == 2:
    print("Fehler beim Zugriff auf die SQLite-Datenbank.")