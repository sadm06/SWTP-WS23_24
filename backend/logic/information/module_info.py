import os
import backend.db_interface.get_all_moduleNames_ects as gmNE
import backend.db_interface.get_module_code as gmC
import backend.db_interface.get_required_modules as grM

# Get the current working directory.
basedir = os.getcwd()

# Define the path to the database.
db_path = os.path.abspath(os.path.join(basedir,'backend','db','Studytrackr.db'))

# Function to retrieve module information for frontend presentation.
# Output: List of dictionaries containing module information, including module_name, ects, module_code, and requirements.
def get_modul_info():
    # Initialize an empty list to store dictionaries containing module information.
    dic_list = []

    # Iterate over the module information obtained from the database.    
    for modul_name, ects in gmNE.get_module_info(db_path):
        # Initialize a dictionary to store module information for each iteration.
        dic = {}

        # Populate the dictionary with module_name, ects, and module_code.
        dic['module_name'] = modul_name
        dic['ects'] = ects
        dic['module_code'] = gmC.get_module_code_by_name(modul_name,db_path)
        
        # Initialize an empty string to concatenate module requirements.
        r = ""

        # Retrieve module requirements and concatenate them into a string.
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

        # Add the requirements string to the dictionary.
        dic['requirements'] = r
        # Append the dictionary to the list.
        dic_list.append(dic)

    # Return the list of dictionaries containing module information.    
    return dic_list
