import os
import backend.db_interface.get_all_moduleNames_ects as gMN

# actual sys-directory
basedir = os.getcwd()

# DB Directory
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))


def get_module_names():
    module_list = gMN.get_module_info(db_path)
    modul_name_list = []
    for module in module_list:
        modul_name_list.append(module[0])
    return modul_name_list