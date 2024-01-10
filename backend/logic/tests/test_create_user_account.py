import pytest, os

import backend.db_interface.get_bachelor_flag_courseofstudy as bflag
import backend.db_interface.get_user_id as guid
import backend.db_interface.get_courseofstudy_id as gcid
import backend.logic.user.check_user as cuser
import backend.logic.user.create_user_account as createA
import backend.logic.user.get_role_user as getR

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# same_email test
def test_create_user_same_email():
    user_data = {'email': 'li@wang.com','username': 'testman', 'studieng': 'Bioinformatik (B.Sc.)', \
              'password': '654321Wq.', 'name': 'doe', 'vorname': 'john', 'gender': 'male'  }
    value = createA.create_account(user_data, 'user')
    assert value == 100

# same_username test
def test_create_user_same_username():
    user_data = {'email': 'test@wang.com','username': 'jdoe', 'studieng': 'Bioinformatik (B.Sc.)', \
              'password': '654321Wq.', 'name': 'doe', 'vorname': 'john', 'gender': 'male'  }
    value = createA.create_account(user_data, 'user')
    a = 1
    assert value == 100
    

# user_insert test (user-course_of_study_id-bachelor_flag-hashed_pass-username-user_email-role)
def test_create_user():
    user_data = {'email': 'user3@user.com','username': 'user3', 'studieng': 'Bioinformatik (B.Sc.)', \
              'password': '654321Wq.', 'name': 'doe', 'vorname': 'john', 'gender': 'male'  }
    value = createA.create_account(user_data, 'user')
    course_of_study_id = gcid.get_course_id_by_name(user_data['studieng'],db_path)
    bachelor_flag = bflag.get_bachelor_flag(course_of_study_id,db_path)
    user_id = guid.get_user_id_by_first_name(user_data['username'],db_path)
    value_hashed_pass = cuser.check_user(user_data['password'],1,user_id)
    user_role = getR.get_role_user(user_id)
    
    assert value == 101
    assert course_of_study_id == 9
    assert bachelor_flag == 1
    assert value_hashed_pass == 60
    assert user_role == 'user'

# admin_insert test (admin-course_of_study_id-bachelor_flag-hashed_pass-username-user_email-role)
def test_create_admin():
    user_data = {'email': 'user4@user.com','username': 'user4', 'studieng': 'Ingenieur-Informatik (M.Sc.)', \
              'password': '654321Wq.', 'name': 'doe', 'vorname': 'john', 'gender': 'male'  }
    value = createA.create_account(user_data, 'admin')
    course_of_study_id = gcid.get_course_id_by_name(user_data['studieng'],db_path)
    bachelor_flag = bflag.get_bachelor_flag(course_of_study_id,db_path)
    user_id = guid.get_user_id_by_first_name(user_data['username'],db_path)
    user_role = getR.get_role_user(user_id)
    
    assert value == 101
    assert course_of_study_id == 15
    assert bachelor_flag == 0
    assert user_role == 'admin'
