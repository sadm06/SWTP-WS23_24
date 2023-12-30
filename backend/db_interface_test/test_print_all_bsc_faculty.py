
import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_all_bsc_faculty import find_courses_with_degree

# Aufruf der Funktion
matching_courses = find_courses_with_degree(db_path)

if matching_courses:
    print("Die passenden Kurse mit dem Abschlussgrad '(B.Sc.)' sind:")
    for course in matching_courses:
        print(course[0])  # Zugriff auf das erste Element des Tupels (der Kursname)
else:
    print("Keine Kurse mit dem Abschlussgrad '(B.Sc.)' gefunden.")