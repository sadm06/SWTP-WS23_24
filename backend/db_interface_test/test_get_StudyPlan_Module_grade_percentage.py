# test script to retrieve grade percentage by module and studyplan for a given module and studyplan
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_StudyPlan_Module_grade_percentage import get_grade_percentage_by_module_and_studyplan

# sample input
module_code = "CS1024"  
studyplan_id = 84 

# call function to retrieve grade percentage by module and studyplan for a given module and studyplan
grade_percentage = get_grade_percentage_by_module_and_studyplan(module_code, studyplan_id, db_path)

# process output
if grade_percentage is not None:
    print(f"Notenprozentsatz für Modul {module_code} im StudyPlan {studyplan_id}: {grade_percentage}")
else:
    print(f"Kein Eintrag gefunden für Modul {module_code} im StudyPlan {studyplan_id}")