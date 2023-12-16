import sys
import os

# Pfadeinstellungen anpassen
basedir = os.getcwd()

# Pfad zum `interface`-Verzeichnis hinzufügen
db_inter_path = os.path.abspath(os.path.join(basedir, os.pardir, 'db_interface'))
sys.path.append(db_inter_path)

# Importiere die Funktion aus dem Modul
from ects_sum import get_ects_sum  

# Definiere die Modulcodes
module_code1 = 'CS1013' #6 ects
#module_code2 = 'CS1014' #6 ects
module_code2 = 'CS1025' #3 ects

# Rufe die Funktion auf und erhalte die Summe der ECTS
total_ects = get_ects_sum(module_code1, module_code2)  # Verwende den importierten Funktionsnamen

# Ausgabe des Ergebnisses
if total_ects is not None:
    #print(f"Gesamt-ECTS für {module_code1} und {module_code2}: {total_ects}")
    print(f"Gesamt-ECTS für {module_code1} und {module_code2}: {total_ects}")
else:
    print("Ein Fehler ist aufgetreten.")
