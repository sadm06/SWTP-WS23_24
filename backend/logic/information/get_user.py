import os
import backend.db_interface.get_user_entry as getUser
import backend.db_interface.get_user_hashed_pass as getPass

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_user_info(user_id,is_active):
    user = getUser.get_user_by_id(user_id,db_path)

    user_info = {}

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
        user_info['password'] = getPass.get_user_password_info(user_id, db_path)[0]
        user_info['valid_flag'] = getPass.get_user_password_info(user_id, db_path)[1]
        user_info['is_active'] = is_active
        
        return user_info
    else:
        return None
