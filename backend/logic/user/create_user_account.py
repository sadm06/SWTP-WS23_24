import os
import backend.db_interface.insert_user as iu
import backend.db_interface.insert_User_pass as iup
import backend.db_interface.get_user_id as guid
import backend.db_interface.get_courseofstudy_id as gcid
import backend.db_interface.insert_role as roleU
import backend.logic.user.check_user as cuser
import backend.logic.password.pass_hash as ph
import backend.db_interface.get_bachelor_flag_courseofstudy as bflag

import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# the data, that is submitted from register form, is inserted in db with db_interface modules 
# course_of_id is get from DB
# user_password will be hashed
# user saved in User Tabel
# hashed_pass saved in User_password Tabel
# role of User updated and role_id saved in User Table

# TODO: @william is_bachelor(course_of_study_id)

def create_account(user_data, role):

    if(cuser.check_user(user_data['email'],3) == const.EMAIL_MATCH \
       or cuser.check_user(user_data['username'],2) == const.USERNAME_MATCH):
        return const.USER_EXIST
    else:
        role_id = 99
        # get course_of_study_id
        course_of_study_id = gcid.get_course_id_by_name(user_data['studiengang'], db_path)
        # create hashed_pass
        hashed_pass = ph.hash_password(user_data['password'])
        # get bachelor_flag
        bachelor_flag = bflag.get_bachelor_flag(course_of_study_id, db_path)

        # save user_info as list
        user_info = [(course_of_study_id, user_data['name'], user_data['vorname'], \
                      user_data['gender'], hashed_pass, bachelor_flag, \
                            user_data['username'],user_data['email'], role_id)]
        # insert user into User Table, if error occured return error-code
        if(iu.insert_users(user_info, db_path) != 0):
            return const.DB_INSERT_ERROR
        # get user_id - if no user, return error-code
        user_id = guid.get_user_id_by_first_name(user_data['username'], db_path)
        if(user_id == None):
            return const.NO_USER
        # insert role_id in User Table
        if(roleU.update_role_in_user(user_id, role, db_path) < 0):
            return const.DB_INSERT_ERROR
        # insert hashed_pass in User_pass Table
        if(iup.insert_user_password(hashed_pass, user_id, 0, db_path) != 0):
            return const.DB_INSERT_ERROR
        
        return const.ACCOUNT_CREATE_SUCCESS

