import os
import backend.db_interface.get_module_name_by_code as moduleN
import backend.logic.constants as const

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def check_modul_req(study_plan_id, modul_code):
    '''
    requiered_modules = get_required_modules(modul_code)
    if(requiered_modules == 0):
        return const.NO_REQUIRED_MODULE
    else:
        not_availble_modules = []
        for module in requiered_modules:
            if(check_modul_is_saved(study_plan_id,module)==0):
                not_availble_modules.append(moduleN.retrieve_module_name(module, db_path))
        
        if(len(not_avalible_modules)==0):
            return const.REQUIERED_MODULE_AVAILABLE
        else:
            return const.REQUIRED_MODULE_NOT_AVAILABLE, not_availble_modules
    '''        
            


