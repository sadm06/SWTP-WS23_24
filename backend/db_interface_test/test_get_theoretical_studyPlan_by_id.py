import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_theoretical_studyPlan_by_id import get_actual_studyplan_by_id


user_id = 14777

# Aufruf der Funktion
studyplan = get_actual_studyplan_by_id(user_id, db_path)

if studyplan is not None:
    print(f"Theoretischer StudyPlan für die user_id {user_id} mit is_theoretical_plan_flag = 0:")
    print(studyplan)
else:
    print(f"Fehler beim Abrufen des StudyPlans für user_id {user_id} oder kein StudyPlan gefunden.")