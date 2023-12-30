import sys, os
from flask import Flask, request, render_template, url_for, redirect, jsonify
import backend.logic.user.create_user_account as cac
import backend.logic.constants as const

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
# when the register form is submitted, form data will be saved as dictionary 
# and data is sent to db with the function create_account in package 'user' module 'create user account'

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
        if(cac.create_account(form_data)==const.DB_INSERT_SUCCESS):
            return jsonify({'message': 'Form data received successfully'}) 

if __name__ == '__main__':
    app.run(debug=True)