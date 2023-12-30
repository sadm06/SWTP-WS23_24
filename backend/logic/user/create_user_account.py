import os
import backend.db_interface.insert_user as iu
import backend.db_interface.insert_User_pass as iup
import backend.logic.password.pass_hash as ph
import backend.db_interface.get_user_id as guid

import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# the data, that is submitted from register form, is inserted in db with db_interface modules 

# TODO: from @william
#       user_id, studyPlan_id, module??, pass_hash
#       success_code from functions
#       insert_user return user_id
#       user_id automatic
#       from @jane
#       bacholar_flag, master_flag

def create_account(user_data):

    bachelor = 1
    master = 0
    first_name = user_data['name']
    last_name = user_data['vorname']
    gender = user_data['gender']
    #study_course_id = get_study_course_id(user_data['studiengang'])
    username = user_data['username']
    password = user_data['password']
    email = user_data['email']
    if(user_data['diploma'] == 'master'):
        master = 1
        bachelor = 0

    print(basedir)
    print(db_path)
    print(user_data)
    hashed_pass = ph.hash_password(password)
    print(hashed_pass)
    
    user_info = [(1001,5,455,58,last_name,first_name,gender,bachelor,master,hashed_pass,username,email)]
    print(user_info)
    iu.insert_users(user_info, db_path)
    
    user_id = guid.get_user_id_by_first_name(username, db_path)
    print(user_id)
    iup.insert_user_password(hashed_pass, user_id, 1, db_path)

    return const.DB_INSERT_SUCCESS



