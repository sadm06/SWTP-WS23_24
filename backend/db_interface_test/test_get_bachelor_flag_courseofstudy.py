# test script to get the bachelor flag of a course of study
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_bachelor_flag_courseofstudy import get_bachelor_flag

#course_of_study_id = 9  # Example value for the course_of_study_id Bioinformatics B.Sc.
course_of_study_id = 10 # Example value for the course_of_study_id Bioinformatics M.Sc.

# call function to get the flag
bachelor_flag = get_bachelor_flag(course_of_study_id, db_path)

# process results
if bachelor_flag is not None:
    if bachelor_flag == 1:
        print(f"Course of Study ID {course_of_study_id}: Flag: {bachelor_flag} = Bachelor")
    else:
        print(f"Course of Study ID {course_of_study_id}: Flag: {bachelor_flag} = Master")
else:
    print("Fehler beim Abrufen der Informationen oder Kurs nicht gefunden.")    
