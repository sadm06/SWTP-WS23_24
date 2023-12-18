import sys, os
from flask import Flask, request, render_template, url_for, redirect, jsonify

#from backend.logic.test.create_user_account import create_account

import backend.logic.create_user_account as cac

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir, 'backend', 'db', 'Studytrackr.db'))

#DB_Interface Directory
db_interface_path = os.path.abspath(os.path.join(basedir, 'backend', 'db_interface'))

#Password_Functions Directory
password_path = os.path.abspath(os.path.join(basedir, 'backend', 'logic', 'password'))

#sys.path.append(db_interface_path)
#sys.path.append(password_path)

'''
from insert_user import insert_users
from get_user_id import get_user_id_by_first_name
from insert_User_pass import insert_user_password
from pass_hash import hash_password
'''
app = Flask(__name__)

# index.html
@app.route('/') 
def index():
    print('/home')
    return render_template('index.html') 

# login.html
# TODO: from @jane login.html 
@app.route('/login') 
def login(): 
    print('/login')
    return render_template('index.html') 


@app.route('/register')
def register():
    print('/register')
    return render_template('index.html') 

# register.html
# TODO: from @william - done
#       1) user insert -> insert_users(user_data, db_path) 
#                        userdata: user_id, studyPlan_id, course_of_study, module,
#                         name, first_name, gender, bachelor_flag, master_flag, pass_hash,
#                         username, user_email
#                         (in that order) see also test_insert_user.py  
#      
#       2) get user_id  -> user_id = get_user_id_by_first_name(first_name, db_path) 
@app.route('/submit', methods=['POST']) 
def submit():
    if request.method == 'POST':

        form_data = request.form.to_dict()       
        print(form_data) 
        cac.create_account(form_data)
        return jsonify({'message': 'Form data received successfully'}) 

        
    

  
if __name__ == '__main__':
    app.run(debug=True)