import sys
import os

# actual sys-directory
basedir = os.getcwd()

# db path
db_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db', 'Studytrackr.db'))

# db interface path
db_interface_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_interface_path)

from get_module_id import retrieve_module_id

# Definiere eine Liste von Modulcodes, für die du die module_ids abrufen möchtest
module_codes_list = ['BA1004']

# Rufe die Funktion retrieve_module_ids aus dem Modul database_operations auf
result_module_ids = retrieve_module_id(module_codes_list, db_path)

# Nutze die zurückgegebenen module_ids
print(result_module_ids)
