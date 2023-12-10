import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

from get_all_tablenames import print_tables

result = print_tables()
if isinstance(result, list):
    print("Tabellen in der Datenbank:")
    for table_name in result:
        print(table_name)
else:
    print(result)
