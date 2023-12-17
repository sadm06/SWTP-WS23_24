import sqlite3

# Verbindung zur Datenbank herstellen (oder eine neue erstellen)
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()

# Tabelle User erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User (
        user_id INTEGER PRIMARY KEY NOT NULL,
        studyPlan_id INTEGER NOT NULL,
        course_of_study INTEGER NOT NULL,
        module INTEGER NOT NULL,
        name CHAR(30),
        first_name CHAR(30),
        gender CHAR(30),
        username CHAR(30),
        user_email CHAR(30),              
        bachelor_flag INTEGER,
        master_flag INTEGER,
        pass_hash CHAR(200) NOT NULL,
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id),
        FOREIGN KEY (course_of_study) REFERENCES Course(course_of_study_id),
        FOREIGN KEY (module) REFERENCES Grade(module_id),
        FOREIGN KEY (pass_hash) REFERENCES User_password(pass_hash)
    )
''')

# Tabelle User_StudyPlan erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User_StudyPlan (
        user_id INTEGER NOT NULL,
        studyPlan_id INTEGER NOT NULL,
        PRIMARY KEY (user_id, studyPlan_id),
        FOREIGN KEY (user_id) REFERENCES User(user_id),
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id)
    )
''')

# Tabelle User_Module erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User_Module (
        user_id INTEGER NOT NULL,
        module_id INTEGER NOT NULL,
        PRIMARY KEY (user_id, module_id),
        FOREIGN KEY (user_id) REFERENCES User(user_id),
        FOREIGN KEY (module_id) REFERENCES Grade(module_id)
    )
''')

# Tabelle User_Course_of_study erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User_Course_of_study (
        user_id INTEGER NOT NULL,
        course_of_study_id INTEGER NOT NULL,
        PRIMARY KEY (user_id, course_of_study_id),
        FOREIGN KEY (user_id) REFERENCES User(user_id),
        FOREIGN KEY (course_of_study_id) REFERENCES Course(course_of_study_id)
    )
''')

# Tabelle StudyPlan erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS StudyPlan (
        studyPlan_id INTEGER PRIMARY KEY NOT NULL,
        module_id INTEGER NOT NULL,
        course_of_study_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        grade_id INTEGER NOT NULL,
        is_theoretical INTEGER,
        number_of_plan INTEGER, 
        FOREIGN KEY (module_id) REFERENCES Grade(module_id),
        FOREIGN KEY (course_of_study_id) REFERENCES Course(course_of_study_id),
        FOREIGN KEY (user_id) REFERENCES User(user_id),
        FOREIGN KEY (grade_id) REFERENCES Grade(grade_id)
    )
''')

# Tabelle Grade erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Grade (
        grade_id INTEGER PRIMARY KEY NOT NULL,
        module_id INTEGER NOT NULL,
        grade_point_average_id INTEGER NOT NULL,
        grade_points INTEGER,
        grade_percentage INTEGER,
        passed_flag INTEGER,
        date DATE,
        FOREIGN KEY (module_id) REFERENCES Module(module_id),
        FOREIGN KEY (grade_point_average_id) REFERENCES Grade_point_average(grade_average_id)
    )
''')

# Tabelle Grade_point_average erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Grade_point_average (
        grade_average_id INTEGER PRIMARY KEY NOT NULL,
        studyPlan_id INTEGER NOT NULL,
        grade_id INTEGER NOT NULL,
        grade_average INTEGER,
        weighting INTEGER,
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id),
        FOREIGN KEY (grade_id) REFERENCES Grade(grade_id)
    )
''')

# Tabelle History erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS History (
        history_id INTEGER PRIMARY KEY NOT NULL,
        studyPlan_id INTEGER NOT NULL,
        timestamp TIME,
        datestamp DATE,
        history_user_id INTEGER NOT NULL,
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id),
        FOREIGN KEY (history_user_id) REFERENCES User(user_id)
    )
''')

# Tabelle Role erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Role (
        role_id INTEGER PRIMARY KEY NOT NULL,
        user_id INTEGER NOT NULL,
        is_admin INTEGER NOT NULL,
        is_guest INTEGER NOT NULL,
        is_user INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES User(user_id)
    )
''')

# Tabelle University erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS University (
        university_id INTEGER PRIMARY KEY NOT NULL,
        course_of_study_id INTEGER NOT NULL,
        land CHAR(30) NOT NULL,
        university_type CHAR(30) NOT NULL,
        address CHAR(60) NOT NULL,
        name CHAR(30) NOT NULL,
        FOREIGN KEY (course_of_study_id) REFERENCES Course(course_of_study_id)
    )
''')

# Tabelle University_Course_of_study erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS University_Course_of_study (
        course_of_study_id INTEGER NOT NULL,
        university_id INTEGER NOT NULL,
        PRIMARY KEY (course_of_study_id, university_id),
        FOREIGN KEY (course_of_study_id) REFERENCES Course(course_of_study_id),
        FOREIGN KEY (university_id) REFERENCES University(university_id)
    )
''')

# Tabelle Module erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Module (
        module_id INTEGER PRIMARY KEY NOT NULL,
        course_of_study_id INTEGER NOT NULL,
        module_requirements_id INTEGER NOT NULL,
        studyPlan_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        grade_id INTEGER NOT NULL,
        ss_flag INTEGER,
        ws_flag INTEGER,
        ects INTEGER,
        sws INTEGER,
        module_name CHAR(30) NOT NULL,
        date DATE NOT NULL,
        profForename CHAR(30),
        profSurname CHAR(30), 
        profTitle CHAR(30),
        moduleCode CHAR(30),      
        FOREIGN KEY (course_of_study_id) REFERENCES Course_of_study(course_of_study_id),
        FOREIGN KEY (module_requirements_id) REFERENCES Module_requirements(module_requirements_id),
        FOREIGN KEY (studyPlan_id) REFERENCES StudyPlan(studyPlan_id),
        FOREIGN KEY (user_id) REFERENCES User(user_id),
        FOREIGN KEY (grade_id) REFERENCES Grade(grade_id)
    )
''')

# Tabelle Module_requirements erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Module_requirements (
        module_requirements_id INTEGER PRIMARY KEY NOT NULL,
        module_id INTEGER NOT NULL,
        module_required CHAR(30) NOT NULL,
        FOREIGN KEY (module_id) REFERENCES Module(module_id)
    )
''')

# Tabelle Course_of_study erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Course_of_study (
        course_of_study_id INTEGER PRIMARY KEY NOT NULL,
        user_id INTEGER NOT NULL,
        module_id INTEGER NOT NULL,
        university_id INTEGER NOT NULL,
        course_of_study_id_parent INTEGER NOT NULL,
        name CHAR(30) NOT NULL,
        degree CHAR(30) NOT NULL,
        etc_total INTEGER NOT NULL,
        number_modules INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES User(user_id),
        FOREIGN KEY (module_id) REFERENCES Module(module_id),
        FOREIGN KEY (university_id) REFERENCES University(university_id),
        FOREIGN KEY (course_of_study_id) REFERENCES Course_of_study(course_of_study_id)
    )
''')

# Tabelle Course_of_study_module erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Course_of_study_module (
        course_of_study_id INTEGER NOT NULL,
        module_id INTEGER NOT NULL,
        PRIMARY KEY (course_of_study_id, module_id),
        FOREIGN KEY (course_of_study_id) REFERENCES Course_of_study(course_of_study_id),
        FOREIGN KEY (module_id) REFERENCES Module(module_id)
    )
''')

# Tabelle User_password erstellen
cursor.execute('''
    CREATE TABLE IF NOT EXISTS User_password (
        pass_hash CHAR(200) PRIMARY KEY NOT NULL,
        user_id INT NOT NULL,
        date DATE NOT NULL,
        valid_flag INT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES User(user_id)
    )
''')


# Datenbankänderungen speichern und Verbindung schließen
conn.commit()
conn.close()
