import os

import backend.db_interface.get_role_id_user as getR

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# get role flags of user and return 'user', 'admin' or 'guest'

def get_role_user(user_id):
    role_user = getR.get_user_roles_by_id(user_id, db_path)
    return role_user[0][2]