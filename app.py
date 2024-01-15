import sys, os
from flask import Flask, request, render_template, url_for, redirect, jsonify
import backend.logic.constants as const
import backend.logic.user.create_user_account as cac
import backend.logic.information.course_of_study as cos
import backend.logic.information.module_info as mI
import backend.logic.information.get_modul_names as gMN
import backend.logic.information.get_modul_info as gmI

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

#add_module_container
@app.route('/dashboard/<containerId>', methods=['GET'])
def list_module(containerId):
    module_list = gMN.get_module_names()
    if(containerId=="addnote-section"):
        print('/list_module')
        return jsonify({'options': module_list})
    elif(containerId=='modulkatalog-section'):
        print('/show_catalogue')
        return jsonify(module_list)

@app.route('/get_module_info/<moduleName>', methods=['GET'])
def get_modul_info(moduleName):
    print(moduleName)
    moduleInfo = gmI.get_modul_info(moduleName)
    print(moduleInfo)
    return jsonify(moduleInfo)

@app.route('/dashboard/get_modules', methods=['GET'])
def get_modules():
    modules = gMN.get_module_names()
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