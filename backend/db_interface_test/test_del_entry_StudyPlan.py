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

# Annahme: Eintrag mit der ID '1' soll gelöscht werden
studyPlan_id = '11'

# Aufruf der Funktion delete_from_studyplan mit der entsprechenden entry_id
delete_from_studyplan(studyPlan_id, db_path)
 