# Creates the database Studytrackr.db with the tables User, StudyPlan, History
# Course_of_study, Role, Module, Module_requirements, Course_of_study_modules
# StudyPlan_Module, User_Course_of_study, User_password, User_role, User_module 

import sqlite3

# Establish connection to database or create it if it doesn't exist
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()


# Create tables User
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

# Create tables StudyPlan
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

# Create tables History
cursor.execute('''
    CREATE TABLE IF NOT EXISTS History (
        history_id INTEGER PRIMARY KEY NOT NULL, 
        timestamp TIME,
        datestamp DATE,
        studyPlan_id INTEGER,
        user_id INTEGER,
        is_theoretical_plan_flag INTEGER,
        average_point REAL,
        average_percentage INTEGER,                        
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id)
    )
''')

# Create tables Role
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Role (
        role_id INTEGER PRIMARY KEY NOT NULL,
        is_admin INTEGER,
        is_guest INTEGER,
        is_user INTEGER
    )
''')

# Create tables University
cursor.execute('''
    CREATE TABLE IF NOT EXISTS University (
        university_id INTEGER PRIMARY KEY NOT NULL,
        land CHAR(30) NOT NULL,
        university_type CHAR(30) NOT NULL,
        address CHAR(60) NOT NULL,
        name CHAR(30) NOT NULL
    )
''')


# Create tables Module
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


# Create tables Module_requirements
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Module_requirements (
        module_code CHAR(30) NOT NULL,
        module_required CHAR(30) NOT NULL,      
        FOREIGN KEY(module_code) REFERENCES Module(module_code),
        FOREIGN KEY(module_required) REFERENCES Module(module_code)
    )
''')

# Create tables Course_of_study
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

# Create tables Course_of_study_module
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Course_of_study_module (
        course_of_study_id INTEGER,
        module_code CHAR(30),
        PRIMARY KEY (course_of_study_id, module_code),
        FOREIGN KEY (course_of_study_id) REFERENCES Course_of_study(course_of_study_id),
        FOREIGN KEY (module_code) REFERENCES Module(module_code)
    )
''')

# Create tables User_password
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User_password (
        user_id INT PRIMARY KEY NOT NULL,
        pass_hash CHAR(200) NOT NULL,
        date DATE NOT NULL,
        valid_flag INT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES User(user_id)
    )
''')


# Create tables StudyPlan_Module
cursor.execute('''
    CREATE TABLE IF NOT EXISTS StudyPlan_Module (
        studyplan_id INT NOT NULL,
        module_code CHAR(30) NOT NULL,
        grade_point REAL,
        grade_percentage INTEGER,
        pass_flag INT,                     
        date DATE NOT NULL,
        PRIMARY KEY (studyplan_id, module_code),
        FOREIGN KEY (module_code) REFERENCES Module(module_code)
    )
''')

# close connection
conn.commit()
conn.close()
