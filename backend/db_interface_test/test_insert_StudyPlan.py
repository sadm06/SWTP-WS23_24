import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

from insert_StudyPlan import insert_into_studyplan
from get_module_id import retrieve_module_id

# Beispielwerte
module_codes_list = ['CS1028']

module_id = retrieve_module_id(module_codes_list) #convertiert moduleCode zu moduleID
course_of_study_id = 1
user_id = 1
grade_id = 1
is_theoretical = 0  # Beispielwert für is_theoretical (Integer erstzt Boolean)
number_of_plan = 1
# Aufruf der Funktion mit den Beispielwerten
insert_into_studyplan(module_id, course_of_study_id, user_id, grade_id, is_theoretical, number_of_plan, db_path)
