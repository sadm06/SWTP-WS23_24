import sys, os
from flask import Flask, request, render_template, url_for, redirect

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'backend', 'db', 'Studytrackr.db'))

#DB_Interface Directory
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'backend', 'db_interface'))

#Directory for Password_Functions
password_path = os.path.abspath(os.path.join(basedir, os.pardir, 'backend', 'logic', 'password'))

sys.path.append(db_interface_path)
sys.path.append(password_path)

from insert_User_pass import insert_user_password
from pass_hash import hash_password

app = Flask(__name__)

# index.html
@app.route("/") 
def index():
    return render_template('index.html') 

# login.html
# TODO: from @jane login.html 
@app.route("/login") 
def login(): 
    return render_template('index.html') 
  
# register.html
# TODO: from @william
#       1) user insert
#       2) get user_id   
@app.route('/register', methods=['POST', 'GET']) 
def register(): 
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']

        # print(password)
        hashed_pass = hash_password(password=password)
        # print(hashed_pass)
        insert_user_password(hashed_pass, 9, 1,db_path=db_path)

        return redirect(url_for('login'))
    
    return render_template('index.html')

  
if __name__ == '__main__':
    app.run(debug=True)