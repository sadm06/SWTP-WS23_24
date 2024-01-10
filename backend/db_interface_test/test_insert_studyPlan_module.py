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

# Beispielaufruf für das Einfügen in StudyPlan_Module
studyplan_id = 2
module_code = 'II1005'
grade_point = 2.99
grade_percentage = 100
pass_flag = 1

insert = insert_into_studyplan_module(studyplan_id, module_code, grade_point, grade_percentage, pass_flag, db_path)

if insert:
    print(f"Erfolgreich Eintrag für Modul {module_code} zur Tabelle 'StudyPlan_Module' hinzugefügt.")
else:
    print(f"Fehler beim Hinzufügen des Eintrags für Modul {module_code}.")