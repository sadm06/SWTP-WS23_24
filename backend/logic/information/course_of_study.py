import os
import backend.db_interface.print_all_bsc_faculty as bsc
import backend.db_interface.print_all_msc_faculty as msc
import backend.db_interface.print_all_faculty_courseofstudy as allC

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# get the course of studies as list, all-only bachelor or only master

def get_courses(diploma=all):
    if(diploma == 'bachelor'):
        return bsc.find_courses_with_degree(db_path)
    elif(diploma == 'master'):
        return msc.find_courses_with_degree(db_path)
    else:
        return allC.find_all_course_names(db_path)
