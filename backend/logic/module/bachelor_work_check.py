import os

import backend.db_interface.check_module_studyPlan as checkModuleSP
import backend.logic.module.get_passed_flag as getPassed
import backend.logic.calculation.ects_calculate as calcECTS
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

target_ects = 165
bachelor_work = 'CS3006'
compulsary_modules_list = ['CS1013', 'CS1014', 'CS1028', 'MN1007', 'MN1008', \
                           'CS1016', 'CS1017', 'BA1004', 'SK1005', 'MN1009', 'CS1024', \
                            'CS1018', 'CS1019', 'CS1020', 'CS1021', 'MN1017', \
                                'CS1022', 'CS1023', 'SK1007', \
                                    'BA1005', 'CS1025', \
                                       'CS3004', 'CS3005',]
internship_list = ['CS2021', 'CS2011', 'CS2023', 'CS2015', 'II1006']

def bachelor_work_requirements_check(studyPlan_id):
    required_modules = []
    req_dic = {}
    internship = 0

    for module in compulsary_modules_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==0 or \
           getPassed.get_passed_flag(studyPlan_id,module) == 0):
                required_modules.append(module)
    req_dic['required_modules'] = required_modules

    for module in internship_list:
        if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, module, db_path)==1 and \
           getPassed.get_passed_flag(studyPlan_id,module) == 1 ):
            internship = 1
            break
    req_dic['internship'] = internship

    #sum_ects = calcECTS.calculate_ects_sum_studyPlan(studyPlan_id)
    sum_ects = calcECTS.calculate_ects_sum(studyPlan_id)
    if(sum_ects<target_ects):
        req_dic['required_ects'] = target_ects-sum_ects
    else:
        req_dic['required_ects'] = 0

    if(len(required_modules)==0 and internship == 1 and req_dic['required_ects'] == 0):
        return const.BACHELOR_WORK_APPROVED, req_dic
    else:
        return const.BACHELOR_WORK_NOT_APPROVED, req_dic
    
def bachelor_work_backward_check(studyPlan_id):
    if(checkModuleSP.check_entry_in_studyplan_module(studyPlan_id, bachelor_work, db_path)==1):
        return const.BACHELOR_WORK_AVAILABLE
    else:
        return const.BACHELOR_WORK_NOT_AVAILABLE


    
    
        

    
    


