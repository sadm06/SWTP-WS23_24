# test script to get timestamps and history_id by studyplan_id
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_history_date_time import get_timestamps_and_history_id_by_studyplan_id

# studyPlan from History, where studyPlan_id = 8
studyplan_id = 6

# call function to get timestamps and history_id
result = get_timestamps_and_history_id_by_studyplan_id(studyplan_id, db_path)

# process result
if result:
    # loop through result
    for entry in result:
        history_id, datestamp, timestamp = entry
        print(f"History ID: {history_id}, Datestamp: {datestamp}, Timestamp: {timestamp}")
# if result is empty        
else:
    print(f"Keine Einträge gefunden für die studyPlan_id '{studyplan_id}'.")