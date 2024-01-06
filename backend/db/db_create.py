# Erstellt die Datenbank Studytrackr mit den angegebenen Tabellen
import sqlite3

# Verbindung zur Datenbank herstellen (oder eine neue erstellen)
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()

# TODO: user_id AUTOINCREMENT

# Tabelle User erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User (
        user_id INTEGER PRIMARY KEY NOT NULL,
        user_email CHAR(30) UNIQUE, 
        username CHAR(30) UNIQUE,       
        name CHAR(30),
        first_name CHAR(30),
        gender CHAR(30),
        bachelor_flag INTEGER,
        role_id INTEGER, 
        course_of_study_id INTEGER, 
        FOREIGN KEY (course_of_study_id) REFERENCES Course_of_study(course_of_study_id),
        FOREIGN KEY (role_id) REFERENCES Role(role_id) 
    )
''')

# TODO: studyPlan_id AUTOINCREMENT

# Tabelle StudyPlan erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS StudyPlan (
        studyPlan_id INTEGER PRIMARY KEY NOT NULL,
        user_id INTEGER, 
        is_theoretical_plan_flag INTEGER,
        average_point REAL,
        average_percentage INTEGER,        
        FOREIGN KEY (user_id) REFERENCES User(user_id) 
    )
''')

# TODO: Das ist zweites Mal geschrieben und fehlt hier user_id

# Tabelle StudyPlan erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS StudyPlan (
        studyPlan_id INTEGER PRIMARY KEY NOT NULL,
        is_theoretical_plan_flag INTEGER,
        average_point REAL,
        average_percentage INTEGER,        
        FOREIGN KEY (user_id) REFERENCES User(user_id) 
    )
''')

# TODO: history_id AUTOINCREMENT

# Tabelle History erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS History (
        history_id INTEGER PRIMARY KEY NOT NULL, 
        timestamp TIME,
        datestamp DATE,
        studyPlan_id INTEGER, 
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id)
    )
''')

# TODO: role_id AUTOINCREMENT

# Tabelle Role erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Role (
        role_id INTEGER PRIMARY KEY NOT NULL,
        is_admin INTEGER,
        is_guest INTEGER,
        is_user INTEGER
    )
''')

# TODO: university_id AUTOINCREMENT

# Tabelle University erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS University (
        university_id INTEGER PRIMARY KEY NOT NULL,
        land CHAR(30) NOT NULL,
        university_type CHAR(30) NOT NULL,
        address CHAR(60) NOT NULL,
        name CHAR(30) NOT NULL
    )
''')


# Tabelle Module erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Module (
        module_code CHAR(30) PRIMARY KEY NOT NULL,    
        ss_flag INTEGER,
        ws_flag INTEGER,
        ungraded_flag INTEGER,       
        ects INTEGER,
        sws INTEGER,
        module_name CHAR(30) NOT NULL,
        date DATE NOT NULL,
        profForename CHAR(30),
        profSurname CHAR(30), 
        profTitle CHAR(30)
    )
''')

# TODO: module_required auch PRIMARY KEY
#       primary keys auch NOT NULL

# Tabelle Module_requirements erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Module_requirements (
        module_code CHAR(30) PRIMARY KEY,
        module_required INTEGER,
        FOREIGN KEY(module_code) REFERENCES Module(module_code),
        FOREIGN KEY(module_required) REFERENCES Module(module_code)
    )
''')

# Tabelle Course_of_study erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Course_of_study (
        course_of_study_id INTEGER PRIMARY KEY NOT NULL,
        university_id INTEGER,  
        name CHAR(30) NOT NULL,
        degree CHAR(30) NOT NULL,
        etc_total INTEGER NOT NULL,
        number_modules INTEGER NOT NULL,
        bachelor_flag INTEGER,
        FOREIGN KEY (university_id) REFERENCES University(university_id)
    )
''')

# Tabelle Course_of_study_module erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Course_of_study_module (
        course_of_study_id INTEGER,
        module_code CHAR(30),
        PRIMARY KEY (course_of_study_id, module_code),
        FOREIGN KEY (course_of_study_id) REFERENCES Course_of_study(course_of_study_id),
        FOREIGN KEY (module_code) REFERENCES Module(module_code)
    )
''')

# Tabelle User_password erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User_password (
        user_id INT PRIMARY KEY NOT NULL,
        pass_hash CHAR(200) NOT NULL,
        date DATE NOT NULL,
        valid_flag INT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES User(user_id)
    )
''')

# TODO: module_code auch PRIMARY KEY

# Tabelle StudyPlan_Module erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS StudyPlan_Module (
        studyplan_id INT PRIMARY KEY NOT NULL,
        module_code CHAR(30),
        grade_point REAL,
        grede_percentage INTEGER,
        pass_flag INT,                     
        date DATE NOT NULL,
        FOREIGN KEY (module_code) REFERENCES Module(module_code)
    )
''')

# Datenbankänderungen speichern und Verbindung schließen
conn.commit()
conn.close()
