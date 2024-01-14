import sys, os
from flask import Flask, request, render_template, url_for, redirect, jsonify
import backend.logic.constants as const
import backend.logic.user.create_user_account as cac
import backend.logic.information.course_of_study as cos
import backend.logic.information.module_info as mI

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
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/get_modules', methods=['GET'])
def get_modules():
    modules = mI.get_modul_info()
    return jsonify({'modules': modules})

# register.html
@app.route('/register', methods=['GET'])
def register():
    print('/register')
    studiengang_list = cos.get_courses()
    return jsonify({'options': studiengang_list})

# submit register form
@app.route('/submit', methods=['POST']) 
def submit():
    if request.method == 'POST':

        form_data = request.form.to_dict()       
        print(form_data) 
        if(cac.create_account(form_data,'user')==const.ACCOUNT_CREATE_SUCCESS):
            return jsonify({'message': 'SUCCESSFULL REGISTRATION'}) 

if __name__ == '__main__':
    app.run(debug=True)