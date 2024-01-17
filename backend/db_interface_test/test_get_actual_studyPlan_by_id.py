import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_actual_studyPlan_by_id import get_actual_studyplan_by_id

# Beispielwert für die studyPlan_id
user_id = 14777

# Aufruf der Funktion und Ausgabe des Eintrags mit der höchsten studyPlan_id für die angegebene user_id und is_theoretical_plan_flag = 0
highest_studyplan = get_actual_studyplan_by_id(user_id, db_path)

if highest_studyplan is not None:
    print(f"Highest StudyPlan for user_id {user_id} with is_theoretical_plan_flag = 0:")
    print(highest_studyplan)
else:
    print(f"Fehler beim Abrufen des höchsten StudyPlans für user_id {user_id} oder kein StudyPlan gefunden.")