import os

import backend.db_interface.check_module_studyPlan as checkModuleSP
import backend.logic.module.get_passed_flag as getPassed
import backend.logic.calculation.ects_calculate as calcECTS
import backend.logic.constants as const

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Define target ECTS for the bachelor's degree.
target_ects = 165
# Define the bachelor work module code.
bachelor_work = 'CS3006'
# Define lists of compulsory modules, internship, and their status in the study plan.
compulsary_modules_list = ['CS1013', 'CS1014', 'CS1028', 'MN1007', 'MN1008', \
                           'CS1016', 'CS1017', 'BA1004', 'SK1005', 'MN1009', 'CS1024', \
                            'CS1018', 'CS1019', 'CS1020', 'CS1021', 'MN1017', \
                                'CS1022', 'CS1023', 'SK1007', \
                                    'BA1005', 'CS1025', \
                                       'CS3004', 'CS3005',]
internship_list = ['CS2021', 'CS2011', 'CS2023', 'CS2015', 'II1006']

# Function to check the requirements for the bachelor work.
# Output: Constants indicating approval or specific error codes.
def bachelor_work_requirements_check(studyPlan_id):
    required_modules = []
    req_dic = {}
    internship = 0

    # Check compulsory modules.
    for module in compulsary_modules_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==0 or \
           getPassed.get_passed_flag(studyPlan_id,module) == 0):
                required_modules.append(module)
    req_dic['required_modules'] = required_modules

    # Check internship.
    for module in internship_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1 and \
           getPassed.get_passed_flag(studyPlan_id,module) == 1 ):
            internship = 1
            break
    req_dic['internship'] = internship

    # Calculate the sum of ECTS in the study plan.
    sum_ects = calcECTS.calculate_ects_sum(studyPlan_id)
    if(sum_ects<target_ects):
        req_dic['required_ects'] = target_ects-sum_ects
    else:
        req_dic['required_ects'] = 0

    # Check if all requirements are met for the bachelor work.
    if(len(required_modules)==0 and internship == 1 and req_dic['required_ects'] == 0):
        return const.BACHELOR_WORK_APPROVED, req_dic
    else:
        return const.BACHELOR_WORK_NOT_APPROVED, req_dic

# Function to check if the bachelor work is available in the study plan.
# Output: Constants indicating availability or specific error codes.
def bachelor_work_backward_check(studyPlan_id):
    if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, bachelor_work, db_path)==1):
        return const.BACHELOR_WORK_AVAILABLE
    else:
        return const.BACHELOR_WORK_NOT_AVAILABLE


    
    
        

    
    


