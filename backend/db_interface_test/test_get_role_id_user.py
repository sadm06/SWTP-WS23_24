# test script to get roles for a given user
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_role_id_user import get_user_roles_by_id

# sample user_id
user_id = 13

# call function to get roles for user
user_roles = get_user_roles_by_id(user_id, db_path)

# process result if any is returned or print message if no result
if user_roles:
    for username, role_id, role in user_roles:
        print(f"Username: {username}, Role ID: {role_id}, Role: {role}")
else:
    print("Keine Rolleninformationen gefunden oder Fehler beim Datenbankzugriff.")
