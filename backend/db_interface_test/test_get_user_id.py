import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

username = 'wchen' #Suchkriterium

from get_user_id import get_user_id_by_first_name

user_id = get_user_id_by_first_name(username, db_path)
if user_id:
    print(f"Die user_id für {username} ist: {user_id}")
else:
    print(f"Kein Benutzer mit dem Username {username} gefunden.")