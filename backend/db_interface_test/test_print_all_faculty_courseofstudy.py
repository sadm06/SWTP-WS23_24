import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from print_all_faculty_courseofstudy import find_all_course_names  # Annahme, dass die neue Funktion so heißt

# Aufruf der Funktion
all_courses = find_all_course_names(db_path)

if all_courses:
    print("Alle Kurse sind:")
    for course in all_courses:
        print(course[0])  # Zugriff auf das erste Element des Tupels (der Kursname)
else:
    print("Keine Kurse gefunden.")
