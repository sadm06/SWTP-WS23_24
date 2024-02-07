import os

import backend.db_interface.get_role_id_user as getR

# Get the current system directory
basedir = os.getcwd()

# Construct the absolute path to the SQLite database
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to get the role of a user based on their user ID.
# Args:
#    - user_id (int): User identifier.
# Returns:
#    - str: Role of the user ('user', 'admin', or 'guest').
def get_role_user(user_id):
    # Get role flags of the user
    role_user = getR.get_user_roles_by_id(user_id, db_path)
    # Return the role of the user (assuming the user has only one role)
    return role_user[0][2]