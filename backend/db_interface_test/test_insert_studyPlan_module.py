# test script to insert into a Module in StudyPlan_Module
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from insert_studyPlan_module import insert_into_studyplan_module

# sample data for insertion of a Module in StudyPlan_Module
studyplan_id = 2
module_code = 'CS1023'
grade_point = 1.99
grade_percentage = 100
pass_flag = 1

# call insert_into_studyplan_module function to insert values into table 
insert = insert_into_studyplan_module(studyplan_id, module_code, grade_point, grade_percentage, pass_flag, db_path)

# processing result
if insert:
    print(f"Erfolgreich Eintrag für Modul {module_code} zur Tabelle 'StudyPlan_Module' hinzugefügt.")
else:
    print(f"Fehler beim Hinzufügen des Eintrags für Modul {module_code}.")