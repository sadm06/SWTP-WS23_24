# test script to insert into a new User in table User 
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# order of insertion for new User
# course_of_study_id, name, first_name, gender, bachelor_flag, username, user_email, role_id
# sample data to test the function 
user_data = [
             (1,'Mustermann', 'Max',  'Male', 1, 'microsoft', 'microsoft@microsoft.com', 99),
             (1,'Mustermann', 'Max',  'Male', 1, 'google', 'google@google.com', 99),
             (1,'Mustermann', 'Max',  'Male', 1, 'googlew', 'google55@google.com', 99),
             (1, 'Mustermann', 'Max', 'Male', 1, 'googlew1', 'google33@google.com', 99),
             (1, 'Doe', 'Jane', 'Female', 0, 'jdoe', 'jane@doe.com', 99),
             (1, 'Smith', 'John', 'Male', 1, 'jsmith', 'john@smith.com', 99),
             (1, 'Garcia', 'Maria', 'Female', 0, 'mgarcia', 'maria@garcia.com', 99),
             (1, 'Kim', 'Sung', 'Male', 1, 'skim', 'sung@kim.com', 99),
             (1, 'Lee', 'Ji Eun', 'Female', 0, 'jilee', 'ji@lee.com', 99),
             (1, 'Johnson', 'Chris', 'Male', 1, 'cjohnson', 'chris@johnson.com', 99),
             (1, 'Anderson', 'Emily', 'Female', 0, 'eanderson', 'emily@anderson.com', 99),
             (1, 'Chen', 'Wei', 'Male', 1, 'wchen', 'wei@chen.com', 99),
             (1, 'Wang', 'Li', 'Female', 0, 'lwang', 'li@wang.com', 99),
             (1, 'Gupta', 'Raj', 'Male', 1, 'rgupta', 'raj@gupta.com', 99),
             (1, 'Khan', 'Aisha', 'Female', 0, 'akhan', 'aisha@khan.com', 99),
             (1, 'Müller', 'Sophie', 'Female', 0, 'smuller', 'sophie@muller.com', 99)
             ]

from insert_user import insert_users

# call the function insert_user with sample data
insert_users(user_data, db_path) 
