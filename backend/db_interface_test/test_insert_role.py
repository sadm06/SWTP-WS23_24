import sys
import os

basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

#Directory for Password_Functions
password_path = os.path.abspath(os.path.join(basedir, os.pardir, 'logic', 'password'))
sys.path.append(password_path)

# Pfad zum `interface`-Verzeichnis hinzufügen
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from insert_role import update_role_in_user

#admin, guest, user

# Testdaten
user_id = 13
role = 'guest'

result = update_role_in_user(user_id, role, db_path)
print(result)
