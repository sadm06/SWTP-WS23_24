import sys, os
from flask import Flask, request, render_template, url_for, redirect, jsonify

from backend.logic.test.create_user_account import create_account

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
@app.route('/submit', methods=['POST', 'GET']) 
def submit(): 
    if request.method == 'POST':

        user_data = dict(request.form)

        create_account(user_data)

        return redirect(url_for('login'))
        
    return render_template("index.html")

  
if __name__ == '__main__':
    app.run(debug=True)