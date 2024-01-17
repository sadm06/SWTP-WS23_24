import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_studyPlan_average_point import get_average_point_by_studyplan_id

studyplan_id = 9 

average_point = get_average_point_by_studyplan_id(studyplan_id, db_path)

average_point_and_percentage = get_average_point_by_studyplan_id(studyplan_id, db_path)

if average_point_and_percentage is not None:
    average_point, average_percentage = average_point_and_percentage
    print(f"Average Point for StudyPlan ID {studyplan_id}: {average_point}")
    print(f"Average Percentage for StudyPlan ID {studyplan_id}: {average_percentage}")
else:
    print("Fehler beim Abrufen von average_point oder Studienplan nicht gefunden.")
