import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from insert_StudyPlan import insert_into_studyplan

# Beispielwerte

module_code = 'CS1028'
user_id = 7788
is_theoretical = 0  # Beispielwert für is_theoretical (Integer erstzt Boolean)
average_point = 32.0
average_percentage = 30

# Aufruf der Funktion mit den Beispielwerten
insert_into_studyplan(user_id, is_theoretical, average_point, average_percentage, db_path)
