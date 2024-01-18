import os
import backend.db_interface.get_module_code as gmC
import backend.db_interface.get_module_ects as gmECTS
import backend.db_interface.get_required_modules as grM
import backend.db_interface.get_module_name_by_code as gMN
import backend.db_interface.get_module_sws as gMSWS
import backend.db_interface.print_prof_module as getProf

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

def get_modul_info(modul_name):
    dic = {}
    dic['course_of_study'] = 'Informatik (B.Sc.)'
    dic['modul_name'] = modul_name
    dic['module_code'] = gmC.get_module_code_by_name(modul_name,db_path) 
    dic['ects'] = gmECTS.get_ects(dic['module_code'], db_path)
    dic['sws'] = gMSWS.get_sws(dic['module_code'], db_path)
    dic['teacher'] = getProf.get_module_info(dic['module_code'], db_path)[modul_name][0]

    r = ""
    req_mod = grM.get_module_requirements(dic['module_code'], db_path)
    if(req_mod == None):
        r += 'keine'
    else:
        i = 0
        l = len(req_mod)
        for module in req_mod:
            mod_name = gMN.retrieve_module_name([module[1]],db_path)
            if(i<(l-1)):
                r += mod_name + ", "
                i += 1
            else:
                r += mod_name
    dic['requirements'] = r

    return dic
