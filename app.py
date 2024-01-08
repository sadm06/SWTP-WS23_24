import sys, os
from flask import Flask, request, render_template, url_for, redirect, jsonify
import backend.logic.constants as const
import backend.logic.user.create_user_account as cac
import backend.logic.user.course_of_study as cos

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

app = Flask(__name__)

# index.html
@app.route('/') 
def index():
    print('/home')
    return render_template('index.html') 

# login.html
@app.route('/login') 
def login(): 
    print('/login')
    return render_template('index.html') 

#dashboard.html
@app.route('/dashboard', methods =['GET', 'POST'])
def dashboard():
    return render_template('dashboard.html')

# register.html
@app.route('/register', methods=['GET'])
def register():
    print('/register')
    studiengang_list = cos.get_courses()
    return jsonify({'options': studiengang_list})
    #return render_template('index.html') 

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
        if(cac.create_account(form_data,'user')==const.ACCOUNT_CREATE_SUCCESS):
            return jsonify({'message': 'SUCCESSFULL REGISTRATION'}) 

if __name__ == '__main__':
    app.run(debug=True)