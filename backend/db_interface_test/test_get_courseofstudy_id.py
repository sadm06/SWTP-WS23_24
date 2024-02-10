# test script to get the course_id for a given course_name
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)


from get_courseofstudy_id import get_course_id_by_name

# 'course_name' ist der Name des gesuchten Studiengangs
course_name = 'Informatik (B.Sc.)' 


# call function to get course_id by course_name
course_id = get_course_id_by_name(course_name, db_path)

# process course_id
if course_id:
    print(f"Die Kurs-ID für '{course_name}' ist: {course_id}")
else:
    print(f"Der Kurs '{course_name}' wurde nicht gefunden.")
