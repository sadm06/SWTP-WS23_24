# test script for delition of entry in studyplan
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from del_entry_StudyPlan import delete_from_studyplan

# Assumption: Entry with ID '1' is to be deleted
studyPlan_id = '11'

# Call the function delete_from_studyplan with the corresponding entry_id
delete_from_studyplan(studyPlan_id, db_path)
 