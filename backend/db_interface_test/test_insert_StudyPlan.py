import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

from insert_StudyPlan import insert_into_studyplan

# Beispielwerte
#studyPlan_id = 0
module_id = 3
course_of_study_id = 1
user_id = 1
grade_id = 1
is_theoretical = 1  # Beispielwert für is_theoretical (Integer erstzt Boolean)
number_of_plan = 1
# Aufruf der Funktion mit den Beispielwerten
insert_into_studyplan(module_id, course_of_study_id, user_id, grade_id, is_theoretical, number_of_plan)
