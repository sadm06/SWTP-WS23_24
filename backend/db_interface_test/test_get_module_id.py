import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

import get_module_id

# Definiere eine Liste von Modulcodes, für die du die module_ids abrufen möchtest
module_codes_list = ['BA1004']

# Rufe die Funktion retrieve_module_ids aus dem Modul database_operations auf
result_module_ids = get_module_id.retrieve_module_ids(module_codes_list)

# Nutze die zurückgegebenen module_ids
print(result_module_ids)
