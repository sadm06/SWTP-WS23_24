import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_func_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db'))
sys.path.append(db_func_path)

from delete_entry_course_of_study import delete_course_by_value

value_to_delete = 456  #Wert, den man löschen möchte

delete_course_by_value(value_to_delete, db_path)
