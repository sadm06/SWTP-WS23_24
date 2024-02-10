# test script to print all courses with degree "M.Sc."
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_all_msc_faculty import find_courses_with_degree

# call the function to find all courses with degree "M.Sc."
matching_courses = find_courses_with_degree(db_path)

# print the matching courses or print an error message
if matching_courses:
    print("Die passenden Kurse mit dem Abschlussgrad '(M.Sc.)' sind:")
    for course in matching_courses:
        print(course[0])  # Zugriff auf das erste Element des Tupels (der Kursname)
else:
    print("Keine Kurse mit dem Abschlussgrad '(M.Sc.)' gefunden.")