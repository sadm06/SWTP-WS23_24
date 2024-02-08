# Import necessary modules
import os
from flask import Flask, request, render_template, url_for, redirect, jsonify, Response, make_response, session, g
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from itsdangerous import URLSafeTimedSerializer as Serializer
from itsdangerous import SignatureExpired, BadSignature
from datetime import datetime, timedelta
import pdfkit, json
from zoneinfo import ZoneInfo
from flask_cors import CORS

# ... (other imports)
import backend.db_interface.get_user_id as getUserID
import backend.db_interface.insert_StudyPlan as insertSP
import backend.db_interface.del_all_entrys_studyPlan_module as deleteAllNote
import backend.db_interface.get_StudyPlan_Module_grade_percentage as getGradePercent
import backend.db_interface.get_module_code as getModulCode
import backend.db_interface.get_module_name_by_code as getModulName
import backend.db_interface.get_modul_ungraded_flag as getUngraded
import backend.db_interface.get_course_of_study_name as getFaculty

import backend.logic.user.create_user_account as cac
import backend.logic.information.course_of_study as cos
import backend.logic.information.get_modul_names as gMN
import backend.logic.information.get_filtered_modules as getFiltered
import backend.logic.information.get_modul_info as gmI
import backend.logic.information.get_user as getUser
import backend.logic.module.get_studyPlan_id as getSPID
import backend.logic.information.get_studyPlan as getSPlan
import backend.logic.information.study_plan_module as studyPlanModule
import backend.logic.password.pass_hash as ph
import backend.logic.calculation.ects_calculate as calcECTS
import backend.logic.calculation.calculation as calc
import backend.logic.calculation.study_plan_avrg_calculate as calcAverage
import backend.logic.module.create_study_plan as createStPl
import backend.logic.module.add_module as addModule
import backend.logic.module.get_passed_flag as passedFlag
import backend.logic.information.get_three_top as top3
import backend.logic.module.delete_module as deleteModule
import backend.logic.module.edit_module as editModule

from backend.logic.user.user import User
import backend.logic.constants as const


# Define database paths and directories
basedir = os.getcwd()
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Set up Flask application
app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY']='my_secret_key'

# Define constants
TOKEN_EXPIRATION_TIME = 10800
TOKEN_SECRET_KEY = 'your_token_secret_key'
INACTIVITY_TIMEOUT = 1500

# Set up Flask-Login
login_manager = LoginManager(app)
login_manager.login_view = '/'

# Set up token serializer
token_serializer = Serializer(TOKEN_SECRET_KEY)

# Define the user loader function for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    user = getUser.get_user_info(user_id, True)

    if user:
        return User(user)
    else:
        return None

# Set up a before request handler to check user activity
@app.before_request
def before_request():

    if('user_id' in session):
        if request.endpoint and request.endpoint not in ['static']:
            elapsed_time = datetime.now(ZoneInfo('UTC')) - session.get('last_activity', datetime.now(ZoneInfo('UTC')))
            if elapsed_time.total_seconds() > INACTIVITY_TIMEOUT:
                session.pop('user_id')
                logout_user()   
                return redirect(url_for('index'))
            else:     
                session['last_activity'] = datetime.now(ZoneInfo('UTC'))



# index.html
@app.route('/') 
def index():
    return render_template('index.html') 

# login.html
@app.route('/login', methods=['POST'])
def login():
    if request.method == 'POST':
        form_data = request.form.to_dict()       
        user_id = getUserID.get_user_id_by_first_name(form_data['usernamelogin'], db_path)
        hashed_pass = ph.hash_password(form_data['passwordlogin'])
        if(user_id):
            usr = getUser.get_user_info(user_id, True)
            user = User(usr)
        else:
            return jsonify({'error': 'die eingegebenen Zugangsdaten sind nicht korrekt!', 'errorCode': 401, 'title': 'Fehlerhafte Zugangsdaten'}), 401
        if user and user.username == form_data['usernamelogin'] and user.password == hashed_pass and user.valid_flag:
            login_user(user)
            session['user_id'] = user_id
            session['last_activity'] = datetime.now(ZoneInfo('UTC'))
            token = token_serializer.dumps({'user_id': user.id})
            return jsonify({'token': token})
        else:
            return jsonify({'error': 'die eingegebenen Zugangsdaten sind nicht korrekt!', 'errorCode': 401, 'title': 'Fehlerhafte Zugangsdaten'}), 401

# dashboard.html
@app.route('/dashboard')
@login_required
def dashboard():
    token = request.args.get('token')
    if token:
        try:
            data = token_serializer.loads(token, max_age=TOKEN_EXPIRATION_TIME)
            #data = token_serializer.loads(token)
            user_id = data['user_id']
            progress_value = 0
            gold_module = ''
            gold_point = ''
            silver_module = ''
            silver_point = ''
            bronze_module = ''
            bronze_point = ''

            if current_user.id == user_id:
                # Token is valid
                study_plan = getSPlan.get_studyPlan_info(current_user.id,0)
                if(study_plan['studyPlan_id'] and len(studyPlanModule.get_all_modules_studyPlan(study_plan['studyPlan_id'])) !=0):
                    #study_plan['ects'] = calcECTS.calculate_ects_sum_studyPlan(study_plan['studyPlan_id'])
                    study_plan['ects'] = calcECTS.calculate_ects_sum(study_plan['studyPlan_id'])
                    progress_value = int((study_plan['ects'] / 180)*100)
                    top_module = top3.get_top_three_modules(study_plan['studyPlan_id'])
                    gold_module = top_module['gold_module']
                    gold_point = top_module['gold_point']
                    silver_module = top_module['silver_module']
                    silver_point = top_module['silver_point']
                    bronze_module = top_module['bronze_module']
                    bronze_point = top_module['bronze_point']
                return render_template('dashboard.html', user_vorname = current_user.first_name, mean_point = study_plan['average_point'], \
                                       mean_percent = study_plan['average_percentage'], ects = study_plan['ects'], progress_value = progress_value, \
                                         gold_module=gold_module, gold_note=gold_point, silver_module=silver_module,silver_note=silver_point, \
                                            bronze_module=bronze_module, bronze_note=bronze_point ) 
            else:
                error = {}
                error['errorTitle'] = 'Benutzer-Fehler'
                error['errorCode'] = 401
                error['message'] = 'Ungültige Token!'
                error['routing'] = '/'
                return render_template('error.html', error=error)
            
        except SignatureExpired:
            # Token is expired
            session.pop('user_id')
            logout_user()
            error = {}
            error['errorTitle'] = 'Benutzer-Fehler'
            error['errorCode'] = 401
            error['message'] = 'Token abgelaufen!'
            error['routing'] = '/'
            return render_template('error.html', error=error)     
        except BadSignature:
            # Token is invalid
            session.pop('user_id')
            logout_user()
            error = {}
            error['errorTitle'] = 'Benutzer-Fehler'
            error['errorCode'] = 401
            error['message'] = 'Token ungülig!'
            error['routing'] = '/'
            return render_template('error.html', error=error)                 
    else:
        # No token provided
        error = {}
        error['errorTitle'] = 'Benutzer-Fehler'
        error['errorCode'] = 401
        error['message'] = 'Kein Token vorhanden!'
        error['routing'] = '/'
        return render_template('error.html', error=error)
    

# add_module_container and module catalog
@app.route('/dashboard/<containerId>', methods=['GET'])
@login_required
def list_module(containerId):

    is_theoretical = 0
    studyPlan_module = []
    module_list = gMN.get_module_names()
    filtered_module_list = getFiltered.get_filtered_modules()

    if(containerId=="addnote-section" or containerId=="note-section"):
        if(containerId=="addnote-section"):
            is_theoretical = 1
        studyPlan = getSPlan.get_studyPlan_info(current_user.id, is_theoretical)
        if(studyPlan['studyPlan_id']):
            studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan['studyPlan_id'])
            if(len(studyPlan_module)!=0):
                module_list = gMN.get_excepted_module_names(studyPlan['studyPlan_id'])
                studyPlan['ects'] = calcECTS.calculate_ects_sum(studyPlan['studyPlan_id'])
        return jsonify({'options': module_list, 'studyPlan': studyPlan, 'studyPlan_module': studyPlan_module})
    elif(containerId=='modulkatalog-section'):
        return jsonify(filtered_module_list)

# module info-box
@app.route('/get_module_info/<moduleName>', methods=['GET'])
@login_required
def get_modul_info(moduleName):
    moduleInfo = gmI.get_modul_info(moduleName)
    return jsonify(moduleInfo)

# user info-box
@app.route('/get_user_info', methods=['GET'])
@login_required
def get_user_info():
    userInfo = {}
    userInfo['name'] = current_user.name
    userInfo['first_name'] = current_user.first_name
    if(current_user.gender.lower() == 'male'):
        userInfo['gender'] = 'Männlich'
    elif(current_user.gender.lower() == 'female'):
        userInfo['gender'] = 'Weiblich'
    else:
        userInfo['gender'] = 'Andere'
    userInfo['course_of_study'] = getFaculty.get_course_name(current_user.course_of_study_id, db_path)
    return jsonify(userInfo)

# document.html
@app.route('/pdf_export', methods = ['POST'])
@login_required 
def pdf_export():
    if request.method == 'POST':
        form_data = request.form.to_dict()       
        studyPlan = getSPlan.get_studyPlan_info(current_user.id, int(form_data['is_theoretical']))
        studyPlan['ects'] = calcECTS.calculate_ects_sum(studyPlan['studyPlan_id'])
        studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan['studyPlan_id'])
        if(int(form_data['is_theoretical'])==1):
            title = 'Dein Studienplan'
        else:
            title = 'Deine Leistungsübersicht'

        # windows systemen - local
        config = pdfkit.configuration(wkhtmltopdf=r'C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe')
        #linux-systemen - server
        #config = pdfkit.configuration(wkhtmltopdf='/usr/bin/wkhtmltopdf')
        html_content =  render_template('document.html', title=title,last_name=current_user.name,first_name=current_user.first_name,\
                                        study_program=getFaculty.get_course_name(current_user.course_of_study_id, db_path),\
                                            modules=studyPlan_module,average_point=studyPlan['average_point'],average_percentage=studyPlan['average_percentage'],\
                                                ects_sum=studyPlan['ects'])
        
        pdf_data = pdfkit.from_string(html_content, False, configuration=config, options={'disable-local-file-access': None})
        response = make_response(pdf_data)
        response.headers['Content-Type'] = 'application/pdf'
        response.headers['Content-Disposition'] = 'inline; filename=output.pdf'

        return response

# modulecatalog
@app.route('/dashboard/get_modules', methods=['GET'])
@login_required
def get_modules():
    modules = gMN.get_module_names()
    return jsonify({'modules': modules})

# add_note
@app.route('/add_note', methods=['POST'])
@login_required
def addNote():
    if request.method == 'POST':
        form_data = request.form.to_dict()       

        if((form_data['module_name'] != 'Reflexionsgespräch') and (form_data['module_name'] == '' or form_data['note'] == '')):
            return jsonify({'error': 'Modulname oder Note darf nicht leer sein!', 'errorCode': 1, 'title': 'Eingabe-Fehler', \
                        'info': [] }), 1
        
        if(getSPID.get_studyPlan_id(current_user.id,int(form_data['is_theoretical']))==None):
            createStPl.create_study_plan(current_user.id,int(form_data['is_theoretical']))

        studyPlan_id = getSPID.get_studyPlan_id(current_user.id,int(form_data['is_theoretical']))
        
        if(calcECTS.calculate_ects_sum_studyPlan(studyPlan_id) >= 180):
            return jsonify({'error': '180 ECTS vorhanden! Bitte erst Module entfernen, um neues hinzufügen zu können!', 'errorCode': 0, 'title': 'ECTS-Fehler', \
                        'info': [] }), 0
        
        module_code = getModulCode.get_module_code_by_name(form_data['module_name'], db_path)

        if(getUngraded.get_ungraded_flag_by_module_code(module_code,db_path)==1):
            if(form_data['note'].upper()=='BE' or form_data['note'].upper()=='NBE' or form_data['note'] == ''):
                grade_point = 0.0
                grade_percentage = 0
            else:
                return jsonify({'error': 'Falsche Noteneingabe für unbenotetes Modul! (BE-NBE)', 'errorCode': 50, 'title': 'Eingabe-Fehler', \
                        'info': [] }), 50
        else:
            try:
                if(isinstance(int(form_data['note']), int)):
                    if(int(form_data['note']) >=0 and int(form_data['note']) <=100):
                        grade_percentage = int(form_data['note'])
                        grade_point = calc.convert_point(grade_percentage)
                    else:
                        return jsonify({'error': 'Falsche Noteneingabe für benotetes Modul! (0-100)', 'errorCode': 51, 'title': 'Eingabe-Fehler', \
                                'info': [] }), 51
            except:
                return jsonify({'error': 'nicht-numerische Eingabe für benotetes Modul', 'errorCode': 52, 'title': 'Eingabe-Fehler', \
                        'info': [] }), 52
    
        if(form_data['note'].upper()=='NBE' and form_data['module_name'] != 'Reflexionsgespräch'):
            value = addModule.add_module_in_studyPlan(studyPlan_id,form_data['module_name'],grade_percentage,grade_point,0)
        else:
            value = addModule.add_module_in_studyPlan(studyPlan_id,form_data['module_name'],grade_percentage,grade_point)

        if(value == const.MODULE_ADD_SUCCESS):
            studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan_id)
            average = calcAverage.avarage_calculate(studyPlan_module)
            insertSP.insert_into_studyplan(current_user.id,int(form_data['is_theoretical']),average[0],average[1],db_path)
            return jsonify({'message': 'SUCCESSFULL'})
        elif(value == const.SAME_MODULE_ERROR):
            return jsonify({'error': 'Das gleiche Modul im StudyPlan vorhanden!', 'errorCode': 68, 'title': 'Modul-Fehler', \
                    'info': [] }), 68            
        elif(type(value) is tuple):
            if(value[0]==const.INTERNSHIP_AVAILABLE):
                error = 'Wahlpflicht Praktikum im Studyplan vorhanden!'
                error_code = const.INTERNSHIP_AVAILABLE
                title = "Modul-Fehler"
                info = [getModulName.retrieve_module_name([value[1]['module_internship']], db_path)]
            elif(value[0]==const.MAIN_SEMESTER_CHECK_NOT_OK):
                error = '4 von folgenden 6 Module und 60 ECTS sind erforderlich!'
                error_code = const.MAIN_SEMESTER_CHECK_NOT_OK
                title = "Voraussetzung-Fehler"
                info = value[1]['six_modules']
            elif(value[0]==const.BACHELOR_WORK_NOT_APPROVED):
                error = 'Für Bachelor-Arbeit sind alle Module und mindestens 165 ECTS erforderlich!'
                error_code = const.BACHELOR_WORK_NOT_APPROVED
                title = "Voraussetzung-Fehler"                
                info = []
            elif(value[0]==const.REQUIRED_MODULES_NOT_AVAILABLE):
                error = 'Folgende Modul(e) sind erforderlich!'
                error_code = const.REQUIRED_MODULES_NOT_AVAILABLE
                title = "Voraussetzung-Fehler"                   
                info = value[1]               
            else:
                error = 'Unbekannter Fehler!'
                error_code = 'Unbekannter Fehler!'
                title = 'Unbekannter Fehler!'                
                info = []
            return jsonify({'error': error, 'errorCode': error_code, 'title': title, \
                    'info': info }), error_code
        else:
            return jsonify({'error': 'DB-Fehler! Bitte später versuchen!', 'errorCode': 500, 'title': 'Datenbank-Fehler', \
                    'info': [] }), 500

# delete note
@app.route('/delete_note', methods=['POST'])
@login_required
def delete_note():
    if request.method == 'POST':
        form_data = request.form.to_dict()       
        studyPlan_id = getSPID.get_studyPlan_id(current_user.id,int(form_data['is_theoretical']))
        value = deleteModule.delete_module(studyPlan_id,form_data['module_code'])
        if(value == True):
            studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan_id)
            if(len(studyPlan_module)!=0):
                average = calcAverage.avarage_calculate(studyPlan_module)
            else:
                average = []
                average.append(0.0)
                average.append(0)
                
            insertSP.insert_into_studyplan(current_user.id,int(form_data['is_theoretical']),average[0],average[1],db_path)
            return jsonify({'message': 'SUCCESSFULL'})
        elif(value == const.BACHELOR_WORK_AVAILABLE):
            error = 'Bachelor-Arbeit in Studienplan! Module können nicht entfernt werden!'
            error_code = const.BACHELOR_WORK_AVAILABLE
            title = "Voraussetzung-Fehler"
            info = []
        elif(value == const.MAIN_SEMESTER_DANGER):
            error = 'Mindestens ein Modul von Hauptsemester im Studienplan. Modul kann nicht entfernt werden!'
            error_code = const.MAIN_SEMESTER_DANGER
            title = "Voraussetzung-Fehler"
            info = []
        elif(value == const.REQUIREMENT_MODULE_AVALIABLE):
            error = 'Modul ist mindestens für ein anderes Modul vorausgesetzt. Modul kann nicht entfernt werden!'
            error_code = const.REQUIREMENT_MODULE_AVALIABLE
            title = "Voraussetzung-Fehler"
            info = []
        else:
            error = 'Unbekannter Fehler!'
            error_code = 'Unbekannter Fehler!'
            title = 'Unbekannter Fehler!'                
            info = []
        print(error)
        print(error_code)
        print(title)
        print(info)
        return jsonify({'error': error, 'errorCode': error_code, 'title': title, 'info': info }), error_code

# delete all notes
@app.route('/delete_all_note', methods=['POST'])
@login_required
def delete_all_note():
    if request.method == 'POST':
        form_data = request.form.to_dict()       
        studyPlan_id = getSPID.get_studyPlan_id(current_user.id,int(form_data['is_theoretical']))
        if(deleteAllNote.delete_all_studyplan_module_entries(studyPlan_id,db_path)):
            insertSP.insert_into_studyplan(current_user.id,int(form_data['is_theoretical']),0,0,db_path)
            return jsonify({'message': 'SUCCESSFULL'})
        else:
            return jsonify({'error': 'DB-Fehler! Bitte später versuchen!', 'errorCode': 500, 'title': 'Datenbank-Fehler', \
                    'info': [] }), 500
                
# update note
@app.route('/update_note', methods=['POST'])
@login_required
def update_note():
    if request.method == 'POST':
        form_data = request.form.to_dict()       

        if(form_data['module_update'] == ''):
            return jsonify({'error': 'Note darf nicht leer sein!', 'errorCode': 1, 'title': 'Eingabe-Fehler', \
                    'info': [] }), 1
        
        studyPlan_id = getSPID.get_studyPlan_id(current_user.id,int(form_data['is_theoretical']))

        if(int(form_data['is_ungraded'])==1):
            if(form_data['module_update'].upper()=='BE' or form_data['module_update'].upper()=='NBE'):
                grade_point = 0.0
                grade_percentage = 0
            else:
                return jsonify({'error': 'Falsche Noteneingabe für unbenotetes Modul! (BE-NBE)', 'errorCode': 2, 'title': 'Eingabe-Fehler', \
                        'info': [] }), 2
        else:
            try:
                if(isinstance(int(form_data['module_update']), int)):
                    if(int(form_data['module_update']) >=0 and int(form_data['module_update']) <=100):
                        grade_percentage = int(form_data['module_update'])
                        grade_point = calc.convert_point(grade_percentage)
                    else:
                        return jsonify({'error': 'Falsche Noteneingabe für benotetes Modul! (0-100)', 'errorCode': 3, 'title': 'Eingabe-Fehler', \
                                'info': [] }), 3
            except:
                return jsonify({'error': 'nicht-numerische Eingabe für benotetes Modul', 'errorCode': 4, 'title': 'Eingabe-Fehler', \
                        'info': [] }), 4
        
        if(int(form_data['is_ungraded'])==1):
            if((passedFlag.get_passed_flag(studyPlan_id,form_data['module_code'])==1 and form_data['module_update'].upper() == 'BE') or \
               (passedFlag.get_passed_flag(studyPlan_id,form_data['module_code'])==0 and form_data['module_update'].upper() == 'NBE') or \
                studyPlan_id,form_data['module_code'] == '9000001'):
                return jsonify({'message': 'SUCCESSFULL'})
            else:
                if(form_data['module_update'].upper() == 'BE'):
                    passed_flag = 1
                else:
                    passed_flag = 0 
        else: 
            if(getGradePercent.get_grade_percentage_by_module_and_studyplan(studyPlan_id, form_data['module_code'], db_path) == grade_percentage):
                return jsonify({'message': 'SUCCESSFULL'})
            else:
                if(grade_percentage >= 50):
                    passed_flag = 1
                else: 
                    passed_flag = 0
        value = editModule.update_module(studyPlan_id,form_data['module_code'],grade_point, grade_percentage,passed_flag)
        if(value==True):
            studyPlan_module = studyPlanModule.get_all_modules_studyPlan(studyPlan_id)
            average = calcAverage.avarage_calculate(studyPlan_module)
            insertSP.insert_into_studyplan(current_user.id,int(form_data['is_theoretical']),average[0],average[1],db_path)
            return jsonify({'message': 'SUCCESSFULL'})
        elif(value == const.BACHELOR_WORK_AVAILABLE):
            error = 'Bachelor-Arbeit in Studienplan! Module können nicht als NBE aktualisiert werden!'
            error_code = const.BACHELOR_WORK_AVAILABLE
            title = "Voraussetzung-Fehler"
            info = []
        elif(value == const.MAIN_SEMESTER_DANGER):
            error = 'Mindestens ein Modul von Hauptsemester im Studienplan. Modul kann nicht als NBE aktualisiert werden!'
            error_code = const.MAIN_SEMESTER_DANGER
            title = "Voraussetzung-Fehler"
            info = []
        elif(value == const.REQUIREMENT_MODULE_AVALIABLE):
            error = 'Modul ist mindestens für ein anderes Modul vorausgesetzt. Modul kann nicht als NBE aktualisiert werden!'
            error_code = const.REQUIREMENT_MODULE_AVALIABLE
            title = "Voraussetzung-Fehler"
            info = []
        else:
            error = 'Unbekannter Fehler!'
            error_code = 'Unbekannter Fehler!'
            title = 'Unbekannter Fehler!'                
            info = []
        return jsonify({'error': error, 'errorCode': error_code, 'title': title, 'info': info }), error_code
        
# Logout route
@app.route('/logout')
@login_required
def logout():
    session.pop('user_id')
    logout_user()   
    return redirect(url_for('index'))        
        
# register.html
@app.route('/register', methods=['GET'])
def register():
    studiengang_list = cos.get_courses()
    return jsonify({'options': studiengang_list})

# submit register form
@app.route('/submit', methods=['POST']) 
def submit():
    if request.method == 'POST':

        form_data = request.form.to_dict()       
        value = cac.create_account(form_data,'user')
        if(value == const.DB_INSERT_ERROR):
            return jsonify({'error': 'Fehler aufgetreten! Bitte später versuchen!', 'errorCode': 500, 'title': 'Datenbank-Fehler'}), 500
        elif(value == const.USER_EXIST):
            return jsonify({'error': 'Benutzer ist bereits vorhanden!', 'errorCode': 409, 'title': 'Benutzer-Existenz-Konflikt'}), 409
        else:
            return jsonify({'message': 'SUCCESSFULL REGISTRATION'}) 
        
# error.html
@app.route('/error')
def error():
    error_data = request.args.get('data', '{}')
    decoded_data = json.loads(error_data)
    return render_template('error.html', error=decoded_data)

# error handler for 404
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(port=8000,debug=True)