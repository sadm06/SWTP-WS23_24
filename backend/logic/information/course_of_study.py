import os
import backend.db_interface.print_all_bsc_faculty as bsc
import backend.db_interface.print_all_msc_faculty as msc
import backend.db_interface.print_all_faculty_courseofstudy as allC

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))


# Function to retrieve a list of course of studies based on the diploma type (bachelor, master, or all).
# Input: diploma - 'bachelor' for bachelor courses, 'master' for master courses, or 'all' for all courses.
# Output: List of course of studies based on the specified diploma type.

def get_courses(diploma=all):
    # Check the diploma type and retrieve the corresponding list of courses.
    if(diploma == 'bachelor'):
        return bsc.find_courses_with_degree(db_path)
    elif(diploma == 'master'):
        return msc.find_courses_with_degree(db_path)
    else:
        return allC.find_all_course_names(db_path)
