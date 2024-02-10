# test script to retrieve user entry by id
import sys
import os

# path to sys
basedir = os.getcwd()

# path to db
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# path to db interface
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_user_entry import get_user_by_id

# sample input for user_id
user_id_to_query = 5

# call function to retrieve user entry data from table User
user_data = get_user_by_id(user_id_to_query, db_path)

# check if user_data was found, not None
if user_data:
    print(f"Benutzerdaten gefunden: {user_data}")
else:
    print("Benutzer nicht gefunden.")