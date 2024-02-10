# test script to insert into a new StudyPlan inn table StudyPlan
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

# sample data for insertion of a new StudyPlan
user_id = 1000000000
is_theoretical = 0  # Example value for is_theoretical (integer replaces Boolean)
average_point = 90.0
average_percentage = 90

# call insert_into_studyplan function to insert values into table
result= insert_into_studyplan(user_id, is_theoretical, average_point, average_percentage, db_path)

# processing result 
if result is not False:
    print(f"Eintrag erfolgreich hinzugefügt/aktualisiert. studyPlan_id: {result}")
else:
    print("Fehler beim Hinzufügen/Aktualisieren des Eintrags.")
