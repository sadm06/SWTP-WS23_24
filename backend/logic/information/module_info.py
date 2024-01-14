import os
import backend.db_interface.get_all_moduleNames_ects as gmNE
import backend.db_interface.get_module_code as gmC
import backend.db_interface.get_required_modules as grM

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# get module information to give over frontend
# save as dictionary-list and return this
# 
def get_modul_info():
    dic_list = []    
    for modul_name, ects in gmNE.get_module_info(db_path):
        dic = {}
        dic['module_name'] = modul_name
        dic['ects'] = ects
        dic['module_code'] = gmC.get_module_code_by_name(modul_name,db_path)
        #dic['sws'] = get_module_sws()
        
        # get requirements and concatenate and save these as string
        r = ""
        req_mod = grM.get_module_requirements(dic['module_code'], db_path)
        if(req_mod == None):
            r += 'keine'
        else:
            i = 0
            l = len(req_mod)
            for module in req_mod:
                if(i<(l-1)):
                    r += module[1] + ", "
                    i += 1
                else:
                    r += module[1]
        dic['requirements'] = r
        dic_list.append(dic)
    return dic_list
