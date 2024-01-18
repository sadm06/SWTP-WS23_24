import os

import backend.logic.calculation.calculation as calc
import backend.db_interface.get_modul_ungraded_flag as isU
import backend.db_interface.get_module_ects as ects

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# calculate the avarage of module in a study plan and return average_point and average_percentage
# skip the ungraded modules
# append points and percentages of graded modules in corresponding lists
# append the ects of graded modules in corresponding list
# input list of modul_dictionaries in a study plan

def avarage_calculate(study_plan_module):

    # get all modules in study plan as dictionary
    #study_plan = spM.get_all_modules_studyPlan(study_plan_id)

    grade_point_list = []
    grade_percentage_list = []
    ects_list = []

    for dic in study_plan_module:
        if(isU.get_ungraded_flag_by_module_code(dic['modul_code'], db_path)==1):
            continue
        else:
            grade_point_list.append(dic['grade_point'])
            grade_percentage_list.append(dic['grade_percentage'])
            ects_list.append(ects.get_ects(dic['modul_code'], db_path))
    av_point = calc.calculate_weighted_mean(grade_point_list,ects_list)
    av_percent = calc.calculate_weighted_mean(grade_percentage_list,ects_list,'p')

    return av_point, av_percent