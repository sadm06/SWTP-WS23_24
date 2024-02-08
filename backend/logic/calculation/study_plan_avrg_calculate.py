import os

import backend.logic.calculation.calculation as calc
import backend.db_interface.get_modul_ungraded_flag as isU
import backend.db_interface.get_module_ects as ects

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to calculate the average grade point and percentage for modules in a study plan,
# excluding ungraded modules.
# Input: study_plan_module - a list of dictionaries representing modules in a study plan.
# Output: Tuple containing average grade point and average percentage for graded modules.

def avarage_calculate(study_plan_module):

    # Initialize lists to store grade points, grade percentages, and ECTS values.
    grade_point_list = []
    grade_percentage_list = []
    ects_list = []

    # Iterate through each module in the study plan.
    for dic in study_plan_module:
         # Check if the module is ungraded; if so, skip it.
        if(isU.get_ungraded_flag_by_module_code(dic['modul_code'], db_path)==1):
            continue
        else:
            # Add grade point, grade percentage, and ECTS values to the corresponding lists.
            grade_point_list.append(dic['grade_point'])
            grade_percentage_list.append(dic['grade_percentage'])
            ects_list.append(ects.get_ects(dic['modul_code'], db_path))

    # Calculate the weighted mean of grade points and percentages based on ECTS values.
    av_point = calc.calculate_weighted_mean(grade_point_list,ects_list)
    av_percent = calc.calculate_weighted_mean(grade_percentage_list,ects_list,'p')
    
    # Return the calculated average grade point and percentage.
    return av_point, av_percent