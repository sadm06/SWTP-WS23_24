import os
import backend.db_interface.check_module_studyPlan as checkModuleSP
import backend.logic.constants as const

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# List of internship modules.
internship_list = ['CS2021', 'CS2011', 'CS2023', 'CS2015', 'CS2012', 'II1006']

# Function to check the availability of an internship module in the study plan.
# Output: Constants indicating availability or specific error codes.
def internship_check(studyPlan_id):
    dic = {}
    dic['internship'] = 0
    dic['module_internship'] = ''

    # Check each internship module in the list.
    for module in internship_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1):
            dic['internship'] = 1
            dic['module_internship'] = module
            break
    # Return the result based on whether an internship module is found.
    if(dic['internship'] == 1):
        return const.INTERNSHIP_AVAILABLE, dic  # Internship available.
    else:
        return const.INTERNSHIP_NOT_AVAILABLE, dic # Internship not available.
                



