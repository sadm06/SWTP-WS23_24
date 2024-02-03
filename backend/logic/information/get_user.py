import os
import backend.db_interface.get_user_entry as getUser
import backend.db_interface.get_user_hashed_pass as getPass

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve information about a user.
# Input: user_id - ID of the user, is_active - Flag indicating whether the user is active.
# Output: Dictionary containing user information such as user_id, user_email, username, name, first_name, gender, 
# bachelor_flag, role_id, course_of_study_id, password, valid_flag, and is_active.
def get_user_info(user_id,is_active):
    # Retrieve user information from the database.
    user = getUser.get_user_by_id(user_id,db_path)

    # Initialize an empty dictionary to store user information.
    user_info = {}

    # Check if user information is retrieved and populate the user_info dictionary.
    if user:
        user_info['user_id'] = user[0]
        user_info['user_email'] = user[1]
        user_info['username'] = user[2]
        user_info['name'] = user[3]
        user_info['first_name'] = user[4]
        user_info['gender'] = user[5]
        user_info['bachelor_flag'] = user[6]
        user_info['role_id'] = user[7]
        user_info['course_of_study_id'] = user[8]

        # Retrieve password information for the user.
        user_info['password'] = getPass.get_user_password_info(user_id, db_path)[0]
        user_info['valid_flag'] = getPass.get_user_password_info(user_id, db_path)[1]
        user_info['is_active'] = is_active
        
        return user_info
    else:
        # Return None if user information is not found.
        return None
