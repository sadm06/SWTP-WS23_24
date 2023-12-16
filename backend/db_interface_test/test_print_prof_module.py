import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

# Importiere die Funktion aus module_info.py
from print_prof_module import get_module_info

# Rufe die Funktion auf, um Informationen zu einem bestimmten Modulcode abzurufen
module_code = 'CS1013'  # Hier den gewünschten Modulcode angeben

module_info = get_module_info(module_code)

# Ausgabe der abgerufenen Informationen
for module_name, professors in module_info.items():
    print(f"Module Name: {module_name}")
    print(f"Professors: {', '.join(professors)}")
