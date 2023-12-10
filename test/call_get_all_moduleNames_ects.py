import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  
sys.path.append(module_path)

from get_all_moduleNames_ects import get_module_info

# Funktion aufrufen und Ergebnisse erhalten
module_info = get_module_info()

# Überprüfen und mit den Werten arbeiten
if module_info:
    for module_name, ects in module_info:
        print(f"{module_name} = {ects} ECTS")
else:
    print("Fehler beim Abrufen der Daten.")
