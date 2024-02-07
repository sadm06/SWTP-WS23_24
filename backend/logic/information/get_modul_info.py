import os
import backend.db_interface.get_module_code as gmC
import backend.db_interface.get_module_ects as gmECTS
import backend.db_interface.get_required_modules as grM
import backend.db_interface.get_module_name_by_code as gMN
import backend.db_interface.get_module_sws as gMSWS
import backend.db_interface.print_prof_module as getProf

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve information about a module.
# Input: modul_name - Name of the module.
# Output: Dictionary containing module information such as course of study, module name, module code, ECTS, SWS,
# teacher, and requirements.
def get_modul_info(modul_name):
    # Initialize an empty dictionary to store module information.
    dic = {}

    # Set the course of study for the module.
    dic['course_of_study'] = 'Informatik (B.Sc.)'
    # Set the module name.
    dic['modul_name'] = modul_name
    # Retrieve the module code based on the module name.
    dic['module_code'] = gmC.get_module_code_by_name(modul_name,db_path) 
    # Retrieve the ECTS for the module.
    dic['ects'] = gmECTS.get_ects(dic['module_code'], db_path)
    # Retrieve the SWS (Semesterwochenstunden) for the module.
    dic['sws'] = gMSWS.get_sws(dic['module_code'], db_path)
    # Retrieve information about the teacher for the module.
    dic['teacher'] = getProf.get_module_info(dic['module_code'], db_path)[modul_name][0]

    # Retrieve information about the requirements for the module.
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

    # Return the dictionary containing module information.
    return dic
