# test script for delition of entry in university
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

# Die Datensätze mit university_id 4, 5 löschen - falls vorhanden 
university_ids_to_delete = [4,5]

from del_entry_uni import delete_university_by_id

# Call the function delete_university_by_id with the corresponding university_id
for university_id in university_ids_to_delete:
    delete_university_by_id(university_id, db_path)