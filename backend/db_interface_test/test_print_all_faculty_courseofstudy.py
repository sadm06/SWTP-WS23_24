# test script to print all courses of a faculty
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_all_faculty_courseofstudy import find_all_course_names 

# call the function
all_courses = find_all_course_names(db_path)

# print the result if there are any courses
if all_courses:
    print("Alle Kurse sind:")
    for course in all_courses:
        print(course[0])  # Access to the first element (the course name)
else:
    print("Keine Kurse gefunden.")
