import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  # Passe den Pfad entsprechend an
sys.path.append(module_path)

from print_sem_Cmodule import retrieve_module_names

module_codes = ['CS1013', 'MN1008', 'CS1014', 'MN1007', 'CS1028']  # Sem 1 Pflichtmodule
modules_info = retrieve_module_names(module_codes)

for code, names in modules_info.items():
    #print(f"Module names for code '{code}':")
    if names:
        for name in names:
            print(name)
    else:
        print("No module found for this code.")
