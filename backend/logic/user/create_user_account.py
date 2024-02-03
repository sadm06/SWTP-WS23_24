import os
import backend.db_interface.insert_user as iu
import backend.db_interface.insert_User_pass as iup
import backend.db_interface.get_user_id as guid
import backend.db_interface.get_courseofstudy_id as gcid
import backend.db_interface.insert_role as roleU
import backend.db_interface.get_bachelor_flag_courseofstudy as bflag
import backend.logic.user.check_user as cuser
import backend.logic.password.pass_hash as ph


import backend.logic.constants as const

# Get the current system directory
basedir = os.getcwd()

# Construct the absolute path to the SQLite database
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to create a user account by inserting data into the database.
# Args:
#    - user_data (dict): Dictionary containing user information (name, vorname, gender, username, email, password, studieng).
#    - role (str): Role of the user.
# Returns:
#    - int: Result code indicating the outcome of the account creation process.

def create_account(user_data, role):

    if(cuser.check_user(user_data['email'],3) == const.EMAIL_MATCH \
       or cuser.check_user(user_data['username'],2) == const.USERNAME_MATCH):
        return const.USER_EXIST # (User already exists)
    else:
        role_id = 99 # Default role_id
        # Get course_of_study_id
        course_of_study_id = gcid.get_course_id_by_name(user_data['studieng'], db_path)
        # Get bachelor_flag
        bachelor_flag = bflag.get_bachelor_flag(course_of_study_id, db_path)
        # Save user_info as a list
        user_info = [(course_of_study_id, user_data['name'], user_data['vorname'], \
                        user_data['gender'], bachelor_flag, \
                            user_data['username'],user_data['email'], role_id)]

        # Insert user into User Table, if an error occurs return error-code
        if(iu.insert_users(user_info, db_path) != 0):
            return const.DB_INSERT_ERROR 
        # Get user_id - if no user, return error-code
        user_id = guid.get_user_id_by_first_name(user_data['username'], db_path)
        if(user_id == None):
            return const.NO_USER 
        # Insert role_id in User Table
        if(roleU.update_role_in_user(user_id, role, db_path) < 0):
            return const.DB_INSERT_ERROR #-10
        
        # Create hashed_pass
        hashed_pass = ph.hash_password(user_data['password'])
        # Insert hashed_pass in User_pass Table
        if(iup.insert_user_password(hashed_pass, user_id, 1, db_path) != 0):
            return const.DB_INSERT_ERROR 
        
        return const.ACCOUNT_CREATE_SUCCESS

