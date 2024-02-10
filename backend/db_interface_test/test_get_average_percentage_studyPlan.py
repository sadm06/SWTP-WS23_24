# test script to retrieve the average percentage of a studyplan
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_average_percentage_studyPlan import get_average_percentage_by_studyplan_id

# sample usage
studyplan_id = 21  
average_percentage = get_average_percentage_by_studyplan_id(studyplan_id, db_path)

# process results
if average_percentage is not None:
    print(f"Der Durchschnittsprozentsatz für studyPlan {studyplan_id} beträgt: {average_percentage}")
else:
    print(f"Kein Eintrag gefunden für studyPlan {studyplan_id}")